#!/usr/bin/env python3
import json, urllib.request
from pathlib import Path
R = Path(__file__).resolve().parent.parent
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent":"Mozilla"}), timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception:
        return None
def main():
    projects = get("https://andradepsa.github.io/fly/projects.json") or []
    data = R / "data"; data.mkdir(exist_ok=True)
    imported, quarantine = [], []
    for p in projects:
        rows = get(p.get("articles_json","")) or []
        repo = p.get("repository",""); base = (p.get("url") or "").rstrip("/")
        for a in rows:
            slug = a.get("slug","")
            if not slug or (data / f"{slug}.json").exists(): continue
            obj = None
            for u in (f"{base}/articles/{slug}/article.json", f"https://raw.githubusercontent.com/andradepsa/{repo}/main/articles/{slug}/article.json"):
                obj = get(u)
                if isinstance(obj, dict) and obj.get("slug") == slug: break
                obj = None
            if obj is None:
                quarantine.append({"slug": slug, "discipline": p.get("discipline",""), "reason": "no article.json source in discipline"}); continue
            obj.setdefault("code", a.get("code",""))
            obj["canonical"] = f"https://andradepsa.github.io/fly/articles/{slug}/"
            obj["pdf_url"] = f"{base}/articles/{slug}/article.pdf"
            obj["tex_url"] = f"{base}/articles/{slug}/article.tex"
            (data / f"{slug}.json").write_text(json.dumps(obj, ensure_ascii=False, separators=(",",":")), encoding="utf-8")
            imported.append(slug)
    (R / "central-quarantine.json").write_text(json.dumps(quarantine, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"imported={len(imported)} quarantine={len(quarantine)}")
if __name__ == "__main__": main()
