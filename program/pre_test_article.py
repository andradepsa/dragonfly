#!/usr/bin/env python3
"""Dragonfly pre-test: universal article standard (article-standard.md).
Any article type, international paper format, English only, 10-15 pages.
Many tests at once: structure, size, citations, declarations, references,
readability, internal repetition and language. All must pass.
Usage: python3 program/pre_test_article.py article.json"""
import json,sys,re,hashlib,datetime,unicodedata
from common import (CFG,word_count,norm,parse_published_at,sentences,
                    shingles,sim,cited_numbers,expected_sections,
                    recognized_source)
from quality_check import quality_report,MIN_SCORE as QUALITY_MIN
PT_MARKERS={"artigo","cientifico","cientifica","resumo","introducao","conclusao","disciplina","palavras-chave","referencias","matematica","portugues","geografia","biologia","quimica","fisica","historia","filosofia","sociologia","literatura","informatica","ingles"}
TYPES={"research","review","theoretical","case-study","educational","science-communication","game-design"}
def _fp_hash(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()[:8]
def fingerprint(a):
    # Slim registry (Paulo: maximum slim): short hashes of the abstract
    # shingles, packed as ONE string of 8-char hashes (no JSON list
    # quotes/commas: ~2.5 KB -> ~1.2 KB per paper, same similarity maths:
    # hash equality == shingle equality).
    return "".join(sorted(_fp_hash(s) for s in shingles(norm(a.get("abstract","")))))
def normalize_fingerprint(values):
    # Backward compatible: packed string (current), hashed list, and
    # pre-hash shingle text (contains spaces, hashed on load) all read the
    # same, so anti-repetition never has a blind window during uploads.
    if isinstance(values,str):
        return {values[i:i+8] for i in range(0,len(values)-7,8)}
    return {_fp_hash(v) if " " in str(v) else str(v) for v in (values or [])}
def validate(a):
    e=[]
    if not isinstance(a,dict): return ["article must be a JSON object"]
    for k in ("slug","title","abstract","discipline","author","orcid","language","article_type"):
        if not isinstance(a.get(k,""),str): e.append(f"{k} must be text"); a=dict(a); a[k]=""
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",a.get("slug","")) or not (8<=len(a.get("slug",""))<=100): e.append(f"invalid slug {a.get('slug')!r} ({len(a.get('slug',''))} chars): use 8-100 chars, lowercase letters/digits joined by single hyphens, no spaces/accents/uppercase")
    if not (30<=len(a.get("title",""))<=160): e.append(f"title must be 30-160 characters (has {len(a.get('title',''))}: {a.get('title')!r})")
    if a.get("language")!="en": e.append(f'language must be "en" (English only), got {a.get("language")!r}')
    if a.get("article_type") not in TYPES: e.append(f"article_type must be one of: {', '.join(sorted(TYPES))} (got {a.get('article_type')!r})")
    if a.get("discipline") not in CFG["disciplines"]: e.append(f"discipline must be exactly one of the 14 Dragonfly disciplines {sorted(CFG['disciplines'])} (got {a.get('discipline')!r})")
    if a.get("author")!="Paulo Sérgio de Andrade": e.append(f"author must be exactly 'Paulo Sérgio de Andrade' (got {a.get('author')!r})")
    if a.get("orcid")!=CFG.get("author_orcid"): e.append(f"orcid must be {CFG.get('author_orcid')}")
    if a.get("bncc") and not re.fullmatch(r"EM13[A-Z]{2,3}\d{3}",a["bncc"]): e.append(f"invalid BNCC code {a['bncc']!r}: format EM13 + 2-3 uppercase letters + 3 digits (e.g. EM13MAT507), or omit bncc")
    _pub=parse_published_at(a)
    if _pub is None: e.append(f'published_at required as valid day/month/year + Greenwich time in UTC, e.g. "2026-12-20T22:05:00Z" (got {a.get("published_at")!r}; local offsets like -03:00 are rejected)')
    elif _pub>datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(minutes=5): e.append(f"published_at {a.get('published_at')!r} is in the future (now {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%dT%H:%M:%SZ} UTC): set it to a past UTC time")
    ab=a.get("abstract",""); abw=len(ab.split())
    if not (150<=abw<=250): e.append(f"abstract must be 150-250 words (has {abw}: {'add at least '+str(150-abw) if abw<150 else 'cut at least '+str(abw-250)} words)")
    low=ab.lower()
    for label,words in [("objective",["objective","aim","purpose","goal"]),("method/approach",["method","approach","review","analysis","study","design"]),("result/finding",["result","finding","show","found","evidence"]),("conclusion",["conclusion","conclude","therefore","contribute"])]:
        if not any(w in low for w in words): e.append(f"abstract must state its {label}: none of the words {words} appears in the abstract; add a sentence using one of them")
    kw=a.get("keywords",[])
    if not isinstance(kw,list) or not all(isinstance(k,str) and k.strip() for k in kw):
        e.append(f"keywords must be a list of 3-6 non-empty text items (got {kw!r})"); kw=[k for k in kw if isinstance(k,str)] if isinstance(kw,list) else []
    if not (3<=len(kw)<=6): e.append(f"keywords must be 3-6 (has {len(kw)}: {kw})")
    _dupkw=sorted({k.lower() for k in kw if [x.lower() for x in kw].count(k.lower())>1})
    if _dupkw: e.append(f"duplicate keyword(s): {', '.join(_dupkw)} (each keyword only once)")
    secs=a.get("sections",[])
    if not isinstance(secs,list) or not all(isinstance(x,dict) for x in secs):
        e.append(f"sections must be a list of 5 objects with title+text (got {type(secs).__name__})"); secs=[x for x in secs if isinstance(x,dict)] if isinstance(secs,list) else []
    for x in secs:
        if not isinstance(x.get("title",""),str): x["title"]=""
        if not isinstance(x.get("text",""),str): x["text"]=""
    titles=[s.get("title","") for s in secs]
    exp=expected_sections(a.get("article_type",""))
    if titles!=exp: e.append(f"sections must be exactly, in order: {' > '.join(exp)} (got: {' > '.join(titles) or 'none'})")
    for s in secs:
        _sw=len(s.get("text","").split())
        if _sw<120: e.append(f"section '{s.get('title')}' too short: {_sw} words (min 120, add at least {120-_sw} words)")
    refs=a.get("references",[])
    if not isinstance(refs,list): e.append(f"references must be a list (got {type(refs).__name__})"); refs=[]
    if len(refs)<5: e.append(f"at least 5 structured references required, 8+ for full quality points (has {len(refs)}, add at least {5-len(refs)})")
    for i,r in enumerate(refs,1):
        if not isinstance(r,dict) or not all(r.get(k) for k in ("authors","year","title","source")):
            _miss=[k for k in ("authors","year","title","source") if not isinstance(r,dict) or not r.get(k)]
            e.append(f"reference [{i}] missing/empty field(s): {', '.join(_miss)} (every reference needs authors, year, title, source)"); continue
        try: year=int(r["year"])
        except (TypeError,ValueError): year=0
        if not (1900<=year<=2100): e.append(f"reference [{i}] year {r.get('year')!r} out of range: use a 4-digit year 1900-2100 as a number")
        if r.get("doi") and not re.fullmatch(r"10\.\d{4,9}/[A-Za-z0-9._;()/:+-]+",str(r["doi"])): e.append(f"reference [{i}] invalid DOI {r['doi']!r}: bare DOI only, format 10.NNNN/suffix, no https://doi.org/ prefix, no spaces")
        if not r.get("doi") and not re.fullmatch(r"https?://[^\s{}<>\\]+",str(r.get("url",""))): e.append(f"reference [{i}] needs a valid doi or a clean http(s) url (doi={r.get('doi')!r}, url={r.get('url')!r}; no spaces, braces or backslashes)")
    body=" ".join(s.get("text","") for s in secs)
    cited=cited_numbers(body)
    _oor=sorted({n for n in cited if not 1<=n<=len(refs)})
    if _oor: e.append(f"citation(s) {['['+str(n)+']' for n in _oor]} point to no reference: only {len(refs)} references exist ([1]-[{len(refs)}]); fix the number or add the reference")
    uncited=[i for i in range(1,len(refs)+1) if i not in cited]
    if uncited: e.append("reference(s) never cited in the text: "+", ".join(f"[{i}]" for i in uncited)+" — cite each at least once in a section or remove it and renumber")
    _order=list(dict.fromkeys(cited))
    if _order!=sorted(set(cited)): e.append(f"references must be numbered in first-citation order: first citations appear as {_order}, expected {sorted(set(cited))}; renumber the reference list to match first appearance")
    for s in secs:
        if s.get("title")!="Conclusion" and not cited_numbers(s.get("text","")):
            e.append(f"section without any citation: {s.get('title')}")
    # Theoretical base beyond BNCC: strong, recognized scientific sources.
    rec=[recognized_source(r) if isinstance(r,dict) else None for r in refs]
    rec_idx=[i for i,s in enumerate(rec,1) if s]
    _unrec=[i for i in range(1,len(refs)+1) if i not in rec_idx]
    _alias_hint=("recognition is exact-text: put an exact alias from theoretical-base-sources.json in the reference 'database' field "
                 "(examples: 'scielo', 'oxford academic', 'cambridge university press', 'springer', 'elsevier', 'wiley', 'taylor francis', 'sage journals', 'nature', 'science', 'plos one', 'pubmed') "
                 "or a recognized domain in 'url'/'source_site' (examples: scielo.br, academic.oup.com, link.springer.com, tandfonline.com); BNCC/MEC never counts")
    _rec_desc=", ".join(f"[{i}]={rec[i-1]['name']}" for i in rec_idx) or "none"
    _unrec_desc=", ".join(f"[{i}] source={refs[i-1].get('source')!r} database={refs[i-1].get('database')!r}" for i in _unrec if isinstance(refs[i-1],dict)) or "none"
    if len(rec_idx)<3: e.append(f"theoretical base too weak: {len(rec_idx)}/3 references from recognized scientific sources (recognized: {_rec_desc}; NOT recognized: {_unrec_desc}); add/recognize at least {3-len(rec_idx)} more — {_alias_hint}")
    _distinct={rec[i-1]["name"] for i in rec_idx}
    if len(_distinct)<2: e.append(f"theoretical base needs at least 2 distinct recognized scientific sources (has {len(_distinct)}: {sorted(_distinct) or 'none'}; recognized refs: {_rec_desc}); add a reference from a different recognized source — {_alias_hint}")
    _strong=[i for i in rec_idx if rec[i-1]["category"] in {"journal","publisher","index","database","preprint"}]
    if len(_strong)<2: e.append(f"theoretical base needs at least 2 references from recognized journals/publishers/indexes/databases/preprints, not only institutions/BNCC (has {len(_strong)}: {[f'[{i}]='+rec[i-1]['name']+' ('+rec[i-1]['category']+')' for i in _strong]}); add at least {2-len(_strong)} journal/publisher/index/database reference(s) — {_alias_hint}")
    tb=next((s.get("text","") for s in secs if s.get("title")=="Theoretical Background"),"")
    _tb_cited=cited_numbers(tb)
    tb_rec={rec[n-1]["name"] for n in _tb_cited if 1<=n<=len(rec) and rec[n-1]}
    if len(tb_rec)<2: e.append(f"Theoretical Background must cite at least 2 distinct recognized scientific sources beyond BNCC (it cites {_tb_cited or 'nothing'}; recognized among them: {sorted(tb_rec) or 'none'}); cite recognized reference(s) {_rec_desc} inside Theoretical Background itself, from at least 2 different sources")
    decl=a.get("declarations",{})
    if not isinstance(decl,dict): e.append("declarations must be an object"); decl={}
    for k in ("ethics","funding","conflict_of_interest","data_availability","author_contributions","license"):
        if not str(decl.get(k,"")).strip(): e.append(f"declaration missing: {k}")
    if decl.get("license") and "CC BY 4.0" not in decl["license"]: e.append(f"declaration license must contain 'CC BY 4.0' (got {decl['license']!r})")
    for kind in ("figures","tables"):
        items=a.get(kind,[])
        if not isinstance(items,list): e.append(f"{kind} must be a list"); continue
        for i,f in enumerate(items,1):
            if not isinstance(f,dict) or not f.get("caption") or not f.get("source"):
                _miss=[k for k in ("caption","source") if not isinstance(f,dict) or not f.get(k)]
                e.append(f"{kind[:-1]} {i} missing/empty: {', '.join(_miss)} (every {kind[:-1]} needs caption and source)"); continue
            if kind=="figures" and f.get("file") and not re.fullmatch(r"[A-Za-z0-9._-]+\.(png|jpg|jpeg|pdf)",str(f["file"])):
                e.append(f"figure {i} file {f['file']!r} must be a plain png/jpg/jpeg/pdf filename with no path, spaces or folders")
            if kind=="tables" and f.get("rows"):
                rows=f["rows"]
                if not isinstance(rows,list) or not all(isinstance(r,list) and r for r in rows) or len({len(r) for r in rows})!=1:
                    e.append(f"table {i} rows must all have the same number of cells (cells per row: {[len(r) if isinstance(r,list) else 'not-a-list' for r in rows]})")
    if "classification" in a and (not isinstance(a["classification"],list) or not all(isinstance(x,str) and x.strip() for x in a["classification"])):
        e.append("classification must be a list of text labels")
    eqs=a.get("equations",[])
    if not isinstance(eqs,list) or not all(isinstance(x,str) and x.strip() for x in eqs):
        e.append("equations must be a list of LaTeX strings")
    else:
        for i,x in enumerate(eqs,1):
            if any(t in x for t in (r"\input",r"\include",r"\write",r"\openout",r"\immediate")):
                e.append(f"equation {i} contains forbidden LaTeX command {[t for t in (chr(92)+'input',chr(92)+'include',chr(92)+'write',chr(92)+'openout',chr(92)+'immediate') if t in x]}: remove it, equations are math only")
    # The paper carries the journal name + ORCID only: the author name must
    # not appear in title/abstract/keywords/sections (declarations are
    # rewritten to "The author" by the generator).
    _where=[n for n,t in [("title",a.get("title","")),("abstract",ab),("keywords"," ".join(kw))]+[(f"section '{s.get('title')}'",s.get("text","")) for s in secs] if "Paulo" in t or "Andrade" in t]
    if _where:
        e.append(f"author name must not appear in the paper text (journal name + ORCID only); found in: {', '.join(_where)}")
    words=word_count(a)
    if words<CFG.get("min_words",4900): e.append(f"article too short for 10 pages: {words} words (min {CFG.get('min_words',4900)}, add at least {CFG.get('min_words',4900)-words} words; aim 5500-6200 total, PDF must be 10-15 pages)")
    if words>CFG.get("max_words",8600): e.append(f"article too long for 15 pages: {words} words (max {CFG.get('max_words',8600)}, cut at least {words-CFG.get('max_words',8600)} words; aim 5500-6200 total, PDF must be 10-15 pages)")
    sents=[" ".join(norm(s)) for s in sentences(ab+" "+body)]
    dup=[s for s in set(sents) if sents.count(s)>1 and len(s.split())>=8]
    if dup: e.append(f"repeated sentence(s) inside the article ({len(dup)} distinct, each must appear once; rewrite/remove the repeats): "+"; ".join(f"'{d[:90]}...' x{sents.count(d)}" for d in sorted(dup)[:3]))
    paras=[" ".join(norm(p)) for p in re.split(r"\n\s*\n",body) if len(p.split())>=20]
    _duppara=[p for p in set(paras) if paras.count(p)>1]
    if _duppara: e.append("duplicate paragraph(s) inside the article (keep one copy, rewrite/remove the rest): "+"; ".join(f"'{p[:90]}...' x{paras.count(p)}" for p in sorted(_duppara)[:2]))
    sh=[shingles(norm(s.get("text",""))) for s in secs]
    for i in range(len(sh)):
        for j in range(i+1,len(sh)):
            _simv=sim(sh[i],sh[j])
            if _simv>=0.35: e.append(f"sections too similar (repetition): '{titles[i]}' x '{titles[j]}' similarity {_simv:.2f} (must be under 0.35; rewrite shared passages)")
    _absim=sim(shingles(norm(ab)),shingles(norm(body)))
    if _absim>=0.35: e.append(f"abstract copied from the body (repetition): similarity {_absim:.2f} (must be under 0.35; rewrite the abstract in its own words)")
    sl=[len(s.split()) for s in sentences(body)]
    if sl and sum(sl)/len(sl)>35: e.append(f"sentences too long on average: {sum(sl)/len(sl):.1f} words/sentence over {len(sl)} sentences (must be <=35 here and <=25 for full readability points; split long sentences)")
    _longs=[(len(s.split()),s) for s in sentences(body) if len(s.split())>60]
    if _longs: e.append(f"{len(_longs)} sentence(s) over 60 words (longest {max(n for n,_ in _longs)} words: '{max(_longs)[1][:90]}...'; split every sentence over 60 words)")
    full=(a.get("title","")+" "+ab+" "+" ".join(titles)+" "+body).lower()
    plain="".join(c for c in unicodedata.normalize("NFKD",full) if not unicodedata.combining(c))
    found=sorted(PT_MARKERS & set(re.findall(r"[a-z-]+",plain)))
    if found: e.append("Portuguese text found, articles are English only: "+", ".join(found))
    _q=quality_report(a)
    if not _q["approved"]:
        _weak=", ".join(f"{k} {_q['criteria'][k]['score']}/{_q['criteria'][k]['max']}" for k in _q.get("weak_criteria",[]))
        _hard="; ".join(_q.get("hard_failures",[]))
        _notes="; ".join(f"{k}: {'; '.join(_q['criteria'][k]['notes'])}" for k in _q.get("weak_criteria",[]) if _q['criteria'][k]['notes'])
        e.append(f"content quality {_q['score']}/100 barred (minimum {QUALITY_MIN} and every criterion >=80% of its max; weak: {_weak or 'none'}{'; hard: '+_hard if _hard else ''}{'; fix exactly: '+_notes if _notes else ''})")
    txt=json.dumps(a,ensure_ascii=False).lower()
    for x in ["lorem","placeholder","todo","xxx","example text"]:
        if re.search(r"\b"+re.escape(x)+r"\b",txt): e.append(f"placeholder not allowed: {x}")
    return e
def correction_report(a,errors=None):
    """Self-sufficient block for the Muse that wrote the paper (Paulo 2026-12-21): every
    error already states where (field/section/reference number), current
    value, required value and exact action, so the writing Muse corrects without
    interpreting and nobody has to indicate the correction by hand."""
    if errors is None: errors=validate(a)
    slug=a.get("slug","(missing slug)") if isinstance(a,dict) else "(not a JSON object)"
    lines=["=== DRAGONFLY CORRECTION REPORT - for the Muse that wrote the paper ===",
     f"Article slug: {slug} | discipline: {a.get('discipline') if isinstance(a,dict) else '?'} | article_type: {a.get('article_type') if isinstance(a,dict) else '?'}",
     "Fix ONLY the numbered items below. Do not change the slug, discipline or article_type. Do not invent references or DOIs.",
     "Return the COMPLETE corrected JSON (not a diff, not an explanation, no markdown fences needed).",
     "Exact targets: total 5500-6200 words (hard range 4900-8600, PDF 10-15 pages); abstract 150-250 words with objective/method/result/conclusion sentences; "
     "keywords 3-6 distinct; 5 sections in the required order, each >=120 words, every section except Conclusion citing at least one [n]; "
     "references >=8 structured (authors/year/title/source + bare DOI 10.NNNN/suffix or clean https url), >=3 from recognized sources with exact alias in 'database' "
     "(examples: 'scielo', 'oxford academic', 'cambridge university press', 'springer', 'elsevier', 'wiley', 'taylor francis', 'sage journals', 'nature', 'science', 'plos one', 'pubmed'), "
     ">=2 distinct recognized sources, >=2 journal/publisher/index/database, Theoretical Background citing >=2 distinct recognized, >=2 references from the last 10 years, "
     "every reference cited at least once, numbering in first-citation order; sentences average <=25 words and none over 60; paragraphs <=350 words separated by blank lines; "
     "no repeated sentence or paragraph; author field exactly 'Paulo Sérgio de Andrade' but that name nowhere in title/abstract/keywords/sections; "
     "published_at a past UTC time like 2026-12-20T22:05:00Z; declarations ethics/funding/conflict_of_interest/data_availability/author_contributions/license all filled, license containing 'CC BY 4.0'."]
    if errors:
        for i,err in enumerate(errors,1): lines.append(f"{i}. {err}")
    else:
        lines.append("No corrections: pre-test approved.")
    lines.append("=== END OF CORRECTION REPORT ===")
    return "\n".join(lines)
if __name__=="__main__":
    a=json.load(open(sys.argv[1],encoding="utf-8")); e=validate(a)
    if e:
        print("REJECTED: "+"; ".join(e)); print(correction_report(a,e))
    else:
        print(f"APPROVED {a['slug']} [{a.get('article_type')}] ~{word_count(a)/CFG['words_per_page']:.1f} pages, {word_count(a)} words")
    sys.exit(1 if e else 0)
