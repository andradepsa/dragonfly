# Dragonfly 🪰
Scientific publishing by **Paulo Sérgio de Andrade** (ORCID [0009-0007-6299-2008](https://orcid.org/0009-0007-6299-2008)): articles of up to **10 pages** across **14 disciplines**, showcase page + LaTeX + PDF on GitHub, every article with **ARK + Handle + URN**. **Everything in English — articles, names, showcase and manual. No Portuguese in the articles.**

It reuses the structure we already have (the inbox pattern of the question pages): reserve → JSON → pre-test → automatic publishing → check the whole page.

## Single central folder — edit only here
**One folder holds the complete project: this central `dragonfly` folder/repository.** Make every shared change (standard, sources, program, showcase, policies, config) ONLY here, then run `python3 program/generate_projects.py` to sync all 14 discipline projects at once — no editing discipline by discipline. Each discipline still publishes its own articles in its own project/repository (about 1 GB each, expandable with more projects per discipline) and has access to this complete central folder (manual, article standard, theoretical base sources, policies, all disciplines). Shared files inside a discipline project are generated copies, overwritten on every sync; only that discipline's articles, inbox, reservations and identifier registry belong there. Each discipline project carries `CENTRAL-SOURCE.md` pointing back here.

## One project per discipline (expandable)
The central `dragonfly` site calls all 14 projects (`projects.json`), one repository per discipline (about 1 GB each), each autonomous under `projects/<repository>/`, ready to upload:

- Dragonfly Mathematics — `dragonfly-mathematics`
- Dragonfly Portuguese — `dragonfly-portuguese`
- Dragonfly English — `dragonfly-english`
- Dragonfly Chemistry — `dragonfly-chemistry`
- Dragonfly Physics — `dragonfly-physics`
- Dragonfly History — `dragonfly-history`
- Dragonfly Geography — `dragonfly-geography`
- Dragonfly Biology — `dragonfly-biology`
- Dragonfly Philosophy — `dragonfly-philosophy`
- Dragonfly Sociology — `dragonfly-sociology`
- Dragonfly Literature — `dragonfly-literature`
- Dragonfly General Knowledge — `dragonfly-general-knowledge`
- Dragonfly Computer Science — `dragonfly-computer-science`
- Dragonfly Game — `dragonfly-game`

Grow whenever needed: in `config.json`, set `"projects_per_discipline": 2` (all disciplines) or `{"Mathematics": 3}` (one discipline) and run `python3 program/generate_projects.py` — `dragonfly-mathematics-2`, `-3`... are created (1 new GB each, own identifier code such as `mat2`, no collisions) and the central site calls them all with no code change.

## Article standard (planning first)
One universal pattern for every article type — research, review, theoretical, case-study, educational, science-communication, game-design — in international paper format: [article-standard.md](article-standard.md) + [article-schema.json](article-schema.json). The pre-test enforces structure, abstract, citations, declarations, references, readability and internal repetition; publishing re-tests the whole page + LaTeX + PDF end to end and rejects repeated titles/abstracts, exactly like the question pages.

## Theoretical base sources (for authors and AIs entering this project)
**Read this first if you are an AI joining the team:** these recognized scientific sources are available as the theoretical base of every article, beyond BNCC (BNCC is curricular alignment only and never counts as theoretical base). Every article needs at least 3 references from these sources, at least 2 distinct ones, at least 2 from journal/publisher/index/database/preprint categories, with the Theoretical Background citing at least 2 distinct ones — the pre-test enforces it and rejects a BNCC-only base. Full registry: [theoretical-base-sources.json](theoretical-base-sources.json) (85 sources). The same list is on its own subpage of the site (`sources.html`, linked as "Sources" from the home page — the home page itself does not carry it) and in every discipline project's README and `sources.html` subpage.

**General sources (all disciplines):** Nature Portfolio, Science (AAAS), PNAS, PLOS, The Lancet, New England Journal of Medicine, Cell Press, JAMA Network, BMJ, Springer Nature, Elsevier / ScienceDirect, Wiley Online Library, Taylor & Francis Online, SAGE Journals, Frontiers, PubMed Central, medRxiv, Semantic Scholar, World Health Organization, COPE, ORCID, Scopus, Web of Science.

**Sources by discipline (all 14):**
- **Mathematics:** zbMATH Open, MathSciNet, American Mathematical Society, SIAM, Project Euclid, arXiv
- **Portuguese:** MLA International Bibliography, Linguistics and Language Behavior Abstracts, SciELO, Dialnet, Persée, CAIRN
- **English:** MLA International Bibliography, Linguistics and Language Behavior Abstracts, ERIC, Cambridge University Press, Oxford Academic
- **Chemistry:** ACS Publications, Royal Society of Chemistry, ChemRxiv, PubChem, CAS SciFinder, Reaxys
- **Physics:** APS Physical Review, IOP Publishing, INSPIRE-HEP, NASA ADS, AIP Publishing, arXiv
- **History:** Historical Abstracts, America: History and Life, JSTOR, Project MUSE, Persée
- **Geography:** GEOBASE, GeoRef, AGU Publications, Copernicus Publications, EarthArXiv
- **Biology:** PubMed, Europe PMC, GBIF, NCBI, bioRxiv, eLife, BioMed Central
- **Philosophy:** PhilPapers, Philosopher's Index, Stanford Encyclopedia of Philosophy, Internet Encyclopedia of Philosophy
- **Sociology:** Sociological Abstracts, SocINDEX, International Bibliography of the Social Sciences, Annual Reviews
- **Literature:** MLA International Bibliography, Project MUSE, JSTOR, Persée, Dialnet
- **General Knowledge:** UNESCO, OECD, World Bank, DOAJ, Crossref, OpenAlex
- **Computer Science:** ACM Digital Library, IEEE Xplore, dblp, USENIX, arXiv
- **Game:** DiGRA Digital Library, ACM Digital Library, IEEE Xplore, Games and Culture

## How to publish (team)
1. Topic only from the catalog (`catalogo-internacional-13-disciplinas.json`, MATEMATICO10 repository), never repeated — check `identifier-registry.json` and `article-inbox/reservations.md`.
2. Reserve the topic in `article-inbox/reservations.md` before writing.
3. Write only the JSON (model: `examples/example-article.json`): slug, title, `"language": "en"`, discipline (one of the 14, in English), author Paulo Sérgio de Andrade, `"orcid": "0009-0007-6299-2008"`, BNCC code, abstract, keywords, the 5 standard sections for its article_type, declarations, at least 5 structured cited references with a theoretical base beyond BNCC (at least 3 from recognized scientific sources in `theoretical-base-sources.json` — Nature, Science, PNAS, PLOS, SciELO, PubMed, Crossref, DOAJ, UNESCO, OECD and peers — Theoretical Background citing at least 2 distinct ones; BNCC alone never counts), at most 10 pages (about 4,500 words). **Article text in English only.**
4. Mandatory pre-test: `python3 program/pre_test_article.py article.json` — only approved articles are posted. The pre-test rejects Portuguese text and non-English discipline names.
5. Post in your time window (see `article-inbox/schedule.md`) into `article-inbox/`. GitHub Actions validates, mints the 3 identifiers, generates the showcase page, creates the paper in professional LaTeX (`article.tex`, named **Dragonfly Journal of <Discipline>** in English, no author name in the paper, ORCID only) and compiles the PDF from it, then index and sitemap. Locally you need a LaTeX compiler (XeLaTeX/TinyTeX/TeX Live or Tectonic; or set `DRAGONFLY_LATEX`) — without one, generation fails instead of shipping an unformatted PDF.
6. Check `latest-report.json` and the whole live page; the reservation becomes PUBLISHED with the URL.

## Identifiers — honest status
- **URN** `urn:m10:article:mat000001`: ours, resolves on the showcase page. Ready.
- **ARK** `ark:/<NAAN>/m10mat000001`: the free NAAN still has to be registered with the ARK Alliance (arks.org) — then fill in `config.json`. Without a real NAAN, the ARK does not resolve on n2t.net.
- **Handle** `<prefix>/m10mat000001`: the prefix still has to be registered with the Handle System — then fill in `config.json`. Without a real prefix, it does not resolve on hdl.handle.net.
- Append-only registry: a minted number is never reused, even if the article is removed.
- **ORCID** of the author: [0009-0007-6299-2008](https://orcid.org/0009-0007-6299-2008) — in `config.json`, required by the pre-test in every article JSON, printed on the showcase, the article page, the LaTeX and the PDF.

## Game
Same structure as the question pages, with articles instead of questions: every article is a mission, finishing the reading earns **+100 points**, levels at 0/300/700/1500/3000/6000 points, badges (first article, 10 articles, 14 disciplines). Progress is saved on the device (`game.js`, single source; score shown on the showcase page and on every article).

## Structure
`index.html` showcase · `articles/<slug>/` page + PDF + LaTeX · `article-inbox/` queue + reservations + schedule · `program/` pre-test, generator, publisher, showcase, projects, tests · `identifier-registry.json` single source of the numbers · `projects/` the 14 discipline projects · `.github/workflows/` automatic publishing.

Tests: `python3 program/tests.py` (43 checks, mints nothing real) · Complete audit: `python3 program/audit.py` (55 checks: central + 14 projects in sync, registry/archive consistency, statistics wiring, expansion readiness).

## Paper statistics — automatic, direct on the site
Every paper counts **everything measurable, automatically, with nothing to configure per paper**: views, unique readers, PDF downloads, LaTeX downloads, citation copies, shares, reading completions, average reading time, average scroll depth, referrers, countries/regions/cities, devices, browsers, operating systems, languages, campaign (UTM) sources and daily history, with bot events separated. Numbers show **on the paper page itself** and on the dashboard subpage `stats.html` (linked as "Statistics" from the home page; period filter, paper search, sortable table, daily chart, auto-refresh).

How it works (free plan, no cookies): `stats.js` on every paper posts events to the central endpoint `https://d-fly.pages.dev/api/stats`; PDF/LaTeX buttons go through the counted `https://d-fly.pages.dev/download` endpoint, which records the download and redirects to the file. `_worker.js` + `_routes.json` run only for `/api/*` and `/download` (static pages stay free/unlimited) and store events in a Cloudflare D1 database bound as **`DB`**; tables are created automatically. Unique readers use a daily-rotating hash of IP + user agent — no raw IP is stored, nobody is tracked across days. All 14 discipline projects post to the same central endpoint, so every paper is counted in one place. Direct file URLs typed by hand bypass the counted download link.

**One-time setup (Cloudflare dashboard, free):** create a D1 database (e.g. `dragonfly-stats`), open the Pages project `d-fly` → Settings → Functions → D1 database bindings, add binding name `DB` → that database (Production), then redeploy the site zip. Until bound, the site works normally and the dashboard says statistics are not counting yet; downloads are never blocked.

## Total automation
One approved article JSON in `article-inbox/` is the only human/AI step: pre-test → anti-repetition (duplicate slug, similar title and similar abstract are rejected against the registry AND against the same batch — the same paper with a different name does not pass; a rejected paper leaves nothing published; maximum 5 per batch, extras deferred to the next window) → ARK/Handle/URN → professional LaTeX → PDF compiled from it → publishing test (page + LaTeX + PDF + statistics wiring) → home, articles list, sitemap, feed, OAI and statistics page regenerated automatically. No manual site update, ever.
