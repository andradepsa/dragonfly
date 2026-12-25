#!/usr/bin/env python3
"""Back up the live URL registry to GitHub (Paulo 2026-12-21).

The live code<->URL registry runs in the site's D1 database, because writing
to GitHub from the public page would need a secret token in the browser,
which must never happen. This program downloads the public export
(public resolve-map.json: code, URL, title, discipline; no personal data) and writes url-registry.json next to the
other registries, ready to commit to andradepsa/dragonfly as the backup.

Usage: python3 program/export_codes.py [--from-file export.json]
"""
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPORT_URL = "https://andradepsa.github.io/dragonfly/resolve-map.json"


def load(source: str | None) -> dict:
    if source:
        return json.loads(Path(source).read_text(encoding="utf-8"))
    req = urllib.request.Request(EXPORT_URL, headers={"user-agent": "Dragonfly registry backup"})
    with urllib.request.urlopen(req, timeout=30) as res:  # noqa: S310 - fixed https URL
        data=json.loads(res.read().decode("utf-8"))
    if isinstance(data,dict) and "codes" not in data:
        data={"codes":[{"code":"Dragonfly-"+k,"url":v.get("url",""),"title":v.get("title",""),"discipline":v.get("discipline","")} for k,v in data.items() if isinstance(v,dict)]}
    return data


def main() -> int:
    source = None
    if "--from-file" in sys.argv:
        source = sys.argv[sys.argv.index("--from-file") + 1]
    data = load(source)
    codes = sorted(data.get("codes", []), key=lambda c: (c.get("created_at", ""), c.get("code", "")))
    for entry in codes:
        if not str(entry.get("code", "")).startswith("Dragonfly-") or not str(
            entry.get("url", "")
        ).startswith("https://"):
            raise SystemExit(f"refusing suspicious registry entry: {entry!r}")
    out = {"count": len(codes), "codes": codes}
    (ROOT / "url-registry.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    print(f"url-registry.json: {len(codes)} registered URL(s) backed up")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
