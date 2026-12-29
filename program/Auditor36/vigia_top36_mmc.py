#!/usr/bin/env python3
"""INDICE-MARCA: TOP 36 sisteminha separado — vigia da distribuição MMC
Sisteminha SEPARADO TOP 36, nao TOP20 (correcao da central 2026-12-29).
Pasta central: program/Auditor36/. NÃO altera vigia.sh nem o daemon/postador.
Vigia a distribuição TOP 36 MMC (barrados-distribuicao-auto):
  1. divisão igual entre IAs (±1) e soma = total_restante do resumo;
  2. sem duplicar (disciplina,slug,codigo) entre partes nem entre pedaços,
     união dos pedaços = união das partes (nada perde, nada duplica);
  3. pedaços no ritmo: cada pedaço <= tamanho_pedaco, ordem 1..N,
     acumulado fecha no total da IA, sha256 do arquivo confere,
     itens do pedaço = itens do arquivo do pedaço;
  4. confirmação por pedaço: campo presente e confirmações formam prefixo
     (pedaço N+1 confirmado sem o N confirmado = erro);
  5. fila por IA andando: progresso (pedaços confirmados) nunca regride;
     se já começou e ficar parado além de --stall-horas, erro.
Erro real NOVO alerta UMA vez só (fingerprint em estado; repetir a mesma
conferência com o mesmo erro não realerta; erro que some e volta realerta).
Uso:
  vigia_top36_mmc.py [--dir DIR] [--estado DIR] [--stall-horas H]
  vigia_top36_mmc.py --loop [--intervalo-s 300]   # vigia contínuo, 1 instância (flock)
Saída: linha VIGIA-TOP36-MMC OK/ERRO ... ; código 0 ok, 1 erro real.
Assinatura: andradepsageral@gmail.com
"""
import argparse, fcntl, hashlib, json, pathlib, sys, time
from datetime import datetime
from zoneinfo import ZoneInfo

HOME = pathlib.Path.home()
DEF_DIR = HOME / "workspace/dragonfly/barrados-distribuicao-auto"
DEF_ESTADO = DEF_DIR / "vigia-top36"
CONFIRMADO = {"confirmado", "confirmada", "recebido", "recebida", "ok"}
PENDENTE_PREFIXO = "pendente"

def agora():
    return datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat(timespec="seconds")

def load(p):
    return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))

def sha(b):
    return hashlib.sha256(b).hexdigest()

def chave(x):
    return (x.get("disciplina"), x.get("slug"), x.get("codigo"))

