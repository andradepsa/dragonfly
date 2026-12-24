#!/usr/bin/env python3
"""Estenotipia Dragonfly: igual ao aparelho do tribunal.

A IA escreve so o acorde curto (poucas letras juntas, como apertar
poucas teclas ao mesmo tempo). O programa expande cada acorde para a
palavra ou frase inteira do dicionario. Acorde desconhecido = erro,
nunca chute. Palavra nova ou rara vai literal, com = na frente
(ex.: =photosynthesis), igual soletrar no aparelho.
"""
import json, sys, math, re
from pathlib import Path

BASE = Path(__file__).parent
_dic_path = BASE / "esteno-dicionario.json"
if not _dic_path.exists():
    _dic_path = BASE / "dicionario.json"
DIC = json.loads(_dic_path.read_text(encoding="utf-8"))

def expandir(texto: str) -> str:
    linhas = []
    for linha in texto.splitlines():
        if not linha.strip():
            linhas.append("")
            continue
        partes = []
        for acorde in linha.split():
            if acorde.startswith("="):
                partes.append(acorde[1:])
            elif acorde in DIC:
                partes.append(DIC[acorde])
            else:
                raise SystemExit(f"ERRO: acorde desconhecido: {acorde}")
        linhas.append(" ".join(partes))
    return "\n".join(linhas) + "\n"

def medir(nome: str, texto: str) -> dict:
    return {
        "nome": nome,
        "caracteres": len(texto),
        "palavras": len(texto.split()),
        "tokens_aprox": math.ceil(len(texto) / 4),
    }

if __name__ == "__main__":
    entrada = Path(sys.argv[1]).read_text(encoding="utf-8")
    saida = expandir(entrada)
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(saida, encoding="utf-8")
    else:
        sys.stdout.write(saida)
    if "--medir" in sys.argv:
        _orig = BASE / "exemplo-original.txt"
        original = _orig.read_text(encoding="utf-8") if _orig.exists() else saida
        dic_txt = _dic_path.read_text(encoding="utf-8")
        a, b, d = medir("acordes", entrada), medir("inteiro", original), medir("dicionario", dic_txt)
        igual = saida == original
        eco = 100 * (1 - a["tokens_aprox"] / b["tokens_aprox"])
        quebra = math.ceil(d["tokens_aprox"] / max(1, b["tokens_aprox"] - a["tokens_aprox"]))
        print(f"\nMEDICAO acordes={a} inteiro={b} dicionario={d}")
        print(f"MEDICAO texto_final_igual_ao_original={igual} economia_tokens_pct={eco:.1f} "
              f"papers_para_pagar_dicionario={quebra}", file=sys.stderr)
