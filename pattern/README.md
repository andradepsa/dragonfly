# Single pattern — one place for everything (Paulo, 2026-12-20)

**Rule: there is ONE pattern, in the central repository
(`andradepsa/dragonfly`). Nobody edits 14 disciplines.**

- Pattern = central `program/`, `article-standard.md`, `article-schema.json`,
  `theoretical-base-sources.json`, showcase generator, assets
  (`game.js`, `stats.js`, `reader-map.js`, `organograma.html`;
  `og-image.png` stays central-only, every og:image already points to
  https://d-fly.pages.dev/og-image.png), `START-HERE.md` and the reusable workflow
  `.github/workflows/publish-articles.yml` (`workflow_call`).
- A discipline repository is **thin**: only its own articles (`articles/`,
  `articles.json`, listing/index output), `article-inbox/`,
  `identifier-registry.json`, `config.json`, README/CENTRAL-SOURCE and the
  10-line caller `.github/workflows/publish-articles.yml`
  (copy of `pattern/discipline-caller.yml`, identical in all 14).
- On every publish run the caller invokes the central workflow, which checks
  out the pattern fresh from central `main` into `.dragonfly-pattern/`
  (never committed) and runs it with `DRAGONFLY_ROOT` = the discipline repo.
  Showcase generation refreshes the asset output copies automatically.
- **Changing the pattern = one central commit.** The next run of every
  discipline already uses it. No sync, no 14 uploads, no copies to drift.
- Archived paper files are **LaTeX + PDF only** (`article.tex` +
  `article.pdf`, plus the showcase page). No other article formats.
- Discipline expansion stays: a full discipline gets `dragonfly-<disc>-2`,
  `-3`, ... each thin, each with the same caller (1 GB each).
- One-time migration of an old fat discipline repo: extract its v28 zip,
  run `python3 thin-migrate.py` (deletes the old shared copies only —
  articles, inbox and registry are never touched), delete the script,
  commit. After that, never again.