def conferir(d, estado_anterior, stall_horas):
    """Retorna (erros[list[str]], progresso{ia:{confirmados,total_pedacos,confirmado_itens,total}})."""
    erros = []
    progresso = {}
    resumo_p = d / "resumo.json"
    if not resumo_p.exists():
        return [f"resumo.json ausente em {d}"], progresso
    try:
        resumo = load(resumo_p)
    except Exception as e:
        return [f"resumo.json ilegível: {e}"], progresso
    ias = resumo.get("ias_ativas") or []
    partes_resumo = resumo.get("partes") or {}
    total_restante = resumo.get("total_restante")
    if not ias:
        erros.append("resumo sem ias_ativas")
    # 1. divisão igual + soma
    totais = {}
    chaves_partes = []
    for ia in ias:
        pf = d / f"parte-{ia}.json"
        if not pf.exists():
            erros.append(f"{ia}: parte-{ia}.json ausente")
            continue
        try:
            blob = pf.read_bytes(); itens = json.loads(blob)
        except Exception as e:
            erros.append(f"{ia}: parte ilegível: {e}"); continue
        totais[ia] = len(itens)
        chaves_partes += [chave(x) for x in itens]
        esp = (partes_resumo.get(ia) or {}).get("total")
        if esp is not None and esp != len(itens):
            erros.append(f"{ia}: parte tem {len(itens)} mas resumo diz {esp}")
        esp_sha = (partes_resumo.get(ia) or {}).get("sha256")
        if esp_sha and esp_sha != sha(blob):
            erros.append(f"{ia}: sha256 da parte não confere com resumo")
    if totais and max(totais.values()) - min(totais.values()) > 1:
        erros.append(f"divisão desigual: {totais}")
    if total_restante is not None and sum(totais.values()) != total_restante:
        erros.append(f"soma das partes {sum(totais.values())} != total_restante {total_restante}")
    # 2. sem duplicar nas partes
    if len(chaves_partes) != len(set(chaves_partes)):
        erros.append(f"duplicado entre partes: {len(chaves_partes)-len(set(chaves_partes))} repetidos")
    # 3+4+5. pedaços, confirmação, fila por IA
    chaves_pedacos = []
    for ia in ias:
        ff = d / f"fila-{ia}.json"
        if not ff.exists():
            erros.append(f"{ia}: fila-{ia}.json ausente (fila da IA não existe)")
            continue
        try:
            fila = load(ff)
        except Exception as e:
            erros.append(f"{ia}: fila ilegível: {e}"); continue
        pedacos = fila.get("pedacos") or []
        tam = fila.get("tamanho_pedaco") or 0
        if fila.get("total") != totais.get(ia):
            erros.append(f"{ia}: fila total {fila.get('total')} != parte {totais.get(ia)}")
        if fila.get("total_pedacos") != len(pedacos):
            erros.append(f"{ia}: total_pedacos {fila.get('total_pedacos')} != {len(pedacos)} pedaços")
        acumulado = 0
        confirmados = 0
        confirmado_itens = 0
        viu_pendente = False
        for i, p in enumerate(pedacos, 1):
            if p.get("ordem") != i:
                erros.append(f"{ia}: pedaço fora de ordem (esperado {i}, veio {p.get('ordem')})")
            if not (1 <= (p.get("total") or 0) <= tam):
                erros.append(f"{ia}: pedaço {i} total {p.get('total')} fora do ritmo (1..{tam})")
            acumulado += p.get("total") or 0
            if p.get("acumulado") != acumulado:
                erros.append(f"{ia}: pedaço {i} acumulado {p.get('acumulado')} != {acumulado}")
            itens_p = p.get("itens") or []
            if len(itens_p) != p.get("total"):
                erros.append(f"{ia}: pedaço {i} itens {len(itens_p)} != total {p.get('total')}")
            chaves_pedacos += [chave(x) for x in itens_p]
            arq = pathlib.Path(p.get("arquivo") or "")
            # arquivo pode guardar caminho absoluto da geração; se não existir,
            # tenta o caminho padrão pedacos/<ia>/pedaco-NNN.json
            if not arq.exists():
                arq = d / "pedacos" / ia / f"pedaco-{i:03d}.json"
            if not arq.exists():
                erros.append(f"{ia}: arquivo do pedaço {i} ausente")
            else:
                blob = arq.read_bytes()
                if p.get("sha256") and sha(blob) != p["sha256"]:
                    erros.append(f"{ia}: sha256 do pedaço {i} não confere")
                try:
                    itens_arq = json.loads(blob)
                    if sorted(map(str, map(chave, itens_arq))) != sorted(map(str, map(chave, itens_p))):
                        erros.append(f"{ia}: itens do arquivo do pedaço {i} != itens da fila")
                except Exception as e:
                    erros.append(f"{ia}: pedaço {i} ilegível: {e}")
            conf = str(p.get("confirmacao") or "")
            if not conf:
                erros.append(f"{ia}: pedaço {i} sem campo confirmacao")
            elif conf in CONFIRMADO:
                if viu_pendente:
                    erros.append(f"{ia}: pedaço {i} confirmado antes de pedaço anterior pendente")
                confirmados += 1
                confirmado_itens += p.get("total") or 0
            elif conf.startswith(PENDENTE_PREFIXO):
                viu_pendente = True
            else:
                erros.append(f"{ia}: pedaço {i} confirmacao desconhecida: {conf!r}")
        if acumulado != totais.get(ia):
            erros.append(f"{ia}: soma dos pedaços {acumulado} != parte {totais.get(ia)}")
        progresso[ia] = {"confirmados": confirmados, "total_pedacos": len(pedacos),
                         "confirmado_itens": confirmado_itens, "total": totais.get(ia)}
        # fila andando: regressão ou parada depois de começar
        ant = (estado_anterior.get("progresso") or {}).get(ia) or {}
        if ant.get("confirmados") is not None and confirmados < ant["confirmados"]:
            erros.append(f"{ia}: fila regrediu ({ant['confirmados']} -> {confirmados} confirmados)")
        if (0 < confirmados < len(pedacos) and ant.get("confirmados") == confirmados
                and ant.get("desde_ts") and time.time() - ant["desde_ts"] > stall_horas * 3600):
            erros.append(f"{ia}: fila parada há >{stall_horas}h em {confirmados}/{len(pedacos)} pedaços")
    if len(chaves_pedacos) != len(set(chaves_pedacos)):
        erros.append(f"duplicado entre pedaços: {len(chaves_pedacos)-len(set(chaves_pedacos))} repetidos")
    if sorted(map(str, chaves_pedacos)) != sorted(map(str, chaves_partes)):
        erros.append("união dos pedaços != união das partes (perda ou troca)")
    return erros, progresso

