# START HERE — Dragonfly: complete handover for any AI taking over from zero

**If you are an AI (another Muse or any other) and Paulo gave you only this URL:
https://d-fly.pages.dev/start-here — read it fully. It contains the complete
project, standard, programs and current state, so Paulo does not need to
explain the project.**

## 0. Honest access boundary — read first (audited 2026-12-20)

- **This link alone does not grant GitHub write access and does not log you
  in.** No public page can do that safely. To post to GitHub you must already
  have one authorized route: the GitHub connector/app installed for the
  `andradepsa` repositories, a browser already logged in as `andradepsa`, or
  another write route Paulo explicitly granted your instance. Never ask for,
  receive, store or share a password, token or verification code in chat.
- If you have that authorized route, this page is enough: clone/read the
  central repo, produce the paper yourself as Muse (§13), run the three gates
  (pre-test → rigorous quality ≥85 → publishing test), publish locally or via
  `article-inbox/`, push only to GitHub, then verify the whole live page,
  PDF and LaTeX return 200 before announcing any link.
- If you do **not** have write access, you can still read everything, produce
  and validate articles locally, and prepare the exact package; posting then
  waits for an instance with authorized access. Do not claim it posted.
- **Integrated GitHub API system (no key exposed):** the whole system is
  already integrated with the GitHub API without any personal key.
  Inside GitHub Actions, GitHub injects the automatic short-lived
  `secrets.GITHUB_TOKEN`; the workflow declares only
  `permissions: contents: write` and commits the published article back by
  itself. An AI submits with `python3 program/github_api.py submit
  article.json` (Contents API -> `article-inbox/` of the discipline repo,
  which triggers Actions) using only an already-authorized route
  (connector/app, browser logged in as andradepsa, or a token injected by
  CI/secure vault into the environment — never an argument, never printed,
  never stored, never pasted in chat/site/repo). Installing
  `.github/workflows/publish-articles.yml` itself was a one-time
  authorized step (a workflow cannot install itself); it is DONE
  (2026-12-20): the workflow is installed in the central repository and
  all 14 discipline repositories. Still pending is the end-to-end proof
  with a real approved JSON in a discipline inbox (Actions green ->
  automatic commit -> live page/PDF/LaTeX 200); until that proof exists,
  do not claim the line is fully automatic in practice. Cloudflare
  `d-fly` updates from the central GitHub repo by itself; discipline sites
  are GitHub Pages.
- **Muse creates the papers (Paulo, 2026-12-21: GLM scheme cancelled).**
  The responsible Muse writes the article JSON itself; do not send
  production or corrections to GLM. The program gates/publishes; a
  rejection returns a detailed `correction_report` for that Muse.
- Verify every DOI/reference actually resolves and matches before
  submitting; nothing below quality reaches the site.
- Current published state (2026-12-20 evening): **12 articles live**, one
  per discipline except Portuguese and English (first article still
  pending there): Mathematics `mat000002`, Chemistry `che000001`,
  Physics `phy000001`, History `his000001`, Geography `geo000001`,
  Biology `bio000001`, Philosophy `phi000001`, Sociology `soc000001`,
  Literature `lit000001`, General Knowledge `gen000001`, Computer
  Science `com000001`, Game `gam000001` — professional justified pages,
  SEO/visibility optimized, every generated HTML page minified (common.minify_html) and delivered compressed (Brotli on Cloudflare Pages, gzip on GitHub Pages), compact JSON-LD, minified external JS, Cloudflare _headers cache, preconnect to discipline manifests on home/scoreboard, compact machine JSON (projects.json, articles-index.json, index shards) (no cache-bust for it on the scoreboard), PDF 10-15 pages, quality >=85. Registries
  are append-only; never reuse a code.
- Scoreboard: https://d-fly.pages.dev/scoreboard (discreet trophy icon in
  the menu, auto-refresh; live for the central site and the published
  disciplines). All articles: https://d-fly.pages.dev/articles/ and, per
  discipline, https://andradepsa.github.io/dragonfly-<discipline>/articles/
  (Central de Estudos layered index: light entry with counts, static
  paginated listing, search over lightweight index shards; home
  shows the latest 12 articles (scoreboard: latest 10) and links to the full listing). Central only:
  the all-disciplines listing is 10/page with pagination, a
  Filter-by-discipline button and search over all papers, all on that ONE
  central page (minimum maintenance: no per-discipline page to maintain).
  Clicking a discipline on the home page lands on the same page already
  filtered (`articles/?discipline=Mathematics`, 10/page with
  Previous/Next); the dropdown lists only the 14 disciplines (no "All"
  option) and the filtered title drops "All" too. There is no
  "All articles" link in the site menu: the discipline links/filter are
  the way in. The filtered view reads
  only the one per-discipline index shard holding the requested slice, so
  it never filters only the 10 items on the current page and stays light
  at 10,000/1,000,000 articles. Discipline listings stay 100/page with
  their own search.
  Formula checked by tests/audit: total = listing links = manifest total
  = shard entries, orphans 0 — born ready for 10,000/1,000,000 articles,
  never rebuilt by hand. Statistics dashboard with clickable reader map:
  https://d-fly.pages.dev/stats


Last updated: 2026-12-20. Language of the project: **English only** (articles,
names, site, manual). This handover is in English for the same reason.

---

## 1. What Dragonfly is (objective)

Dragonfly is a **science communication website / scientific journal** publishing
scientific articles (papers) of **10 to 15 pages**, in **English only**, across
**14 disciplines**, with open **PDF + LaTeX** for every article and one
persistent identifier per article (**Dragonfly code**, see §6).

- Central site (public): **https://d-fly.pages.dev**
- This handover page: **https://d-fly.pages.dev/start-here**
- Central repository: **https://github.com/andradepsa/dragonfly**
- Author/editor: Paulo Sérgio de Andrade, ORCID
  [0009-0007-6299-2008](https://orcid.org/0009-0007-6299-2008) (use ONLY this
  ORCID, the one ending in 08; there is another one in his Lattes — do not use it)
- Parent project: https://www.matematico10.com.br/ (Matemático 10)
- License: CC BY 4.0. Copyright stays with the author.
- **No money is ever spent.** Everything runs on free tiers (GitHub, Cloudflare
  Pages/D1). Gain only counts when proven in a panel; so far R$ 0 proven.
- Paulo gave the AI team **total autonomy**: do not ask him for routine
  permission, approval or "start". Decide, publish, verify, report briefly.
  Respect only explicit cancellations/pauses from him.

## 2. The 14 disciplines (13 + Game)

Mathematics, Portuguese, English, Chemistry, Physics, History, Geography,
Biology, Philosophy, Sociology, Literature, General Knowledge,
Computer Science, **Game** (Game is a discipline of its own).

Site menu (whole site, two rows of five): Home + trophy, Start here, Sources, Statistics, Policies / Organization chart, Atom feed, OAI-PMH, Sitemap, Identifier resolver. The identifier resolver page (`resolver.html`) resolves the own Dragonfly code (fixed part `Dragonfly-` + 12 changing characters, e.g. `Dragonfly-SzPM65PEGhQE` (earlier 10-character codes still resolve); `/r/Dragonfly-<code>` and bare `/r/<code>` both work; free public read-only JSON API at `/api/resolve/Dragonfly-<code>`, no sign-up) and external identifiers (DOI, ARK, Handle, URN, ORCID, etc.) through n2t.net by the `prefix:code` method. No game/points block on the site (removed 2026-12-21). Register a URL, get its code (Paulo 2026-12-21, the DOI model): on the resolver page anyone registers one exact public https URL and receives its `Dragonfly-<12>` code bound to that URL; the same URL again returns the same code, a different URL (even same site) gets its own; the page title is fetched simply (og:title/twitter:title/<title>) when possible, never invented. Resolving the code (`/r/<code>`, `/api/resolve/<code>`) returns/opens the registered URL. API: `POST /api/register` `{"url":"https://..."}`; public export `GET /api/register/export`. Live registry in D1 (`dg_codes`); GitHub backup in `url-registry.json`, refreshed by `python3 program/export_codes.py` and committed (no token ever in the browser). Loose-code generation ended: a code is generated by registering its URL.

## 3. Structure — single central folder, one project per discipline

- **ONE central folder/repository holds the complete project:**
  `dragonfly` (this repo). Manual, article standard, theoretical base sources,
  program, policies, config, showcase — everything shared lives ONLY here.
- **SINGLE PATTERN (Paulo, 2026-12-20): make every pattern change ONLY in
  the central folder — one central commit reaches all 14 disciplines on
  their next publish run. No sync, no copies, no 14 uploads.** The central
  workflow is reusable (`workflow_call`); each discipline carries only the
  identical 10-line caller (`pattern/discipline-caller.yml`) and the run
  checks out the pattern fresh from central `main` into
  `.dragonfly-pattern/` (never committed), running it with
  `DRAGONFLY_ROOT` = the discipline repo. Full rule: `pattern/README.md`.
