#!/usr/bin/env python3
"""One-time migration: fat discipline repo -> thin (single central pattern).
Deletes ONLY old shared copies; articles/inbox/registry/config untouched."""
import pathlib, shutil
R = pathlib.Path(__file__).resolve().parent
for name in ("program", "examples", "test", "glm-inbox", "article-inbox/processed"):
    shutil.rmtree(R / name, ignore_errors=True)
for name in ("article-standard.md", "article-schema.json",
             "theoretical-base-sources.json", "START-HERE.md", "og-image.png"):
    (R / name).unlink(missing_ok=True)
# .gitkeep only where real content exists (Portuguese/English keep theirs)
arts = R / "articles"
if arts.is_dir() and any(f.name != ".gitkeep" for f in arts.rglob("*") if f.is_file()):
    (arts / ".gitkeep").unlink(missing_ok=True)
print("thin: shared copies deleted; articles/inbox/registry kept")