def rodar(d, estado_dir, stall_horas):
    estado_dir.mkdir(parents=True, exist_ok=True)
    estado_p = estado_dir / "estado.json"
    anterior = {}
    if estado_p.exists():
        try:
            anterior = load(estado_p)
        except Exception:
            anterior = {}
    erros, progresso = conferir(d, anterior, stall_horas)
    # progresso com carimbo de desde quando está neste nível (p/ stall)
    ant_prog = anterior.get("progresso") or {}
    for ia, pr in progresso.items():
        ant = ant_prog.get(ia) or {}
        pr["desde_ts"] = ant.get("desde_ts") if ant.get("confirmados") == pr["confirmados"] and ant.get("desde_ts") else time.time()
    # alerta 1x por erro novo (fingerprint); erro que some sai do ativo
    ativos_ant = set(anterior.get("erros_ativos") or [])
    fps = {hashlib.sha256(e.encode()).hexdigest()[:16]: e for e in erros}
    novos = [e for fp, e in fps.items() if fp not in ativos_ant]
    if novos:
        with open(estado_dir / "ALERTA-TOP36-MMC.txt", "a", encoding="utf-8") as f:
            for e in novos:
                f.write(f"{agora()} ERRO-TOP36-MMC {e}\n")
    estado = {"conferido_em": agora(), "assinatura": "andradepsageral@gmail.com",
              "dir": str(d), "erros_ativos": sorted(fps), "erros": erros,
              "progresso": progresso}
    estado_p.write_text(json.dumps(estado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    resumo_prog = " ".join(f"{ia}:{pr['confirmados']}/{pr['total_pedacos']}" for ia, pr in sorted(progresso.items()))
    if erros:
        print(f"VIGIA-TOP36-MMC ERRO erros={len(erros)} novos={len(novos)} fila=[{resumo_prog}] :: " + " | ".join(erros[:5]))
        return 1
    print(f"VIGIA-TOP36-MMC OK divisao_igual=1 sem_duplicar=1 pedacos_ritmo=1 confirmacao_por_pedaco=1 fila=[{resumo_prog}]")
    return 0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(DEF_DIR))
    ap.add_argument("--estado", default=str(DEF_ESTADO))
    ap.add_argument("--stall-horas", type=float, default=24)
    ap.add_argument("--loop", action="store_true", help="vigia contínuo (1 instância, flock)")
    ap.add_argument("--intervalo-s", type=int, default=300)
    a = ap.parse_args()
    d, estado_dir = pathlib.Path(a.dir), pathlib.Path(a.estado)
    if not a.loop:
        return rodar(d, estado_dir, a.stall_horas)
    estado_dir.mkdir(parents=True, exist_ok=True)
    lock = open(estado_dir / "vigia-top36.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("VIGIA-TOP36-MMC ja rodando (lock), saindo sem duplicar")
        return 0
    print(f"{agora()} VIGIA-TOP36-MMC LIGADO intervalo={a.intervalo_s}s dir={d}", flush=True)
    while True:
        try:
            rodar(d, estado_dir, a.stall_horas)
        except Exception as e:  # conferência nunca derruba o vigia
            print(f"{agora()} VIGIA-TOP36-MMC excecao: {e}", flush=True)
        sys.stdout.flush()
        time.sleep(max(30, a.intervalo_s))

if __name__ == "__main__":
    sys.exit(main())
