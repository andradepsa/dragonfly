# Integration Flow

Detailed documentation of how the Dragonfly system integrates end to end.

- **Subpage (canonical):** https://d-fly.pages.dev/integration-flow/
- **Source:** `integration-flow/index.html` in this repository (central hub: `andradepsa/dragonfly`).

## Summary

1. **Authoring** — papers are written in English in thin discipline repositories (`articles/*.md`, following `article-standard.md` / `article-schema.json`).
2. **Publish** — the discipline's 10-line caller workflow invokes the central reusable workflow `.github/workflows/publish-articles.yml` via `workflow_call` at `@main`; the central program is checked out fresh, verifies the batch, registers accepted papers and their `Dragonfly-` codes, and lands one central commit with the automatic `GITHUB_TOKEN` (`contents: write`, central repository only; no PATs or keys).
3. **Sync** — `.github/workflows/sync-central.yml` runs every 10 minutes (cron `3,13,23,33,43,53 * * * *`) and on manual `workflow_dispatch`; it reads each discipline's live `articles.json`, regenerates the showcase with `program/generate_showcase.py`, verifies codes with `program/verify_code.py`, and commits only if something changed.
4. **Central updates** — versioned packages (e.g. `v68`) are extracted at the repository root in the Codespace/clone, diff-reviewed, committed by version name, pushed to `main`, followed by one manual sync run and a cloud test with a different article than the previous test. The package `.zip` itself is never committed to `main`.
5. **Delivery** — canonical site https://d-fly.pages.dev/ (GitHub Pages mirror: https://andradepsa.github.io/dragonfly/). Each `Dragonfly-` code resolves to exactly one canonical article URL.

The subpage contains the full architecture diagram, role table, step-by-step publish/sync/update flows, failure modes, verification checklist, and invariants. Keep this folder and the subpage in English, like the rest of the project.
