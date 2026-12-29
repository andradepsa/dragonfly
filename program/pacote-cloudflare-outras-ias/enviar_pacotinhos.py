#!/usr/bin/env python3
"""Manda papers aprovados ao Worker buffer em pacotinhos de ate 40.

Sem chave neste arquivo: BUFFER_URL e INGEST_KEY vem do ambiente da
propria IA. Padrao e dry-run (nao chama rede). So --enviar chama, e so
com lote aprovado real — nunca vazio/testando.
Uso: python3 enviar_pacotinhos.py lote.json [--enviar]
lote.json: lista de articles ou {"articles": [...]} (slug/codigo/discipline).
"""
import json, os, sys, urllib.request

def carregar(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    arts = data["articles"] if isinstance(data, dict) else data
    if not isinstance(arts, list) or not arts:
        raise SystemExit("lote vazio: nao chamar Cloudflare vazio")
    vistos, out = set(), []
    for a in arts:
        chave = (a.get("slug"), a.get("code", ""))
        if not chave[0] or chave in vistos:
            continue  # sem slug ou duplicado slug+codigo: fora
        vistos.add(chave); out.append(a)
    return out

def main():
    enviar = "--enviar" in sys.argv
    paths = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(paths) != 1:
        raise SystemExit(__doc__)
    arts = carregar(paths[0])
    pacotinhos = [arts[i:i+40] for i in range(0, len(arts), 40)]
    print(f"aprovados={len(arts)} pacotinhos={len(pacotinhos)} "
          f"tamanhos={[len(p) for p in pacotinhos]}")
    if not enviar:
        print("dry-run: nada enviado. Confira e rode com --enviar.")
        return
    url = os.environ.get("BUFFER_URL", "").rstrip("/")
    key = os.environ.get("INGEST_KEY", "")
    if not url or not key:
        raise SystemExit("faltam BUFFER_URL/INGEST_KEY no ambiente (sem valor no codigo)")
    for n, pacote in enumerate(pacotinhos, 1):
        req = urllib.request.Request(
            url + "/buffer", method="POST",
            headers={"content-type": "application/json", "x-ingest-key": key},
            data=json.dumps({"articles": pacote}).encode())
        with urllib.request.urlopen(req, timeout=60) as r:
            print(f"pacotinho {n}/{len(pacotinhos)} http={r.status} "
                  f"{r.read().decode()[:200]}")

if __name__ == "__main__":
    main()