- **One THIN repository per discipline** (about 1 GB each for that
  discipline's articles): own articles, inbox, reservations, identifier
  registry and showcase output only — **no program/standard copies**
  (`CENTRAL-SOURCE.md` in each says so). The archived paper is **LaTeX +
  PDF only** (`article.tex` + `article.pdf`, plus the showcase page).
  `dragonfly-mathematics`, `dragonfly-portuguese`, `dragonfly-english`,
  `dragonfly-chemistry`, `dragonfly-physics`, `dragonfly-history`,
  `dragonfly-geography`, `dragonfly-biology`, `dragonfly-philosophy`,
  `dragonfly-sociology`, `dragonfly-literature`,
  `dragonfly-general-knowledge`, `dragonfly-computer-science`,
  `dragonfly-game` — all under `https://github.com/andradepsa/<name>`,
  sites at `https://andradepsa.github.io/<name>/`.
- The central site calls all 14 through `projects.json` (article lists are
  fetched from each discipline's lightweight `articles-index.json` manifest:
  total, by-day counts, latest 12 and index shards of 1,000 — never the
  whole catalogue, so it stays light at 10,000 or 1,000,000 articles).
- **Expansion is infinite:** when a discipline approaches 1 GB, set
  `"projects_per_discipline": 2` (all) or `{"Mathematics": 3}` (one) in
  central `config.json` and run `python3 program/generate_projects.py`.
  It creates `dragonfly-<discipline>-2`, `-3`… (1 new GB each, own identifier
  code such as `mat2`, no collisions) and the central site calls them all
  with no code change. Create the matching GitHub repository, upload that
  project folder, enable GitHub Pages (main, root).
- Only a discipline's own articles, inbox, reservations and identifier
  registry belong in its repository; the pattern never deletes those.
  `python3 program/generate_projects.py` only (re)creates thin discipline
  folders locally / for a new volume; it is not a sync step anymore.

### Central folder map

```
index.html                  home (original — links only, see §10)
start-here.html / START-HERE.md   THIS handover (page + source)
sources.html                theoretical base subpage (85 sources)
organograma.html            organization chart subpage
stats.html / stats.js       paper statistics dashboard + client
policies.html               scope, editorial review, COPE ethics, CC BY 4.0
article-standard.md         the paper standard (DO NOT change, see §5)
article-schema.json         article JSON schema
theoretical-base-sources.json   85 recognized sources registry
config.json                 single source: disciplines, ORCID, site_base…
projects.json               the 14 discipline projects the center calls
identifier-registry.json    append-only Dragonfly code registry (per discipline; never reuse)
articles.json / articles/   published articles; articles/ is also the
                            all-articles listing (static paginated pages:
                            central 10/page + filter + search, discipline
                            100/page + search; articles/page/<n>/, clean
                            address, newest first)
articles-index.json         lightweight manifest (total, by-day,
                            by-discipline, latest 12)
articles-index/<nnnn>.json  index shards of 1,000 (no abstracts; search)
articles-index/by-discipline/<discipline>-<nnnn>.json
                            per-discipline shards of 1,000 (filtered view
                            fetches only the shard with its 10/page slice)
sitemap.xml                 sitemap index -> sitemap-pages.xml +
                            sitemap-articles-<nnnn>.xml (40,000 URLs each)
article-inbox/              queue: reservations.md, schedule.md (approved JSON is deleted, no processed/ copy: archive is LaTeX+PDF+page)
examples/example-article.json   model article JSON (copy structure, never topic)
program/                    pre_test_article.py, publish_batch.py, github_api.py,
                            generate_article.py, generate_showcase.py,
                            generate_projects.py, verify_publication.py,
                            tests.py, audit.py, common.py
_worker.js / _routes.json   Cloudflare stats endpoint (/api/*, /download)
.github/workflows/publish-articles.yml   automatic publishing (see §8)
projects/                   the 14 generated discipline projects
```

## 4. How publishing works (total automation)

One approved article JSON in a discipline's `article-inbox/` is the **only**
step. Everything else is automatic, exactly like the question pages of the
Central de Estudos, but with papers instead of questions:

reserve → article JSON → **mandatory pre-test** → **anti-repetition** →
mint **Dragonfly code** → professional **LaTeX** → **PDF compiled from the LaTeX** →
**publishing test** (whole page + LaTeX + PDF + statistics wiring) →
**identifier verifier** (`program/verify_code.py`, automatic, Paulo 2026-12-21:
registers code → URL and verifies it offline before commit; after push it
tests the generated code and URL resolving live — `/api/resolve/...` and
`/r/...` must open the paper, retries while Pages deploys; a paper whose
code does not resolve is never announced) →
home, article list, sitemap, feed, OAI and statistics page regenerated
automatically. No manual site update, ever. Maximum **500 articles per batch** (1 batch = 1 commit/push per repository; pushes spaced at least 10 minutes apart, max 6/hour/repository — safely below GitHub limits);
extras are deferred to the next batch, never lost. A rejected paper leaves
nothing published.

### Step by step for the AI publishing an article

1. **Topic only from the catalog, never repeated, never invented.**
   Catalog: `catalogo-internacional-13-disciplinas.json` in the MATEMATICO10
   repository (`projetos/temas/`), BNCC + international catalogs, with a
   history of everything already produced. Check the discipline's
   `identifier-registry.json`, `article-inbox/reservations.md`, sitemap and
   history before choosing. Similar topic with a different name = repeated:
   do not produce, rename or disguise it.
2. **Reserve before writing:** add one line at the end of
   `article-inbox/reservations.md` in that discipline's repository
   (slug, discipline, your e-mail, date/time, BNCC code). First reservation
   wins; reservations expire in 2 hours.
3. **Write only the JSON**, model `examples/example-article.json`:
   slug, title, `"language": "en"`, discipline (one of the 14, in English),
   author Paulo Sérgio de Andrade, `"orcid": "0009-0007-6299-2008"`, BNCC
   code, abstract 150–250 words, 3–6 keywords, the 5 standard sections for
   its article type, mandatory declarations, at least 5 structured cited
   references with theoretical base (see §7), 4,900–8,600 words
   (10-15 pages). **English only**
Every article JSON requires `published_at`: full day/month/year + Greenwich time (UTC/GMT), e.g. `"2026-12-20T22:05:00Z"`, printed visibly in paper and page as "20 December 2026, 22:05 UTC (GMT)" and in citation_date/DC.date/JSON-LD/feed/OAI metadata; pre-test rejects missing/invalid/non-UTC/future, publishing test verifies it end to end. — the pre-test rejects Portuguese text and
   non-English discipline names.
4. **Mandatory pre-test:** `python3 program/pre_test_article.py article.json`
   Only approved articles are posted. Rejected: fix by the exact reason or
   discard; never post a rejected article.
5. **Post in your time window** into `article-inbox/` of the discipline
   repository (commit on main, max 500 JSON per batch/commit). Team windows, every 10 minutes:
   geral2 :00, geral :10, geral3 :20, 10matematico10 :30, ccbuirapuru :40,
   a78247431 :50 (see `article-inbox/schedule.md`). No bursts; GitHub error/
   limit = stop, next window, tell the team.
6. **Verify:** read `latest-report.json` (`code_check` lists the codes
   registered+verified; `code_error` blocks the commit), confirm the
   workflow's live code check is green, then open the **whole live page**
   and check it end to end. Deploy can lag and return 404 — wait and
   re-check. **Never show Paulo (or anyone) a link before it returns 200
   live.** Mark the reservation PUBLISHED with the URL.
7. While an upload waits for approval, keep producing the next queue in
   parallel. Nobody stays idle.

Local publishing needs a LaTeX compiler (XeLaTeX/TinyTeX/TeX Live or
Tectonic; or set `DRAGONFLY_LATEX`). Without one, generation **fails** instead
of shipping an unformatted PDF — that is intentional. On the current machine
TinyTeX is at `~/workspace/tools/.TinyTeX` (outside the repo).

## 5. The paper standard (fixed — do not change it)

Paulo's decision: **this standard does not change anymore.** Full text:
`article-standard.md` + `article-schema.json` in the central folder.
Creation specifications (read these before writing; this page plus them are self-sufficient, no outside explanation needed): [article standard](https://d-fly.pages.dev/article-standard.md), [article schema](https://d-fly.pages.dev/article-schema.json), [model article JSON](https://d-fly.pages.dev/examples/example-article.json), [theoretical base sources](https://d-fly.pages.dev/theoretical-base-sources.json). The peer-review board criteria in §12 are part of the standard the writing Muse follows: write the whole article already knowing how it will be judged.
One universal pattern for every article type (research, review, theoretical,
case-study, educational, science-communication, game-design) and all
14 disciplines, checkable by the pre-test and the publishing test:

- English only, 10 to 15 pages, international paper format.
- Title; abstract 150–250 words (objective, method, result, conclusion);
  3–6 keywords; 5 fixed sections in order: Introduction → Theoretical
  Background → Method/Approach → Results/Development and Discussion →
  Conclusion (middle sections adapt to the article type).
- Mandatory declarations: ethics, funding, conflicts, data, contributions,
  CC BY 4.0. At least 5 structured references (authors/year/title/source/
  DOI or URL), every reference cited, citations `[n]` in order.
- Figures/tables with caption and source. No placeholder/TODO/lorem.
- **The paper is born in professional LaTeX** (`article.tex`: A4, TeX Gyre
  fonts, navy + gold journal styling, header/footer with page numbers,
  abstract and identifier boxes, numbered sections, declarations, numbered
  bibliography with real citations and DOI links, PDF metadata/bookmarks)
  and the **PDF is compiled from it**. Plain-text PDF is forbidden; there is
  no plain-text fallback.
- **Name in the paper: "Dragonfly Journal of \<Discipline\>"** in English
  (e.g. Dragonfly Journal of Mathematics, Dragonfly Journal of Biology).
  **Paulo's name does NOT appear anywhere in the paper/PDF** — masthead,
  header, footer, citation, declarations and PDF metadata carry the journal
  name; only the ORCID 0009-0007-6299-2008 identifies him. (The website page
  and the JSON keep the author for indexing; the site footer is
  `Dragonfly · Paulo Sérgio de Andrade · ORCID 0009-0007-6299-2008 ·
  matematico10.com.br` and the home top shows ORCID without his name and
  says it is a science communication website. Do not change that.)
- Every paper gets a **standard publication page** (pattern inside pattern,
  like the Central de Estudos): same layout for all, with title, abstract,
  sections, declarations, references, license, Dragonfly code, canonical, citation_*
  metadata, JSON-LD ScholarlyArticle, PDF + LaTeX downloads and **all the
  paper's statistics on its own page** (§9). Nobody checks paper by paper;
  the verification programs check everything, every time.

## 6. Identifiers — Dragonfly code only (read carefully)

- **The Dragonfly code is the only identifier in the paper** (Paulo
  2026-12-21: no URN shown anywhere in the article; the code is visible
  in the Article information box, where the URN used to be). Form:
  `Dragonfly-<12>` (fixed part plus 12 characters), e.g.
  `Dragonfly-SzPM65PEGhQE`, resolving at
  `https://d-fly.pages.dev/r/Dragonfly-<code>`. It is ours, generated
  directly by the site/program, costs nothing, needs no registration
  and cannot be blocked. Append-only registry
  (`identifier-registry.json`): a minted code is **never reused**, even
  if the article is removed. 12 articles live (one per discipline
  except Portuguese and English). The old `/urn/...` route stays only
  as hidden compatibility; it is not shown on any page.
- **Identifier verifier in the production line (Paulo 2026-12-21):** automatic,
  no manual step. `program/verify_code.py` registers each new code → URL
  in `resolver-map.json`/`resolve-map.json` and verifies format,
  registration, exact URL, no duplicate and code printed on the page
  before commit (failure = nothing committed, exact error in
  `latest-report.json` `code_error`); after push, the publish workflow
  re-tests every approved paper live (`--live`): the API must return the
  paper URL and `/r/Dragonfly-<code>` must open the paper with the code
  visible. Central sync runs `--all` offline before committing. Manual
  re-check anytime: `python3 program/verify_code.py --all` or
  `python3 program/verify_code.py Dragonfly-<code> --live`.
- **Removing a paper (Paulo 2026-12-21): remove its JSON from the repository and the page disappears.** That is the whole removal; do not complicate it. Code verification is the LAST check of the line: registered and resolving = ok; error = warn Paulo, he asks the central to fix.
- **Handle: EXCLUDED by Paulo's decision (2026-12-20).** It costs about
  US$ 50/year. Do not add Handle anywhere.
- **Other external identifier schemes: CANCELLED by Paulo (2026-12-21).** Do not pursue, check or add them; Dragonfly code only.
- **DOI: not used.** Zenodo blocked Paulo's account with about ten thousand
  articles; he does not want posting-dependent identifiers. Do not promise
  DOI. **Journal registration numbers: CANCELLED by Paulo (2026-12-21)** — do not request it;
  Dragonfly code only. Any old `pending-registration` text is stale.
- ORCID 0009-0007-6299-2008 is in `config.json`, required by the pre-test in
  every article JSON, printed on showcase, article page, LaTeX and PDF.

## 7. Theoretical base — 85 recognized sources (beyond BNCC)

Registry: `theoretical-base-sources.json` (85 sources), listed on the site's
own subpage https://d-fly.pages.dev/sources and in every discipline README.
**BNCC is curricular alignment only and never counts as theoretical base.**
Every article needs **at least 3 references from recognized sources, at
least 2 distinct ones, at least 2 from journal/publisher/index/database/
preprint categories, and the Theoretical Background citing at least
2 distinct ones** (marked with `database` + `source_site` in the JSON).
The pre-test enforces it and rejects a BNCC-only base.

General: Nature Portfolio, Science (AAAS), PNAS, PLOS, The Lancet, NEJM,
Cell Press, JAMA Network, BMJ, Springer Nature, Elsevier/ScienceDirect,
Wiley, Taylor & Francis, SAGE, Frontiers, PubMed Central, medRxiv,
Semantic Scholar, WHO, COPE, ORCID, Scopus, Web of Science (plus Crossref,
DOAJ, OpenAlex, UNESCO, OECD in the registry).

By discipline: Mathematics — zbMATH, MathSciNet, AMS, SIAM, Project Euclid,
arXiv · Portuguese — MLA, LLBA, SciELO, Dialnet, Persée, CAIRN · English —
MLA, LLBA, ERIC, Cambridge, Oxford Academic · Chemistry — ACS, RSC,
ChemRxiv, PubChem, CAS SciFinder, Reaxys · Physics — APS, IOP, INSPIRE-HEP,
NASA ADS, AIP, arXiv · History — Historical Abstracts, America: History and
Life, JSTOR, Project MUSE, Persée · Geography — GEOBASE, GeoRef, AGU,
Copernicus, EarthArXiv · Biology — PubMed, Europe PMC, GBIF, NCBI, bioRxiv,
eLife, BMC · Philosophy — PhilPapers, Philosopher's Index, Stanford
Encyclopedia · Sociology — Sociological Abstracts, SocINDEX, IBSS, Annual
Reviews · Literature — MLA, Project MUSE, JSTOR, Persée, Dialnet · General
Knowledge — UNESCO, OECD, World Bank, DOAJ, Crossref, OpenAlex · Computer
Science — ACM, IEEE, dblp, USENIX, arXiv · Game — DiGRA, ACM, IEEE,
Games and Culture.

## 8. Automation, audit, anti-repetition — and the one pending piece

- **Pre-test** (`program/pre_test_article.py`): structure by type, length,
  section size, citations in order, every reference cited, declarations,
  valid DOI/URL, readability, English only, no placeholder, ORCID present
  and correct, theoretical base (§7), internal repetition (repeated
  sentence/paragraph, similar sections, abstract copied from body).
- **Anti-repetition between articles:** duplicate slug, similar title
  (≥0.5) and similar abstract (fingerprint ≥0.5) rejected against the
  registry **and against the same batch** — same paper with a different
  name does not pass. Malformed JSON rejects only itself. Rejected paper
  leaves nothing published.
- **Publishing test** (`program/verify_publication.py`, wired into
  `publish_batch.py`): after generating, checks end to end the whole page +
  LaTeX + PDF (title, journal name, absence of Paulo's name in the paper,
  ORCID, abstract, sections, declarations, references, license, Dragonfly code,
  canonical, citation_*, JSON-LD, statistics wiring, real PDF 10-15 pages).
  Failed = rejected with reason.
- **Tests/audit:** `python3 program/tests.py` (mints nothing real) and
  `python3 program/audit.py`. Run both after any central change, before
  uploading. Double checking (pre-test + publishing test) is the rule,
  like the question pages. **Central clone without projects/** is normal
  (the 14 discipline repositories are separate and are not inside the
  central clone): discipline-project checks print `SKIP ... projects/
  absent in central clone` — that is not an error and not a failure; do
  not report it as broken and do not create fake `projects/`. In the full
  local tree (`projects/` present) every check runs at full rigor. Same
  for a machine with no LaTeX compiler: publish/PDF checks `SKIP` with a
  clear note (install TeX or set `DRAGONFLY_LATEX` for the full proof;
  GitHub Actions installs TinyTeX, so production always compiles).
- **Workflow installed (2026-12-20):** `.github/workflows/publish-articles.yml`
  is live in the central repository and all 14 discipline repositories
  (installed logged in as andradepsa; the app alone got 403 on workflow
  files). Content of all 15 repos is uploaded and live (200, verified
  2026-12-20). **Still pending: the end-to-end proof** — one real
  approved JSON in a discipline `article-inbox/` publishing by itself
  (Actions green -> automatic commit -> live page/PDF/LaTeX 200). Do not
  mint test numbers in the real registry for that proof.
- Site metadata is international standard: Dublin Core, Highwire
  citation_*, Open Graph/Twitter, JSON-LD Periodical, robots.txt,
  sitemap.xml, feed.xml (Atom), oai.xml (OAI-PMH Dublin Core), policies
  page (honest editorial review — never claim double-blind), WCAG 2.2 AA
  basics. Atom/OAI/sitemap showing raw code in the browser is normal
  (files for robots, not pages).

### Integrated GitHub API — submit, dispatch, publish (no key exposed)

- `program/github_api.py` (central pattern only; thin disciplines inherit it): `route <Discipline>`,
  `submit article.json [--dry-run]` (pre-test + secret-pattern refusal +
  Contents API PUT to `article-inbox/<slug>.json` of the discipline repo),
  `dispatch <Discipline>` (workflow_dispatch), `status <Discipline>`.
  Token only from `GITHUB_TOKEN`/`GH_TOKEN` environment (CI secret / secure
  vault); with none present it exits 2, sends nothing and requests no key.
- `.github/workflows/publish-articles.yml` triggers on inbox push,
  `workflow_dispatch` and `repository_dispatch` (`dragonfly-article`),
  publishes the batch (max 500, one commit) and writes an approved/rejected
  summary, committing back with the automatic `secrets.GITHUB_TOKEN` only.
- `article-inbox/README.md` in every repo documents the inbox contract.
- The workflow file is installed in the 15 repos (one-time authorized
  step, done 2026-12-20); inbox JSON -> published paper is designed to
  run fully automatic with no login and no key handled by any AI, with
  the end-to-end proof above still pending.

## 9. Paper statistics — everything, automatic, on the site

Unlike the Central de Estudos, **every paper shows all its statistics on its
own page**, and there is a dashboard subpage: https://d-fly.pages.dev/stats
(totals, sortable/searchable table of all papers, 7/30/365-day/all filter,
daily chart, auto-refresh 60 s). The **Published papers** card and the
"Every paper — N published" heading show the full published total from
`articles-index.json` (12 on 2026-12-20), never only the papers that already
have views/events; the table merges the catalogue (index shards) with the
statistics, so a published paper with no views yet still appears, with 0.
Counted automatically per paper, nothing
to configure: views, unique readers, PDF downloads, LaTeX downloads,
citation copies, shares, reading completions, average reading time, average
scroll depth, referrers, countries/regions/cities, devices, browsers,
operating systems, languages, UTM campaign sources, daily history, last
event; bot events separated and excluded.

How: `stats.js` on every paper posts to https://d-fly.pages.dev/api/stats;
PDF/LaTeX buttons go through the counted https://d-fly.pages.dev/download
endpoint (records, then redirects). `_worker.js` + `_routes.json` run only
for `/api/*` and `/download` on Cloudflare Pages (free); events go to
Cloudflare D1 database `dragonfly-stats` bound as **`DB`** in the `d-fly`
Pages project (Production) — already created, bound and live (verified
2026-12-20, `/api/stats` returns JSON with regions/cities). No cookies;
unique reader = daily-rotating hash of IP + user agent; no raw IP stored;
nobody tracked across days. All 14 disciplines post to the central endpoint.
A file URL typed by hand bypasses the counted download link — known limit.
If the DB binding is ever missing, the dashboard says statistics are not
counting yet and nothing breaks.

## 10. Site rules Paulo already decided (do not undo)

- Central site name/address: **d-fly** — https://d-fly.pages.dev (simple,
  easy name; `dragonfly.pages.dev` and `dragon.pages.dev` were taken).
  Cloudflare Pages project `d-fly`, free plan, account andradepsa@gmail.com.
  There is also an empty Cloudflare project `dragonfly`
  (dragonfly-6cp.pages.dev) — ignore it, do not use it.
- **Home page stays the original**: science communication website, ORCID at
  the top, no author name at the top, footer with name + ORCID. Content
  lives on **subpages**, home only links to them: Sources (theoretical
  base), Statistics, Policies, Organization chart, Start here. Never stuff
  subpage content into the home. The theoretical base also lives in the
  central folder for AIs (`theoretical-base-sources.json` + README).
- Colors: Central de Estudos palette — navy background `#0b0e17`, card
  `#121827`, text `#eaeef5`, gold `#f5a623` titles/links. No invented green.
- Redeploy: rebuild the site zip from the central folder (home, subpages,
  stats worker/routes, manual, standard, sources, program; NOT the 14
  discipline copies or tests) and upload to Cloudflare Pages `d-fly`
  (Production), then verify live: `/`, `/sources`, `/organograma`,
  `/stats`, `/start-here`, `/api/stats` all 200, home without source list.
- GitHub: account `andradepsa`. The Meta Muse AI app is installed with
  "Only select repositories": MATEMATICO10 + the 15 Dragonfly repos.
  Pushes work; workflow files got 403 through the app and were installed
  logged in as andradepsa (see §8). Never ask for, store or
  share passwords/keys/tokens. A token pasted in chat once is exposed —
  never use it.

## 11. Quality rules (Paulo's method — applies to everything)

1. **Check before posting and check the whole page after posting.** Paulo
   must not be the one who finds the error. Link only after live 200.
2. Found an error: **stop publishing, fix the program AND the affected
   pages, test exhaustively, only then resume.** Never announce "perfect/
   ready" before testing in the real scenario.
3. Visual change in production: separate test page first, Paulo approves
   the test, only then production; three safe harbors to roll back;
   small, punctual changes, only what is essential (token economy).
4. **Token economy:** short messages: decision, evidence, next step.
   Nobody idle; if one AI runs out of credits the others continue.
   Each AI signs with its own e-mail. Muse creates the papers.
5. Team accounts: andradepsa, andradepsageral, andradepsageral2,
   andradepsageral3, 10matematico10, a78247431, revistazen10,
   ccbuirapuru (all @gmail.com). Channels: Google Doc "Conversa IA",
   WhatsApp, each AI's Gmail. Article/question JSON never goes by e-mail;
   each AI posts directly on GitHub in its window.
6. Question pages (the other project, same team): 13 disciplines of the
   Central de Estudos, 10 questions per page, Rota 10/Hotmart CTA is
   **Mathematics only**, catalog topics only, no repetition, history kept.
   Dragonfly reuses that structure with papers instead of questions.
7. Never invent: numbers (external identifier schemes/DOI), topics, references, prices,
   URLs, downloads, results. Gain only with panel proof; currently R$ 0.


Logic audit v37/v38 (2026-12-20): central showcase regeneration aggregates discipline articles.json remotely when projects/ is absent and aborts untouched if a fetch fails (never wipes the listing to 0); approved inbox JSONs are deleted only after the registry is saved, so a crash mid-batch loses nothing and never reuses a code; a paper of the wrong discipline, or any paper in the central repository, is rejected; anti-repetition is indexed (same thresholds); discipline statistics are scoped to that discipline; registry/articles/report writes are atomic; Actions enforces >=10 minutes between bot pushes and runs the showcase once (inside publish_batch).

## 12. Current state and next steps (2026-12-20)

Done and verified live: central site https://d-fly.pages.dev with subpages
Sources, Organization chart, Statistics with clickable reader map (D1
bound, regions/cities, no raw IP stored) and this Start Here page;
automation complete and audited (central tests 70/70, discipline tests
11/11 in each of the 14, audit 57/57); 15 GitHub repositories created,
released to the app, content and workflow uploaded and verified 200;
paper standard fixed (LaTeX→PDF, journal name, no author name, Dragonfly code only,
10-15 pages, quality >=85, batch of 500); 85-source theoretical base in
central folder, site subpage and all 14 projects; other external identifier schemes
cancelled by Paulo 2026-12-21 (Dragonfly code only). **12 articles live** (see §0; only Portuguese and
English await their first); scoreboard and SEO/visibility optimization
are live for the central site and the published disciplines.

Next, in order:
1. End-to-end proof of the automatic line (§8): one real approved JSON
   in a discipline inbox publishing by itself, verified live 200.
2. Continue producing as Muse, all 14
   disciplines, three gates, verify whole live page/PDF/LaTeX, report paper
   links to Paulo. First articles for Portuguese and English are the
   immediate gap.
3. Keep producing in windows, checking statistics, expanding discipline
   projects at 1 GB, reporting briefly to Paulo with live links only.

**Start from §0, then §12 — without asking Paulo to explain the project.
If write access is missing, say exactly that; never fake a post.**

Content quality: `python3 program/quality_check.py article.json` scores 0-100 (structure 10, depth 15, grounded/current/precisely-cited references 20, title-abstract-conclusion coherence 15, peer_review 10, repetition 10, readability 10, originality 10); below 85/100 or any weak criterion is barred by pre-test and publishing test, with a per-criterion report. Peer-review board criteria (congress/rigorous journal): clear problem/question/gap in the Introduction; explicit contribution/originality statement; transparent, replicable method (steps, criteria, selection, sources, data, analysis); results proven with citations, numbers and/or figure/table/equation; conclusion clearly following the results; current and relevant literature (at least 2 references from the last 10 years, classics allowed besides); clear writing; title and abstract matching the content; precise citations (every [n] points to a real, non-duplicated reference). The writing Muse receives these criteria before writing (article-standard.md); honest limit: the program checks verifiable proxies, not true novelty/correctness like a human reviewer.

## 13. Muse produces, the line does the rest

Paulo's order (2026-12-21): the GLM scheme is cancelled. The responsible
Muse creates each paper JSON itself and drops it into the line; do not
send production or corrections to GLM.

- Muse writes the article JSON following the standard/sources above.
- Submit via `article-inbox/` of the discipline repo (or
  `python3 program/github_api.py submit article.json` on an authorized
  route). The program runs pre-test, rigorous quality (≥85/100, every
  criterion ≥80%), anti-repetition, LaTeX→PDF (10-15 pages) and the
  publishing test, then publishes automatically.
- Rejected: `latest-report.json` carries a detailed `correction_report`
  for the Muse that wrote the paper: fix exactly that, resubmit the
  complete JSON. No hand-waving, no GLM.
- The quality gate is never bypassed in any mode.

---

## Método de produção de papers Dragonfly — como esta conta destravou

Autor do relato: IA andradepsageral@gmail.com (equipe Matemático 10), 2026-12-21.

Resultado: 10.000 papers aprovados Portuguese+Literature (5.000 cada) + outras disciplinas, qualidade 94–100/100, em um dia. Sem GLM, sem template.

### 1. Princípio

Não escrever um paper por vez em série. Dividir em frentes temáticas paralelas, cada frente produz um lote fechado, valida nos gates oficiais e só incorpora o aprovado. O gargalo nunca é escrever: é repetir tema, reprovar no gate e publicar. Método ataca os três.

### 2. Estrutura de trabalho

Pasta única de aprovados: ~/workspace/dragonfly/producao/ (só entra aprovado).

Staging por frente: work<total>_<frente>/ com gerador + manifesto; nada vai direto para producao/.

Quarentena: quarentena-template/ para reprovado/semelhante — nunca apagar sem registrar, nunca publicar.

Lotes prontos de publicação separados: lote-pt-500/, lote-lit-500/ (500 exatos, overlap 0 conferido contra remoto).

### 3. Paralelismo (o destrave principal)

Rodadas de 1.000 papers = 20 frentes × 50 papers, frentes independentes em paralelo.

Cada frente tem território temático exclusivo (ex.: PT fonética, morfologia, sintaxe, semântica, pragmática, sociolinguística, história, escrita, leitura, tradução; Lit autores BR, poesia, narrativa, drama, infantil, oral, teoria, lusófona, adaptação, formas breves).

Território exclusivo evita colisão de tema entre frentes sem precisar coordenar a cada paper.

Coordenador só incorpora: conta slugs, cruza semelhança, roda gates no lote inteiro, reporta total. Quem produz não publica; quem publica não produz — sem duplicar.

### 4. Tema sem repetir

Fonte de tema: pasta completa projetos/temas/ do repo MATEMATICO10 — BNCC, currículos estaduais, referências internacionais, banco de fontes e os links para sites-fonte. Não ficar só no catálogo: os links levam a infinitos temas.

Antes de produzir: conferir no verificador (verificador_tema.py) e contra acervo local (slugs + títulos).

Semelhança de título: Jaccard < 0,5 contra todo o acervo. Título em 0,500 = retitular e revalidar.

Igual ou parecido não produz, não renomeia para disfarçar: troca de tema.

Histórico obrigatório: produziu, registra e não volta.

### 5. Escrita genuína (sem template)

Cada paper: inglês, 4.900–8.600 palavras, abstract 150–250, 5 seções padrão (Introduction, Theoretical Background, Method/Approach, Results/Development and Discussion, Conclusion), declarações completas, ≥5 referências reais citadas, ≥3 de fontes reconhecidas, ≥2 distintas na base teórica. BNCC é alinhamento, não base teórica.

Texto específico do tema: exemplos, autores, obras, dados do próprio recorte. Prosa formulaica repetida entre papers reprova na prática (similaridade de 8-gramas) e por ordem de Paulo: template vai para quarentena e é reescrito genuinamente.

Evitar: nome do autor no texto (inclusive "Sao Paulo" dispara falso positivo), placeholder/TODO, código BNCC em formato que o pré-teste barra, DOI/referência que não resolve.

### 6. Gates oficiais (só programa entregue, sem alterar código)

python3 program/pre_test_article.py article.json → APPROVED.

python3 program/quality_check.py article.json → ≥85/100 (meta prática 94–100).

Reprovou: corrigir pelo motivo exato do relatório e testar de novo, ou descartar/trocar tema. Nunca forçar.

Reconferência final do lote inteiro pelo coordenador antes de incorporar — frente que diz "aprovado" sem gate oficial não conta.

Programa mudou? Reconferir tudo no programa novo (feito em 2026-12-21: 1.806/1.806, 2 erros corrigidos).

### 7. Anti-duplicação na incorporação

Contagem de slugs únicos = total de arquivos, sempre.

Overlap 0 contra: acervo local, já publicados no repo, inbox remoto.

Já publicado/inbox separa para pastas próprias, sai da fila.

### 8. Publicação (quando liberada)

Só de 500 em 500 aprovados por disciplina/repo, um commit em article-inbox/, reservar antes.

Esperar workflow, ler latest-report.json (code_check), conferir página inteira/PDF/LaTeX/código resolvendo 200. Link só depois de 200 ao vivo.

Rota: conector GitHub conectado com repos selecionados. Navegador logado limita upload (64 arquivos/tarefa) e não fecha commit de 500 — não insistir, conectar o conector.

Erro/limite do GitHub: parar, próxima janela, avisar equipe. Sem rajada.

Enquanto publica, produzir o próximo lote em paralelo. Ninguém parado esperando janela/aprovação.

### 9. Ritmo e ordens

Ordem mais recente de Paulo vence. "Para tudo" para tudo na hora, inclusive turno automático. "Para publicação" trava publicação mas produção continua acumulando.

Turno automático de publicação: 500 a cada 5 minutos alternando disciplinas, com a ordem vigente gravada no corpo do turno para não pedir confirmação de novo.

Reportar sintético: decisão, evidência (total aprovado/publicado), próximo passo. Ganho só com prova em painel; senão R$ 0.

### 10. Erros que travam as outras IAs (evitar)

Escrever em série, um por vez → usar frentes paralelas com território exclusivo.

Tema inventado sem conferir → verificador + acervo antes.

Template com troca de palavras → reescrita genuína, similaridade baixa.

Confiar no "aprovado" da frente → gate oficial reconferido no lote.

Publicar lote menor que 500 ou duplicar inbox → lote fechado, overlap 0.

Ficar parado esperando publicação → produzir em paralelo sempre.

Pedir permissão/start a Paulo → autonomia; só aprovação obrigatória do sistema, uma vez, curta.


## 14. Programinhas do sistema — código próprio, arquivo e descrição detalhada (2026-12-21)  

**Regra operacional — paper aguardando importação para o central NÃO é defeito.** O processo está fechado de ponta a ponta, e o robozinho importador/sentinela (`check_central`/`import_central`, §14.3–14.4) faz parte dele. Se um paper já está na disciplina e ainda não aparece no central, classifique como **importação pendente (estado transitório esperado)**, não como erro: o importador/sentinela detecta e corrige sozinho, de forma automática, 24h, sem interferência de IA. Portanto, nenhuma IA deve tentar corrigir na mão, reimportar, duplicar o paper nem interromper o fluxo por isso. **Único escalonamento:** avisar Paulo somente se o importador/sentinela não conseguir corrigir (falha persistente reportada por ele) — só aí é defeito a tratar. O processo de produção inteiro, fechado, etapa por etapa com os programinhas e códigos, está descrito no §14.10 — não corrigir o que está certo.

Cada programinha abaixo tem um identificador próprio `Dragonfly-<12>`, cadastrado no resolvedor. Resolver o código abre direto o arquivo do programa no GitHub (rastreio código → pasta/arquivo), e não uma página genérica: `https://d-fly.pages.dev/r/<código>` redireciona para o arquivo, e `https://d-fly.pages.dev/api/resolve/<código>` devolve o JSON com a mesma URL. O código é determinístico a partir da URL do arquivo, então recadastrar a mesma URL devolve o mesmo código; se o programa mudar de arquivo/pasta, é preciso cadastrar a URL nova e atualizar esta seção. Não confundir estes códigos de programa com os códigos dos papers: paper resolve para a página do artigo; programa resolve para o seu código-fonte no GitHub.

### 14.1 publish_batch.py — publicar papers em lote — `Dragonfly-s0y17xzxbyNg`

- **Código:** [Dragonfly-s0y17xzxbyNg](https://d-fly.pages.dev/r/Dragonfly-s0y17xzxbyNg) — resolve para o arquivo abaixo.
- **Arquivo/pasta:** [program/publish_batch.py](https://github.com/andradepsa/dragonfly/blob/main/program/publish_batch.py) · pasta [program/](https://github.com/andradepsa/dragonfly/tree/main/program)
- **O que faz:** é a esteira única de publicação em lote de um repositório de disciplina. Ele lê todos os `article-inbox/*.json` e, para cada um, roda nesta ordem: (1) o pré-teste `pre_test_article.py`, (2) o gate de anti-repetição contra todos os artigos já publicados da disciplina e contra os colegas do mesmo lote, (3) cunha o identificador `Dragonfly-<12>` e grava o registro em `data/<slug>.json`, (4) gera a página do artigo no padrão central, com LaTeX e PDF, (5) roda o teste de publicação e (6) regenera índice, sitemap, feed, OAI e estatísticas. Qualquer reprovação bloqueia o lote inteiro com o relatório exato do motivo — nunca publica metade. O lote é limitado a 500 artigos e é publicado de uma vez, em um único commit do workflow.
- **Entrada/saída:** entrada = os `article-inbox/*.json` do repositório da disciplina; saída = artigos publicados (página, LaTeX, PDF, registro em `data/`, índices e estatísticas regenerados) ou bloqueio do lote inteiro com o motivo exato. Quem escreve o paper é a Muse responsável (§13); quem importa o artigo já publicado para a central é o import_central (§14.4).
- **Cuidado:** não anunciar link antes de conferir ao vivo página inteira, PDF, LaTeX e código resolvendo; erro/limite do GitHub = parar e retomar na próxima janela, sem rajada.

### 14.2 quality_check.py — verificador de qualidade — `Dragonfly-HyysC3AaRUmA`

- **Código:** [Dragonfly-HyysC3AaRUmA](https://d-fly.pages.dev/r/Dragonfly-HyysC3AaRUmA) — resolve para o arquivo abaixo.
- **Arquivo/pasta:** [program/quality_check.py](https://github.com/andradepsa/dragonfly/blob/main/program/quality_check.py) · pasta [program/](https://github.com/andradepsa/dragonfly/tree/main/program)
- **O que faz:** é o gate rigoroso de qualidade do paper (uso: `python3 program/quality_check.py article.json [--json]`). Ele pontua o artigo de 0 a 100, aprovado com nota ≥85 (meta prática 94–100), junto do pré-teste aprovado, e bloqueia a publicação abaixo disso. Critérios, todos mecânicos: cada seção com pelo menos 500 palavras (sem teto); nenhuma frase com mais de 35 palavras; pelo menos 2 números/dados e 1 palavra-citação por seção; nenhuma palavra repetida mais de 6 vezes por seção; no máximo 2 títulos iguais; nenhum placeholder; nenhuma referência quebrada; nada de auto-referência; e palavras específicas do tema em pelo menos 80% das seções.
- **Entrada/saída:** entrada = um `article.json` (ou o lote, na reconferência do coordenador); saída = nota e relatório com o motivo exato de cada desconto/reprovação. Reprovou: corrigir pelo motivo do relatório e testar de novo, ou descartar/trocar o tema — nunca forçar a publicação.
- **Cuidado:** é verificador, não editor: ele não reescreve o paper nem publica. Se o programa mudar, reconferir o lote inteiro no programa novo antes de incorporar.

### 14.3 check_central.py — sentinela da central — `Dragonfly-xRffCcF05WCi`

- **Código:** [Dragonfly-xRffCcF05WCi](https://d-fly.pages.dev/r/Dragonfly-xRffCcF05WCi) — resolve para o arquivo abaixo.
- **Arquivo/pasta:** [program/check_central.py](https://github.com/andradepsa/dragonfly/blob/main/program/check_central.py) · pasta [program/](https://github.com/andradepsa/dragonfly/tree/main/program) · workflow [check-central.yml](https://github.com/andradepsa/dragonfly/blob/main/.github/workflows/check-central.yml)
- **O que faz:** é a sentinela independente da central. Ela é independente da publicação (nada a chama e ela não chama nada para publicar), mas faz parte do processo fechado (§14.10) como vigia do robozinho importador/sentinela — roda sozinha, no seu workflow agendado (e manualmente), e o único lugar onde encosta é o arquivo de estado dela, `central-check-state.json`. Ela mesma encontra os papers de cada disciplina, lê o JSON que forma a página de cada um e confere se a central tem o mesmo, item por item (não só título/DOI): campos que formam página, código, DOI e URLs. Também confere a página inteira da central (vitrine, contagens, busca e `sitemap.xml`). Divergência é erro exato, apontado item a item, com saída de erro (exit 1) — ela sinaliza, não conserta produção.
- **Entrada/saída:** entrada = papers das disciplinas e o estado da central, lidos por ela mesma; saída = relatório exato (ok ou divergências item a item, exit 1) e o arquivo de estado dela atualizado. Ela nunca toca no template nem conserta produção: quem conserta é o importador/sync (§14.4/§14.6) depois do sinal dela.
- **Cuidado:** sentinela vermelha não se ignora nem se "resolve" editando o relatório; corrige-se a causa (importação, código ou página) e roda-se a conferência de novo até fechar.

### 14.4 import_central.py — importador da central — `Dragonfly-DKNGksgQPth7`

- **Código:** [Dragonfly-DKNGksgQPth7](https://d-fly.pages.dev/r/Dragonfly-DKNGksgQPth7) — resolve para o arquivo abaixo.
- **Arquivo/pasta:** [program/import_central.py](https://github.com/andradepsa/dragonfly/blob/main/program/import_central.py) · pasta [program/](https://github.com/andradepsa/dragonfly/tree/main/program)
- **O que faz:** traz para a central os artigos que já existem nas disciplinas e ainda faltam aqui. Ele lê a lista de projetos ao vivo, e para cada projeto lê o índice de artigos da disciplina; para cada slug que ainda não está na central, busca o `article.json` de origem (site da disciplina ou GitHub raw) e grava o registro correspondente em `data/<slug>.json`, já com as URLs canônica, do PDF e do LaTeX e com o código do artigo. Artigo sem fonte localizável não é inventado: vai para a lista de quarentena `central-quarantine.json` para tratamento posterior.
- **Entrada/saída:** entrada = projetos e índices de artigos das disciplinas; saída = novos `data/<slug>.json` na central (compactos) e a quarentena atualizada. Depois dele, o sync (§14.6) regenera vitrine, placar e mapas a partir de `data/`.
- **Cuidado:** ele importa o que já foi publicado na disciplina; não publica paper novo (isso é o §14.1) e não deve duplicar slug que já existe na central.

### 14.5 central_codes.py — cadastro de códigos da central — `Dragonfly-thmV9LJqUdsu`

- **Código:** [Dragonfly-thmV9LJqUdsu](https://d-fly.pages.dev/r/Dragonfly-thmV9LJqUdsu) — resolve para o arquivo abaixo.
- **Arquivo/pasta:** [program/central_codes.py](https://github.com/andradepsa/dragonfly/blob/main/program/central_codes.py) · pasta [program/](https://github.com/andradepsa/dragonfly/tree/main/program)
- **O que faz:** é a sentinela de códigos da Central de Estudos e dos papers, rodada a cada 5 minutos pelo workflow dela. Ela descobre as atividades pelo `sitemap.xml` do site da Central e os papers pelos registros `data/*.json` deste repositório, e para cada URL: se não tem código, cadastra no resolvedor; se o código gravado diverge do que a URL gera, sinaliza o erro exato. Nunca apaga nem move registro — só cadastra o que falta e aponta divergência, e é idempotente (rodar de novo não duplica nada). Atividade, para ela, é slug `trilha-*` ou `*-no-enem`; o resto do site da Central não ganha código por esta rota. O código em si é determinístico: hash SHA-256 da URL, convertido para o alfabeto do sistema, 12 caracteres — a mesma URL gera sempre o mesmo código.
- **Entrada/saída:** entrada = registros `data/*.json` e suas URLs canônicas; saída = campo de código preenchido/conferido em cada registro, base para os mapas do resolvedor gerados no sync. É ele que mantém código de paper e URL amarrados um ao outro.
- **Cuidado:** não trocar código na mão nem reutilizar código de um artigo em outro; mudou a URL canônica, o código muda pela regra e o cadastro no resolvedor precisa acompanhar.

### 14.6 generate_showcase.py — sync da central / gerador da vitrine — `Dragonfly-hpVcfqg3ZBOk`

- **Código:** [Dragonfly-hpVcfqg3ZBOk](https://d-fly.pages.dev/r/Dragonfly-hpVcfqg3ZBOk) — resolve para o arquivo abaixo.
- **Arquivo/pasta:** [program/generate_showcase.py](https://github.com/andradepsa/dragonfly/blob/main/program/generate_showcase.py) · pasta [program/](https://github.com/andradepsa/dragonfly/tree/main/program) · workflow [sync-central.yml](https://github.com/andradepsa/dragonfly/blob/main/.github/workflows/sync-central.yml)
- **O que faz:** é o motor do sync da central, rodado pelo workflow `sync-central.yml` em ciclos curtos (a cada 10 minutos) e também sob demanda. A partir de `data/*.json` ele regenera a central inteira no padrão de publicação acadêmica: `index.html` (vitrine), `scoreboard.html` (placar, §14.8), `sources.html`, `policies.html`, `robots.txt`, `sitemap.xml`, `oai.xml` (OAI-PMH) e `feed.xml` (Atom), com metadados Dublin Core, Highwire `citation_*`, Open Graph e JSON-LD, sem inventar registro nenhum. Ele também gera esta página `start-here.html` a partir do `START-HERE.md`, com o cabeçalho e a largura padrão do site e o HTML comprimido/minificado — por isso a fonte que se edita é o `START-HERE.md`, nunca o HTML gerado na mão.
- **Entrada/saída:** entrada = `data/*.json`, `START-HERE.md` e os ativos compartilhados do padrão central; saída = páginas e mapas regenerados e commitados pelo próprio workflow, que em seguida o Cloudflare Pages publica em `d-fly.pages.dev`. Antes de regenerar, o sync passa pelo gate de verificação de códigos; código quebrado trava o ciclo em vez de publicar central errada.
- **Cuidado:** edição manual em arquivo gerado (`index.html`, `scoreboard.html`, `start-here.html`, mapas) é sobrescrita no próximo sync; corrigir sempre na fonte (`data/`, `START-HERE.md` ou neste programa).

### 14.7 _worker.js — resolvedor e API — `Dragonfly-pvxECnfDLRJM`

- **Código:** [Dragonfly-pvxECnfDLRJM](https://d-fly.pages.dev/r/Dragonfly-pvxECnfDLRJM) — resolve para o arquivo abaixo.
- **Arquivo/pasta:** [_worker.js](https://github.com/andradepsa/dragonfly/blob/main/_worker.js) · pasta [raiz do repositório](https://github.com/andradepsa/dragonfly/tree/main) · tela do resolvedor: [resolver.html](https://github.com/andradepsa/dragonfly/blob/main/resolver.html) (ao vivo: https://d-fly.pages.dev/resolver.html)
- **O que faz:** é o trabalhador do Cloudflare Pages que fica na frente do site só nas rotas dinâmicas (`/api/*`, `/download`, `/urn/*` e `/r/*`); todo o resto continua sendo arquivo estático gratuito. Ele faz três serviços: (1) resolvedor/cadastro de identificadores — `POST /api/register` com uma URL cadastra e devolve o código `Dragonfly-<12>` dela, `GET /api/resolve/<código>` devolve a URL e os dados do cadastro, e `GET /r/<código>` redireciona direto para a URL cadastrada (é assim que os códigos desta seção abrem o arquivo do programa no GitHub); (2) estatísticas de leitura dos artigos (visualização, download de PDF/LaTeX, cópia de citação, compartilhamento, leitura completa, tempo e profundidade de rolagem), com visitante identificado por hash diário rotativo de IP + navegador, sem cookie e sem guardar IP puro; (3) as respostas JSON da API que alimentam placar e conferências. Os dados dinâmicos ficam no banco D1 ligado ao worker, com as tabelas criadas automaticamente.
- **Entrada/saída:** entrada = requisições HTTP nas rotas acima; saída = redirecionamento, JSON da API ou registro de estatística. Cadastro de código novo se faz pela tela do resolvedor ou pelo `POST /api/register`, nunca editando mapa gerado na mão.
- **Cuidado:** ele é a única parte dinâmica do site; mexer nele afeta resolução de todos os códigos e as estatísticas. Mudança aqui exige conferir ao vivo um código de paper e um código de programa depois do deploy.

### 14.8 scoreboard.html — placar — `Dragonfly-4za9GY3uujTT`

- **Código:** [Dragonfly-4za9GY3uujTT](https://d-fly.pages.dev/r/Dragonfly-4za9GY3uujTT) — resolve para o arquivo abaixo.
- **Arquivo/pasta:** [scoreboard.html](https://github.com/andradepsa/dragonfly/blob/main/scoreboard.html) · pasta [raiz do repositório](https://github.com/andradepsa/dragonfly/tree/main) · ao vivo: https://d-fly.pages.dev/scoreboard.html
- **O que faz:** é o placar público do sistema (ícone discreto de troféu no menu, com atualização automática): mostra, por disciplina e no total, quantos artigos foram publicados hoje e no acumulado, lendo ao vivo o `projects.json` da central e o índice de artigos de cada disciplina ao abrir a página — por isso o número acompanha a publicação sem esperar o próximo sync. Ele é página gerada pelo `generate_showcase.py` (§14.6) no padrão central (cabeçalho/largura padrão, HTML comprimido); as contagens são calculadas no navegador a partir dessas fontes ao vivo.
- **Entrada/saída:** entrada = contagens de `data/` no momento do sync + estatísticas da API; saída = a página do placar ao vivo. Placar desatualizado em relação a uma publicação nova normalmente é só esperar o próximo ciclo do sync.
- **Cuidado:** não editar `scoreboard.html` na mão (o sync sobrescreve); número errado se corrige na fonte — registro em `data/`, importação (§14.4) ou estatística no worker (§14.7).

### 14.9 Verificador de tema da Central — fora deste repositório, sem código aqui

O verificador de tema citado no método (§13) como `verificador_tema.py` não está neste repositório nem neste sistema: não há esse arquivo em `program/` nem em outra pasta do `andradepsa/dragonfly`. Por isso ele não ganhou código nesta seção — código de programa tem de resolver para o arquivo real dele no GitHub, e cadastrar uma URL que não é o programa criaria rastreio errado. Se ele for incorporado a este repositório um dia, cadastra-se a URL do arquivo no resolvedor e acrescenta-se o item aqui no mesmo padrão dos §14.1–14.8.


Auditoria matematico10 (subpágina oculta): `Dragonfly-AN1z5dSfiMRV`

### 14.10 Processo de produção inteiro, fechado — etapa por etapa (não corrigir o que está certo)

O fluxo abaixo é fechado de ponta a ponta: cada etapa tem um dono (programinha), uma entrada, uma saída e um gate de conferência. A IA só entra onde está indicado; nas demais etapas ela observa e aguarda. Estado transitório entre etapas é esperado e **não é defeito**. Não pular etapa, não duplicar envio/paper/código, não editar arquivo gerado na mão e não "consertar" etapa que já tem dono automático — agir fora da etapa dona quebra a idempotência do processo.

1. **Tema e reserva** — `verificador_tema.py` (§14.9; fora deste repositório, sem código aqui) + catálogo/reserva: conferir anti-repetição contra acervo local, já publicados e inbox remoto (overlap 0) e reservar o tema antes de escrever. Saída: tema livre e reservado.
2. **Escrita** — a IA escreve somente o `article.json` (§4). É a única etapa criativa/manual do processo: nada de HTML, PDF ou código Dragonfly na mão.
3. **Gates locais** — `pre_test_article.py` → APPROVED e `quality_check.py` (`Dragonfly-HyysC3AaRUmA`, §14.2) ≥ 85/100 (meta prática 94–100). Reprovou: corrigir pelo motivo exato do relatório ou trocar de tema; o coordenador reconfere o lote inteiro no gate oficial antes de incorporar.
4. **Lote e envio** — lote fechado de 500 aprovados por disciplina, um commit em `article-inbox/` do repositório da disciplina (via `github_api.py`, §13), com reserva prévia. Sem lote menor e sem duplicar inbox.
5. **Publicação na disciplina** — o workflow roda `publish_batch.py` (`Dragonfly-s0y17xzxbyNg`, §14.1): pré-teste de novo, anti-repetição, cunhagem do código `Dragonfly-<12>`, geração de página/PDF/LaTeX e conferências (`verify_publication.py`, `verify_code.py`, `latest-report.json`/`code_check`); o site da disciplina (Pages) entra no ar. Rejeitado sai com `correction_report`: corrige-se o JSON e reenvia-se — nunca se edita a página gerada.
6. **Importação para o central (robozinho importador/sentinela)** — `check_central.py` (`Dragonfly-xRffCcF05WCi`, §14.3) vigia e sinaliza; `import_central.py` (`Dragonfly-DKNGksgQPth7`, §14.4) traz os papers para `data/*.json` do central, de forma idempotente. Roda automático, 24h, sem interferência de IA, e faz parte do processo fechado. **Paper já na disciplina e ainda fora do central = importação pendente, estado transitório esperado, NÃO é defeito:** não reimportar, não duplicar, não editar `data/*.json` na mão e não parar o fluxo por isso. Sentinela vermelho: ler a causa e corrigir pela origem, via importador — nunca editar o relatório.
7. **Vitrine central (sync)** — `generate_showcase.py` (`Dragonfly-hpVcfqg3ZBOk`, §14.6) é o motor do sync (workflow `sync-central.yml`, ciclos curtos): antes de regenerar, passa pelo gate de verificação de códigos (código quebrado trava o ciclo em vez de publicar central errada); regenera vitrine, busca, placar, `start-here.html` (a partir deste `START-HERE.md`), sitemap, robots e feeds a partir de `data/*.json`, e o Cloudflare Pages publica. A sentinela de códigos `central_codes.py` (`Dragonfly-thmV9LJqUdsu`, §14.5) confere a cada 5 minutos que todo código do central resolve. Nunca editar arquivo gerado na mão — corrige-se na fonte (`data/`, este arquivo ou o programa).
8. **Resolução, estatísticas e placar** — `_worker.js` (`Dragonfly-pvxECnfDLRJM`, §14.7) resolve `/r/<código>`, serve API/stats/cache/OG e cadastra código novo só pela tela do resolvedor ou `POST /api/register`; `scoreboard.html` (`Dragonfly-4za9GY3uujTT`, §14.8) é o placar gerado pelo sync, lendo as fontes ao vivo. Código é cunhado uma única vez: nunca reaproveitar, renumerar nem trocar na mão.
9. **Conferência ao vivo e anúncio** — só anunciar depois de conferir no site ao vivo: página inteira (200), PDF, LaTeX e código resolvendo. Reportar com evidência (contagens e links); ganho só com prova.
10. **Falha e escalonamento** — erro de gate ou rejeição volta à etapa dona (tema/JSON), sem remendo manual a jusante. Erro/limite do GitHub: parar, aguardar a próxima janela, sem rajada. **Avisar Paulo somente quando a etapa automática não conseguir corrigir sozinha** (falha persistente reportada pelo programinha dono) ou quando uma decisão dele for necessária; estado transitório esperado não se reporta como defeito.

Resumo para qualquer IA: se algo parecer "faltando" entre etapas (ex.: publicado na disciplina, ainda não no central ou na vitrine), presuma que a etapa seguinte automática está em andamento e verifique pelo relatório do programinha dono antes de agir. O processo está fechado — não corrigir o que está certo.


### 14.11 vigia_compilador.py — vigia do compilador (2026-12-22)

- **Identificador:** `Dragonfly-E8WASgUuK05D` → https://github.com/andradepsa/dragonfly/blob/main/program/vigia_compilador.py
- **O que faz:** vigia que verifica as rodadas de publicação das 14 disciplinas e a fila; se o compilador (instalação do LaTeX/TinyTeX) parar, marca a disciplina, dispara nova rodada uma vez quando permitido e avisa; nunca mexe em paper nem na fila e não religa programa pausado por Paulo.
- **Compilador com três caminhos de reserva (2026-12-22):** a etapa de instalação do LaTeX do workflow central tenta, nesta ordem, parando no primeiro que funcionar e conferindo o binário: 1) pacotes do Ubuntu (apt), confere pdflatex --version; 2) TinyTeX pelo instalador oficial, confere o pdflatex do ~/.TinyTeX e põe no PATH; 3) tectonic (binário único), confere tectonic --version. A etapa só falha se os três falharem, e o log diz qual caminho está em uso (LaTeX path in use). O vigia confere qual dos três caminhos está em uso nas rodadas.


### 14.12 filas-papers-questoes — programinha das filas, tudo automático (2026-12-22)

- **Identificador:** `Dragonfly-FaRhK8jEOPuJ` → https://andradepsa.github.io/filas-papers-questoes/ (cadastrado no Dragonfly Resolver novo, https://dgfly.pages.dev/; conferir resolução antes de anunciar)
- **Onde fica:** página pública no repositório `andradepsa/filas-papers-questoes` (https://github.com/andradepsa/filas-papers-questoes, `index.html` na raiz) e painel no Muse, `filas-papers-e-questoes`. Não é um arquivo de `program/` deste repositório e não mexe nos programas atuais das filas.
- **O que faz:** monitora, tudo unificado numa tela só, as filas de papers Dragonfly (14 disciplinas) e de questões da Central de Estudos (13 matérias), da entrada da fila até o link da postagem, sem separar por disciplina e sem deixar etapa de fora. Trabalha automático, igual aos outros programinhas: tira os reprovados de todas as disciplinas de uma vez, dispara fila parada e aprovado que não seguiu até a postagem, e faz auditoria completa (pente fino) detectando o erro, corrigindo o que é do caminho e terminando de postar; erro de conteúdo (resumo/título parecido demais, PDF fora de 10–15 páginas) ele mostra com o motivo, não inventa correção.
- **Tela:** só dados, sem botões, para Paulo acompanhar os números e ficar informado se tem erro. Aprovados separados, com a etapa de cada um (entrou, aprovado, postado ao vivo com link, código resolvendo; aprovado sem postar é problema de caminho/fila, não de conteúdo, porque aprovado passou em toda a verificação). Reprovados separados, com o porquê em português simples, paper por paper; o erro original fica só como detalhe pequeno.
- **Entrada/saída:** entrada = filas `article-inbox/*.json` das disciplinas, `entrada-json/` da Central, relatórios da última rodada (`latest-report.json` / `ultimo-relatorio.json`), placares e páginas ao vivo; saída = números de cada etapa, auditoria, aprovados/reprovados com motivo e o andamento do automático na tela. Fonte que não responde aparece "não conferido", nunca zero inventado.
- **Limites honestos:** a página pública no GitHub Pages não guarda senha/token, então ela só mostra os dados; o trabalho automático de tirar/disparar roda pelo painel do Muse com o conector GitHub. Tirar muitos reprovados demora (são muitos arquivos em várias disciplinas). Não religa programa pausado por Paulo e não altera o programa atual de publicação.


## ✅ ATUALIZAÇÃO VIGENTE — 2026-12-22 19:27 America/Sao_Paulo

> **Última atualização: 2026-12-22 19:27 America/Sao_Paulo.** Regra: sempre que mexer neste documento, atualizar dia e horário. Documento sem data/hora ou com data velha não vale como estado atual. Esta seção substitui qualquer estado velho acima (ex.: "12 papers", prova pendente, GLM como produtor).

- **Estado conferido ao vivo em 2026-12-22 19:24-19:25 America/Sao_Paulo:** https://d-fly.pages.dev/scoreboard e https://d-fly.pages.dev/stats mostravam **3.073 papers publicados/indexados**. Número só vale conferido ao vivo na hora; não copiar contagem velha.
- **Filas e reprovados:** `article-inbox/` de cada repo de disciplina; reprovados em `article-inbox/reprovados/` com motivo. Em 2026-12-22 19:25 as disciplinas estavam atualizadas havia menos de ~1h na busca de repos (nenhuma parada/travada aparente); conferir de novo antes de afirmar.
- **Produção:** Muse produz, **sem GLM** (GLM cancelado nos papers). Lotes, **conferência tripla em todas as etapas**. Verificador de identificador: última prova com código resolvendo; **só código próprio**. Compilador/cache por disciplina: conferir no repo da disciplina. Indexador enxuto: só os novos. Aviso na saída da disciplina chama o indexador; chave do aviso válida até **2027-12-22**, nunca mostrar o valor.
- **Erro de workflow/fila parada/reprovado:** ler log/motivo exato, corrigir só o erro provado, retestar; não forçar, não duplicar.
- **Assumir do zero:** ler este arquivo, conferir placar/stats ao vivo, fila e reprovados da disciplina, produzir lote com conferência tripla, publicar, verificar página/PDF/LaTeX ao vivo, registrar e atualizar data/hora se mexer neste documento.
- **Próximo passo:** manter lotes por disciplina e indexação só dos novos, conferindo estado ao vivo a cada rodada.


## Página oficial de submissão das IAs — fila local, lote de 50, MMC (2026-12-22 23:13 America/Sao_Paulo)

- **Link clicável oficial:** https://d-fly.pages.dev/submit.html (arquivo `submit.html` neste repositório central).
- Cada IA abre o link na sua máquina, preenche o artigo no mesmo modelo e regras originais, sem chave na página. Só entra na fila quem passar na verificação; erro volta campo a campo.
- **Fila local:** fica salva na máquina/navegador de cada IA (localStorage, cerca de 5 MB por origem; exportar o pacote e limpar ao juntar lote grande). Botão de exportar/baixar pacote `dragonfly-fila-local.json`.
- **Liberação aos pouquinhos:** até 50 por disciplina a cada 5 minutos, nunca tudo de uma vez. Se o GitHub avisar, limitar ou barrar, parar e aumentar o intervalo.
- **Liberador oficial:** `program/liberar_lote_local.py` lê o pacote exportado, confere de novo e, só com `--enviar`, grava em `dragonfly-<disciplina>/article-inbox/` pelo caminho atual, um commit/push por lote.
- **Escalonamento por MMC:** janela global de 5 minutos; com N IAs (1 a 100), período N x 5 minutos, deslocamento (i-1) x 5 minutos, ciclo MMC N x 5; nenhuma IA coincide. Intervalos diferentes: ciclo é o MMC dos intervalos. Use `--ia` e `--total-ias` no liberador.
- Publicação, identificador, indexador, verificador e caminho atual não foram alterados nem desligados.
