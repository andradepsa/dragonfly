#!/usr/bin/env python3
"""Dragonfly volume flip (Paulo 2026-12-24, andradepsageral2@gmail.com).

Second and third folders already exist (third created 2026-12-25 03:29
by order of Paulo: when the second fills 1 GB it flips to the third).
This program is the missing link the audit
found: it READS volumes.json, measures the ACTIVE volume of the central
and of each of the 14 disciplines, and when the active volume reaches
1 GB it flips `active` to the already-created next volume. The old
volume stays in `volumes` (stays called, nothing moved or deleted).
After a flip, `next` points to volume+1 (3, 4, ... open ended); creating
that next folder ahead of need is reported, never faked.
Site (MATEMATICO10) is NOT included. Production is never stopped:
below the limit this program changes nothing.
Usage:
  volume_flip.py --check            measure real sizes, report only
  volume_flip.py --apply            measure, flip volumes.json/config if needed
  volume_flip.py --test             simulated sizes, proves the flip logic
"""
import json, pathlib, subprocess, sys, copy

LIMIT = 1_000_000_000
ROOT = pathlib.Path(__file__).resolve().parent.parent

def entries(vol):
    yield "central", vol["central"]
    for name in sorted(vol["disciplines"]):
        yield name, vol["disciplines"][name]

def flip(vol, sizes):
    """Pure logic. sizes: repo -> bytes. Returns (new_vol, flips, missing_next)."""
    vol = copy.deepcopy(vol); flips = []; missing = []
    for name, e in entries(vol):
        active = e["active"]; size = sizes.get(active)
        if size is None:
            print(f"{name}: active={active} tamanho=DESCONHECIDO sem virada"); continue
        print(f"{name}: active={active} bytes={size} limite={LIMIT}")
        if size >= LIMIT:
            nxt = e.get("next")
            if not nxt or nxt == active:
                print(f"{name}: ERRO >=1GB mas sem next valido"); missing.append((name, active)); continue
            e["active"] = nxt
            if nxt not in e["volumes"]: e["volumes"].append(nxt)
            # next-next: base-<vol+1>, open to 3, 4, ...
            base = nxt.rsplit("-", 1)[0] if nxt.rsplit("-",1)[-1].isdigit() else nxt
            num = int(nxt.rsplit("-",1)[-1]) + 1 if nxt.rsplit("-",1)[-1].isdigit() else 2
            e["next"] = f"{base}-{num}"
            e["after_next"] = f"{base}-{num + 1}"
            flips.append((name, active, nxt, size))
            print(f"{name}: VIRADA {active} -> {nxt} (antiga continua em volumes={e['volumes']}); proxima a criar antes de precisar: {e['next']}")
        else:
            print(f"{name}: abaixo de 1 GB, sem virada, active continua {active}")
    return vol, flips, missing

def real_sizes(vol):
    sizes = {}
    for name, e in entries(vol):
        repo = e["active"]
        out = subprocess.run(["gh","api",f"repos/andradepsa/{repo}","--jq",".size"],
                             capture_output=True, text=True)
        if out.returncode == 0 and out.stdout.strip().isdigit():
            sizes[repo] = int(out.stdout.strip()) * 1024
    return sizes

def test():
    vol = json.loads((ROOT/"volumes.json").read_text()) if (ROOT/"volumes.json").exists() else None
    if vol is None:  # local test copy next to this file
        vol = json.loads((pathlib.Path(__file__).parent/"volumes-test.json").read_text())
    names = [n for n,_ in entries(vol)]
    assert len(names) == 15, names
    ok = 0
    for name, e in entries(vol):
        # below limit: no flip
        v2, flips, _ = flip(vol, {e["active"]: LIMIT-1})
        assert not flips and dict(entries(v2))[name]["active"] == e["active"], name
        # at/above limit: flip to next, old stays called, next advances
        v3, flips, missing = flip(vol, {e["active"]: LIMIT})
        got = dict(entries(v3))[name]
        assert flips == [(name, e["active"], e["next"], LIMIT)], (name, flips)
        assert got["active"] == e["next"] and e["active"] in got["volumes"], (name, got)
        assert got["next"].endswith("-3"), (name, got)
        assert got["after_next"].endswith("-4"), (name, got)
        # chain: second volume full -> flips to the already-created third
        v4, flips4, _ = flip(v3, {got["active"]: LIMIT})
        got4 = dict(entries(v4))[name]
        assert flips4 == [(name, got["active"], got["next"], LIMIT)], (name, flips4)
        assert got4["active"].endswith("-3") and got4["next"].endswith("-4"), (name, got4)
        assert e["active"] in got4["volumes"] and got["active"] in got4["volumes"], (name, got4)
        ok += 1
        print(f"TESTE OK {name}: {e['active']} -> {got['active']} -> {got4['active']}, antigas chamadas, proxima {got4['next']}")
    print(f"TESTE FINAL: {ok}/15 cadeias 1->2->3 provadas (central + 14 disciplinas), abaixo de 1 GB nenhuma vira")
    return 0

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--check"
    if mode == "--test": return test()
    vol = json.loads((ROOT/"volumes.json").read_text())
    sizes = real_sizes(vol)
    new, flips, missing = flip(vol, sizes)
    print(f"RESUMO flips={flips} sem_next={missing}")
    if mode == "--apply" and flips:
        (ROOT/"volumes.json").write_text(json.dumps(new, ensure_ascii=False, indent=2)+"\n")
        print("volumes.json atualizado com novo active")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
