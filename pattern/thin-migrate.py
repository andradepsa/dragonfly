#!/usr/bin/env python3
"""One-time migration: fat discipline repo -> thin (single central pattern).
Deletes ONLY old shared copies; articles/inbox/registry/config untouched."""
import pathlib, shutil
R = pathlib.Path(__file__).resolve().parent
for name in ("program", "examples"):
    shutil.rmtree(R / name, ignore_errors=True)
for name in ("article-standard.md", "article-schema.json",
             "theoretical-base-sources.json", "START-HERE.md"):
    (R / name).unlink(missing_ok=True)
print("thin: shared copies deleted; articles/inbox/registry kept")
