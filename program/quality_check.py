#!/usr/bin/env python3
"""Dragonfly content-quality checker (separate program).

Objective score 0-100 with a per-criterion report. Fully local and
automatic: no API, no external service, no rate limit. Rigorous gate:
total >= MIN_SCORE (85) AND every criterion >= 80% of its maximum AND no
hard failure - any weak criterion bars the article, however high the
total. Enforced by the pre-test and again by the publishing test.

Criteria (100): structure 10, depth 15, references 20 (grounded, current,
precisely cited), coherence (title-abstract-conclusion) 15, peer_review 10
(the congress/journal board criteria: clear problem, stated contribution,
transparent replicable method, proven results, conclusion following the
results), repetition 10, readability 10, originality 10.
Honest limit: a program checks verifiable proxies (explicit problem and
contribution statements, method detail, cited/numeric evidence, vocabulary
overlap, reference currency/accuracy); it cannot judge true novelty or
scientific correctness like a human reviewer.

Usage: python3 program/quality_check.py article.json [--json]
Exit 0 = approved (>= MIN_SCORE), 1 = barred.
"""
import json, sys, re
from common import (CFG, word_count, norm, sentences as _sentences,
                    shingles as _shingles, sim as _sim,
                    cited_numbers as _cited, expected_sections as _expected,
                    recognized_source as _recognized)

MIN_SCORE = CFG.get("quality_min_score", 85)
CRITERION_MIN = CFG.get("quality_criterion_min_fraction", 0.8)
STOP = set("the a an and or of to in for on with as by is are be this that from it its at".split())

def quality_report(a):
    """Return {score, min_score, approved, criteria:{name:{score,max,notes}}}."""
    crit = {}
    def add(name, score, maximum, notes):
        crit[name] = {"score": round(max(0, min(maximum, score)), 1),
                      "max": maximum, "notes": notes}
    if not isinstance(a, dict):
        a = {}
    secs = [s for s in a.get("sections", []) if isinstance(s, dict)] \
        if isinstance(a.get("sections"), list) else []
    titles = [s.get("title", "") for s in secs]
    body = " ".join(s.get("text", "") for s in secs)
    abstract = a.get("abstract", "") if isinstance(a.get("abstract"), str) else ""
    words = word_count(a)
    refs = a.get("references", []) if isinstance(a.get("references"), list) else []
    cited = _cited(body)

    # --- structure (10)
    notes, sc = [], 0
    _exp = _expected(a.get("article_type", ""))
    if titles == _exp:
        sc += 4
    else:
        notes.append(f"field sections: titles are {titles}, required exactly in this order for article_type={a.get('article_type')!r}: {_exp}; rename/reorder to match, do not add or remove sections")
    lens = [len(s.get("text", "").split()) for s in secs]
    if lens and min(lens) >= 120:
        sc += 2
    else:
        _short = [f"'{t}' has {n} words (add at least {120-n})" for t, n in zip(titles, lens) if n < 120]
        notes.append("section(s) under 120 words: " + ("; ".join(_short) if _short else "no sections at all; add the 5 required sections"))
    if lens and max(lens) <= 3 * max(1, min(lens)):
        sc += 1
    else:
        notes.append(f"sections unbalanced: longest '{titles[lens.index(max(lens))]}' {max(lens)} words vs shortest '{titles[lens.index(min(lens))]}' {min(lens)} words (longest must be <= 3x shortest = {3*max(1,min(lens))}); expand the shortest or trim the longest" if lens else "no sections to balance")
    abw = len(abstract.split())
    if 150 <= abw <= 250:
        sc += 2
    else:
        notes.append(f"field abstract: {abw} words, required 150-250 ({'add at least '+str(150-abw) if abw<150 else 'cut at least '+str(abw-250)} words)")
    kw = a.get("keywords", [])
    if isinstance(kw, list) and 3 <= len(kw) <= 6:
        sc += 1
    else:
        notes.append(f"field keywords: has {len(kw) if isinstance(kw,list) else 'not-a-list'} {kw!r}, required a list of 3-6 distinct keywords")
    add("structure", sc, 10, notes)

    # --- depth (15): 10-15 pages of substance, citations, evidence objects
    notes, sc = [], 0
    lo, hi = CFG.get("min_words", 4900), CFG.get("max_words", 8600)
    if lo <= words <= hi:
        sc += 7
    elif words >= lo * 0.6:
        sc += 3.5; notes.append(f"{words} words, outside {lo}-{hi} for 10-15 pages")
    else:
        notes.append(f"only {words} words, far below {lo} for 10 pages")
    _avg_sec = sum(lens) / len(lens) if lens else 0
    if lens and _avg_sec >= 700:
        sc += 3
    elif lens and _avg_sec >= 400:
        sc += 1.5; notes.append(f"sections average {_avg_sec:.0f} words (per section: {dict(zip(titles,lens))}); full points need average >=700: add about {int(700*len(lens)-sum(lens))} words across sections, total article aim 5500-6200 words")
    else:
        notes.append(f"sections shallow: average {_avg_sec:.0f} words (per section: {dict(zip(titles,lens))}); required average >=700 for full points (at least >=400 for half): expand every short section, total aim 5500-6200 words")
    density = len(cited) / max(1, words / 1000)
    if density >= 3:
        sc += 2
    elif density >= 1.5:
        sc += 1; notes.append(f"citation density {density:.1f} citations/1000 words ({len(cited)} citations in {words} words); full points need >=3.0, i.e. at least {int(-(-3*words//1000))} citations total: add {max(0,int(-(-3*words//1000))-len(cited))} more in-text [n] citations")
    else:
        notes.append(f"citation density {density:.1f} citations/1000 words ({len(cited)} citations in {words} words); required >=3.0 for full points (>=1.5 for half), i.e. at least {int(-(-3*words//1000))} citations total: cite references throughout every section except Conclusion")
    extras = sum(len(a.get(k, [])) for k in ("figures", "tables", "equations")
                 if isinstance(a.get(k), list))
    sc += 3 if extras >= 2 else (1.5 if extras == 1 else 0)
    if extras < 2:
        notes.append(f"evidence objects: {extras} total (figures={len(a.get('figures',[])) if isinstance(a.get('figures'),list) else 0}, tables={len(a.get('tables',[])) if isinstance(a.get('tables'),list) else 0}, equations={len(a.get('equations',[])) if isinstance(a.get('equations'),list) else 0}); full points need >=2: add {2-extras} table(s)/equation(s)/figure(s), each table/figure with caption and source")
    add("depth", sc, 15, notes)

    # --- references (20): grounded, linked, cited, recognized, current, precise
    notes, sc = [], 0
    if len(refs) >= 8:
        sc += 3
    elif len(refs) >= 5:
        sc += 2; notes.append(f"field references: {len(refs)} references; full points need >=8: add at least {8-len(refs)} structured reference(s), cite each in the text, keep first-citation numbering order")
    else:
        notes.append(f"field references: {len(refs)} references; required at least 5, full points >=8: add at least {8-len(refs)} structured reference(s) and cite each")
    structured = sum(1 for r in refs if isinstance(r, dict)
                     and all(r.get(k) for k in ("authors", "year", "title", "source")))
    linked = sum(1 for r in refs if isinstance(r, dict) and
                 (re.fullmatch(r"10\.\d{4,9}/[A-Za-z0-9._;()/:+-]+", str(r.get("doi", "")))
                  or re.fullmatch(r"https?://[^\s{}<>\\]+", str(r.get("url", "")))))
    _unstruct = [f"[{i}] missing {', '.join(k for k in ('authors','year','title','source') if not isinstance(r,dict) or not r.get(k))}"
                 for i, r in enumerate(refs, 1) if not (isinstance(r, dict) and all(r.get(k) for k in ("authors","year","title","source")))]
    if refs and structured == len(refs):
        sc += 3
    else:
        notes.append("unstructured reference(s): " + ("; ".join(_unstruct) if _unstruct else "references list is empty") + "; fill authors, year, title and source on each listed reference")
    _unlinked = [i for i, r in enumerate(refs, 1) if not (isinstance(r, dict) and
                 (re.fullmatch(r"10\.\d{4,9}/[A-Za-z0-9._;()/:+-]+", str(r.get("doi", "")))
                  or re.fullmatch(r"https?://[^\s{}<>\\]+", str(r.get("url", "")))))]
    if refs and linked == len(refs):
        sc += 3
    else:
        notes.append(f"reference(s) without valid DOI or clean link: {[f'[{i}] doi={refs[i-1].get(chr(39)+'doi'+chr(39)) if False else refs[i-1].get('doi')!r} url={refs[i-1].get('url')!r}' if isinstance(refs[i-1],dict) else f'[{i}] not an object' for i in _unlinked]}; give each a bare DOI like 10.1234/abc (no https://doi.org/ prefix) or a clean https url with no spaces/braces")
    rec = [_recognized(r) for r in refs]
    rec_idx = [i for i, s in enumerate(rec, 1) if s]
    _alias_hint = ("recognition is exact-text: set the reference 'database' field to an exact alias from theoretical-base-sources.json "
                   "(examples: 'scielo', 'oxford academic', 'cambridge university press', 'springer', 'elsevier', 'wiley', 'taylor francis', 'sage journals', 'nature', 'science', 'plos one', 'pubmed') "
                   "or put a recognized domain in 'url'/'source_site' (scielo.br, academic.oup.com, link.springer.com, tandfonline.com); BNCC/MEC never counts")
    _rec_desc = ", ".join(f"[{i}]={rec[i-1]['name']}" for i in rec_idx) or "none"
    _unrec_desc = ", ".join(f"[{i}] source={refs[i-1].get('source')!r} database={refs[i-1].get('database')!r}" for i in range(1, len(refs)+1) if i not in rec_idx and isinstance(refs[i-1], dict)) or "none"
    if len(rec_idx) >= 3:
        sc += 3
    else:
        notes.append(f"recognized scientific sources: {len(rec_idx)}/3 required (recognized: {_rec_desc}; NOT recognized: {_unrec_desc}); add/recognize at least {3-len(rec_idx)} more reference(s) — {_alias_hint}")
    _distinct = {rec[i-1]["name"] for i in rec_idx}
    if len(_distinct) >= 2:
        sc += 2
    else:
        notes.append(f"distinct recognized sources: {len(_distinct)}/2 required (has: {sorted(_distinct) or 'none'}; recognized refs: {_rec_desc}); add a reference from a different recognized source — {_alias_hint}")
    tb = next((s.get("text", "") for s in secs if s.get("title") == "Theoretical Background"), "")
    _tb_cited = _cited(tb)
    _tb_rec = {rec[n-1]["name"] for n in _tb_cited if 1 <= n <= len(rec) and rec[n-1]}
    if len(_tb_rec) >= 2:
        sc += 2
    else:
        notes.append(f"section 'Theoretical Background' cites {_tb_cited or 'nothing'}; recognized distinct sources among them: {sorted(_tb_rec) or 'none'} ({len(_tb_rec)}/2 required); inside Theoretical Background itself, cite recognized references ({_rec_desc}) from at least 2 different sources")
    _uncited = [i for i in range(1, len(refs) + 1) if i not in cited]
    if refs and not _uncited:
        sc += 1
    else:
        notes.append(f"reference(s) never cited in the text: {[f'[{i}]' for i in _uncited] if _uncited else 'references list is empty'}; cite each listed reference at least once in a section or remove it and renumber in first-citation order")
    # On-topic references (Paulo 2026-12-26): generic references outside
    # the theme do not ground the paper. A reference counts as on-topic
    # when its title shares a distinctive word (6-letter stem) with the
    # article title/keywords. Hard failure only when most references
    # are off-topic (<40% on-topic), so interdisciplinary good papers
    # with some broad references are not barred by false alarm.
    _GENERIC = set("study studies research analysis review evidence theory theoretical background education learning teaching school student students science scientific journal article paper approach method methods model models framework system systems development history historical social society culture cultural general introduction using based toward towards through between within among".split())
    def _topic_words(t):
        return {w[:6] for w in norm(t) if len(w) >= 4 and w not in STOP and w not in _GENERIC}
    _topic = _topic_words(a.get("title", "") + " " + " ".join(
        k for k in a.get("keywords", []) if isinstance(k, str))
        if isinstance(a.get("keywords"), list) else a.get("title", ""))
    _ontopic = [i for i, r in enumerate(refs, 1) if isinstance(r, dict)
                and _topic_words(r.get("title", "")) & _topic]
    _offtopic = [i for i in range(1, len(refs) + 1) if i not in _ontopic]
    if refs and len(_ontopic) < 0.4 * len(refs):
        notes.append(f"off-topic/generic references: only {len(_ontopic)}/{len(refs)} reference titles share a distinctive word with the article title/keywords (off-topic: {[f'[{i}] {refs[i-1].get(chr(39)+'title'+chr(39))!r}' if isinstance(refs[i-1], dict) else f'[{i}]' for i in _offtopic]}); replace generic references with references about this exact theme and cite each one in the text")
    # currency: literature must include recent work (classics still count
    # for the rest; this is 2 points, not a ban on old sources)
    pub_year = int(a["published_at"][:4]) if isinstance(a.get("published_at"), str) \
        and a["published_at"][:4].isdigit() else None
    years = [r.get("year") for r in refs if isinstance(r, dict)
             and isinstance(r.get("year"), int)]
    _recent = [(i, r.get("year")) for i, r in enumerate(refs, 1) if isinstance(r, dict) and isinstance(r.get("year"), int) and pub_year and pub_year - 9 <= r["year"] <= pub_year]
    if pub_year and len(_recent) >= 2:
        sc += 2
    elif pub_year and len(_recent) == 1:
        sc += 1; notes.append(f"recent references: 1/2 required from {pub_year-9}-{pub_year} (recent: {_recent}; all years: {years}); add at least 1 more reference published {pub_year-9}-{pub_year} and cite it")
    else:
        notes.append(f"recent references: 0/2 required from the last 10 years ({(pub_year-9) if pub_year else '?'}-{pub_year or '?'}; all years: {years}); add at least 2 references from that window and cite them" if pub_year else "field published_at missing/invalid, so reference currency cannot be proven: set published_at to a past UTC time like 2026-12-20T22:05:00Z and include 2 references from its last 10 years")
    # citation accuracy: every [n] must point at a real reference, no
    # duplicated reference, no future-dated reference
    out_of_range = [n for n in cited if not 1 <= n <= len(refs)]
    seen, dup_ref, _dup_pairs = {}, False, []
    for i, r in enumerate(refs, 1):
        if isinstance(r, dict):
            key = str(r.get("doi", "")).lower() or " ".join(norm(r.get("title", "")))
            if key and key in seen:
                dup_ref = True; _dup_pairs.append(f"[{seen[key]}] and [{i}] share {'DOI '+key if r.get('doi') else 'title '+repr(r.get('title'))}")
            elif key:
                seen[key] = i
    _future = [(i, r.get("year")) for i, r in enumerate(refs, 1) if isinstance(r, dict) and isinstance(r.get("year"), int) and pub_year and r["year"] > pub_year]
    future_ref = bool(_future)
    if not out_of_range and not dup_ref and not future_ref:
        sc += 1
    else:
        if out_of_range: notes.append(f"citation(s) {[f'[{n}]' for n in sorted(set(out_of_range))]} point to no reference: only {len(refs)} references exist ([1]-[{len(refs)}]); fix the number or add the reference")
        if dup_ref: notes.append("duplicated reference(s): " + "; ".join(_dup_pairs) + "; keep one copy, remove the other and renumber citations")
        if future_ref: notes.append(f"future-dated reference(s) {_future} after published_at year {pub_year}; correct the year or replace with a reference published in {pub_year} or earlier")
    add("references", sc, 20, notes)

    # --- coherence abstract <-> conclusion / title (15)
    notes, sc = [], 0
    def content_words(t):
        return {w for w in norm(t) if len(w) > 3 and w not in STOP}
    concl = next((s.get("text", "") for s in secs if s.get("title") == "Conclusion"), "")
    aw, cw, tw = content_words(abstract), content_words(concl), content_words(a.get("title", ""))
    overlap = len(aw & cw) / max(1, min(len(aw), len(cw))) if aw and cw else 0
    if overlap >= 0.35:
        sc += 7
    elif overlap >= 0.2:
        sc += 4; notes.append(f"abstract-conclusion shared vocabulary {overlap:.0%}; full points need >=35%: reuse the abstract's key terms (objective, method, main result) in the Conclusion section")
    else:
        notes.append(f"abstract-conclusion shared vocabulary {overlap:.0%}; required >=35% for full points (>=20% for partial): rewrite the Conclusion reusing the abstract's key terms for objective, method and main result")
    low = abstract.lower()
    _part_defs = [("objective", ["objective", "aim", "purpose", "goal"]),
                  ("method", ["method", "approach", "review", "analysis", "study", "design"]),
                  ("result", ["result", "finding", "show", "found", "evidence"]),
                  ("conclusion", ["conclusion", "conclude", "therefore", "contribute"])]
    _missing_parts = [(name, ws) for name, ws in _part_defs if not any(w in low for w in ws)]
    parts = 4 - len(_missing_parts)
    sc += parts  # up to 4
    if parts < 4:
        notes.append("field abstract missing part(s): " + "; ".join(f"{name} (add a sentence using one of {ws})" for name, ws in _missing_parts))
    _title_overlap = len(tw & aw) / len(tw) if tw else 0
    if tw and _title_overlap >= 0.4:
        sc += 4
    elif tw and tw & aw:
        sc += 2; notes.append(f"title words in abstract: {_title_overlap:.0%} (missing title terms: {sorted(tw-aw)}); full points need >=40%: use at least {max(1,int(-(-0.4*len(tw)//1)))} of the title's key terms in the abstract")
    else:
        notes.append(f"title words in abstract: 0% (title terms: {sorted(tw)}); required >=40%: use the title's key terms in the abstract")
    add("coherence", sc, 15, notes)

    # --- peer_review (10): what a congress/journal board looks for.
    # Verifiable proxies only; true novelty/correctness need a human.
    notes, sc = [], 0
    sec_text = {s.get("title", ""): s.get("text", "") for s in secs}
    intro = sec_text.get("Introduction", "").lower()
    method = (sec_text.get("Method") or sec_text.get("Approach") or "").lower()
    results = (sec_text.get("Results and Discussion")
               or sec_text.get("Development and Discussion") or "")
    problem = sum(1 for w in ("problem", "question", "gap", "challenge",
                              "lack", "unknown", "uncertain", "objective", "aim")
                  if w in intro) + (1 if "?" in intro else 0)
    sc += 2 if problem >= 2 else (1 if problem == 1 else 0)
    if problem < 2: notes.append(f"section 'Introduction': problem/question markers found {problem}/2 required; state the problem explicitly using at least 2 of: problem, question, gap, challenge, lack, unknown, uncertain, objective, aim, and/or a '?' research question")
    contrib_text = (abstract + " " + intro + " " + concl).lower()
    contrib = sum(1 for w in ("contribut", "novel", "original", "advance",
                              "extend", "fill the gap", "new approach",
                              "new model", "new framework") if w in contrib_text)
    sc += 2 if contrib >= 2 else (1 if contrib == 1 else 0)
    if contrib < 2: notes.append(f"abstract+Introduction+Conclusion: contribution markers found {contrib}/2 required; state the contribution explicitly using at least 2 of: contribution, novel, original, advance, extend, fill the gap, new approach, new model, new framework")
    method_detail = sum(1 for w in ("step", "criteria", "selection", "sample",
                                    "data", "source", "search", "inclusion",
                                    "exclusion", "protocol", "procedure",
                                    "analysis", "compare", "review", "method")
                        if w in method)
    sc += 2 if method_detail >= 5 else (1 if method_detail >= 3 else 0)
    if method_detail < 5: notes.append(f"Method/Approach section: method-detail markers found {method_detail}/5 required for full points (>=3 for half); describe the procedure using at least 5 of: step, criteria, selection, sample, data, source, search, inclusion, exclusion, protocol, procedure, analysis, compare, review, method")
    res_cites = len(_cited(results))
    res_nums = len(re.findall(r"\d+(?:\.\d+)?%?", results))
    res_mark = sum(1 for w in ("result", "finding", "show", "found",
                               "evidence", "indicat", "demonstrat", "reveal")
                   if w in results.lower())
    if res_cites >= 3 and res_mark >= 2 and (res_nums >= 5 or extras >= 1):
        sc += 2
    elif res_cites >= 1 and res_mark >= 1:
        sc += 1; notes.append(f"Results/Development section: citations={res_cites} (need >=3), result markers={res_mark} (need >=2 of result/finding/show/found/evidence/indicates/demonstrates/reveal), numbers={res_nums} (need >=5 numbers or >=1 figure/table/equation, has {extras}); add the missing citations/numbers/evidence object")
    else:
        notes.append(f"Results/Development section: citations={res_cites} (need >=3), result markers={res_mark} (need >=2), numbers={res_nums} (need >=5 or an evidence object); prove results with cited, numeric evidence")
    rw = content_words(results)
    follow = len(rw & cw) / max(1, min(len(rw), len(cw))) if rw and cw else 0
    sc += 2 if follow >= 0.3 else (1 if follow >= 0.2 else 0)
    if follow < 0.3: notes.append(f"Conclusion vs Results shared vocabulary {follow:.0%}; full points need >=30% (>=20% for half): make the Conclusion restate the Results' key terms and findings")
    add("peer_review", sc, 10, notes)

    # --- repetition (10)
    notes, sc = [], 10
    sents = [" ".join(norm(s)) for s in _sentences(abstract + " " + body)]
    dup = [s for s in set(sents) if sents.count(s) > 1 and len(s.split()) >= 8]
    if dup:
        sc -= min(4, len(dup)); notes.append(f"{len(dup)} repeated sentence(s), each must appear once (rewrite/remove repeats): " + "; ".join(f"'{d[:90]}...' x{sents.count(d)}" for d in sorted(dup)[:3]))
    paras = [" ".join(norm(p)) for p in re.split(r"\n\s*\n", body) if len(p.split()) >= 20]
    _duppara = [p_ for p_ in set(paras) if paras.count(p_) > 1]
    if _duppara:
        sc -= 3; notes.append("duplicate paragraph(s), keep one copy: " + "; ".join(f"'{p_[:90]}...' x{paras.count(p_)}" for p_ in sorted(_duppara)[:2]))
    sh = [_shingles(norm(s.get("text", ""))) for s in secs]
    _pairs = [(_sim(sh[i], sh[j]), titles[i], titles[j]) for i in range(len(sh)) for j in range(i + 1, len(sh))]
    worst, _wa, _wb = max(_pairs, default=(0, "", ""))
    if worst >= 0.35:
        sc -= 3; notes.append(f"sections '{_wa}' x '{_wb}' too similar: similarity {worst:.2f}, must be under 0.35; rewrite shared passages")
    elif worst >= 0.2:
        sc -= 1.5; notes.append(f"sections '{_wa}' x '{_wb}' somewhat similar: similarity {worst:.2f}; full points need under 0.20; rewrite shared passages")
    _absim = _sim(_shingles(norm(abstract)), _shingles(norm(body)))
    if _absim >= 0.35:
        sc -= 2; notes.append(f"abstract copied from body: similarity {_absim:.2f}, must be under 0.35; rewrite the abstract in its own words")
    add("repetition", sc, 10, notes)

    # --- readability (10)
    notes, sc = [], 0
    sl = [len(s.split()) for s in _sentences(body)]
    if sl:
        avg = sum(sl) / len(sl)
        sc += 5 if avg <= 25 else (3 if avg <= 35 else 0)
        if avg > 25:
            notes.append(f"average sentence {avg:.1f} words over {len(sl)} sentences; full points need <=25 (<=35 partial): split long sentences, aim 15-22 words each")
        _long_sents = [(len(x.split()), x) for x in _sentences(body) if len(x.split()) > 60]
        long_ = len(_long_sents)
        sc += 3 if not long_ else max(0, 3 - long_)
        if long_:
            notes.append(f"{long_} sentence(s) over 60 words (lengths: {sorted((n for n, _ in _long_sents), reverse=True)}; longest starts '{max(_long_sents)[1][:90]}...'); split every sentence over 60 words")
        _para_secs = [(s.get("title", ""), len(p.split())) for s in secs for p in re.split(r"\n\s*\n", s.get("text", "")) if p.strip()]
        paras_w = [n for _, n in _para_secs]
        sc += 2 if paras_w and max(paras_w) <= 350 else 0
        if paras_w and max(paras_w) > 350:
            _big = [(t, n) for t, n in _para_secs if n > 350]
            notes.append(f"paragraph(s) over 350 words: {_big}; required every paragraph <=350 words: insert blank-line paragraph breaks (\\n\\n in the JSON text) so no paragraph exceeds 350 words, aim under 300")
    else:
        notes.append("no readable body text")
    add("readability", sc, 10, notes)

    # --- originality (10): lexical diversity, unique shingles, no filler
    notes, sc = [], 0
    vocab = norm(body)
    if vocab:
        ttr = len(set(vocab)) / len(vocab)
        sc += 5 if ttr >= 0.18 else (3 if ttr >= 0.12 else 1)
        if ttr < 0.18:
            notes.append(f"lexical diversity {ttr:.2f} ({len(set(vocab))} distinct words / {len(vocab)} total); full points need >=0.18 (>=0.12 partial): vary vocabulary, avoid repeating the same terms, aim total 5500-6200 words")
        all_sh = [" ".join(vocab[i:i+8]) for i in range(max(0, len(vocab) - 7))]
        uniq = len(set(all_sh)) / max(1, len(all_sh))
        sc += 5 if uniq >= 0.95 else (3 if uniq >= 0.85 else 0)
        if uniq < 0.95:
            notes.append(f"repeated phrasing: unique 8-word sequences {uniq:.2f}; full points need >=0.95 (>=0.85 partial): rewrite repeated phrases instead of reusing the same wording")
    else:
        notes.append("empty body")
    add("originality", sc, 10, notes)

    score = round(sum(c["score"] for c in crit.values()), 1)
    # Rigorous gate: high total is not enough - ANY weak criterion bars.
    weak = [k for k, v in crit.items() if v["score"] < v["max"] * CRITERION_MIN]
    hard = []
    if not (CFG.get("min_words", 4900) <= words <= CFG.get("max_words", 8600)):
        hard.append(f"words {words} outside {CFG.get('min_words',4900)}-{CFG.get('max_words',8600)} (10-15 pages)")
    if len(rec_idx) < 3:
        hard.append(f"recognized scientific sources {len(rec_idx)}/3 required (recognized: {_rec_desc}; NOT recognized: {_unrec_desc}); fix exactly as in the references note above")
    if refs and linked < len(refs):
        hard.append(f"reference(s) {[f'[{i}]' for i in _unlinked]} without valid DOI or clean link; give each a bare DOI or clean https url")
    if dup:
        hard.append("repeated sentence(s): " + "; ".join(f"'{d[:90]}...' x{sents.count(d)}" for d in sorted(dup)[:3]))
    if out_of_range:
        hard.append(f"citation(s) {[f'[{n}]' for n in sorted(set(out_of_range))]} point to no reference (only [1]-[{len(refs)}] exist)")
    if dup_ref:
        hard.append("duplicated reference(s): " + "; ".join(_dup_pairs))
    if not cited:
        hard.append("no in-text citations at all: cite references throughout the sections with [n] markers; a reference list alone does not ground the paper")
    if _uncited:
        hard.append(f"reference(s) {[f'[{i}]' for i in _uncited]} never cited in the text; cite each listed reference at least once or remove it and renumber in first-citation order")
    if refs and len(_ontopic) < 0.4 * len(refs):
        hard.append(f"generic/off-topic references: only {len(_ontopic)}/{len(refs)} reference titles are about this theme (title/keywords); replace off-topic references {[f'[{i}]' for i in _offtopic]} with references about the exact theme and cite each in the text")
    # Extra safe quality gates (Paulo 2026-12-26), only clear cases so
    # good papers are not barred by false alarm.
    _broken = re.findall(r"\b(?:is|are|was|were)\s+(?:a|an|the)\s+(?:during|between|among|within|across)\b|\b(?:parties|studies|results|findings|systems|methods)\s+is\b|\b(the|a|an|of|to|in)\s+\1\b",
                         (abstract + " " + body).lower())
    if _broken:
        hard.append("broken sentence(s) detected (grammar template error like 'is a during' or plural subject with 'is'); rewrite the broken sentence(s) in correct English")
    _first = next((c for c in abstract.strip() if c.isalpha()), "")
    if _first and _first.islower():
        hard.append("abstract starts with a lowercase letter (proper name in lowercase); capitalize the first word of the abstract")
    if concl and _topic and not (_topic_words(concl) & _topic):
        hard.append("generic template conclusion: the Conclusion mentions no distinctive word from the title/keywords; rewrite it about this exact theme and its results")
    # Weak/generic theme (Paulo 2026-12-26): only unpublished, strong
    # themes. Strong = specific, with a real anchor in the discipline,
    # not a generic teaching mould. Clear mould phrases only, so a
    # specific good title is not barred by false alarm.
    _title_low = " " + re.sub(r"[^a-z0-9 ]", " ", a.get("title", "").lower()) + " "
    _MOULD = ["creativity and problem solving", "critical thinking and problem solving",
              "in project weeks", "in the classroom", "classroom activities",
              "teaching and learning strategies", "student engagement strategies",
              "21st century skills", "innovative approaches to teaching",
              "exploring the world of", "the importance of education",
              "learning outcomes and assessment", "hands on learning activities",
              "fun and engaging activities", "a comprehensive guide to",
              "an introduction to the world of", "understanding the basics of"]
    _mould_hit = [m for m in _MOULD if f" {m} " in _title_low or f" {m}:" in a.get("title","").lower()]
    _distinct_title = _topic_words(a.get("title", ""))
    if _mould_hit or len(_distinct_title) < 2:
        hard.append(f"weak/generic theme: title {a.get('title')!r} uses a generic teaching mould {_mould_hit or 'with fewer than 2 distinctive theme words'}; choose an unpublished, strong theme: specific, with a real anchor in the discipline (a named place, person, organism, mechanism, work, event or concrete problem), not a generic mould and not a repeated series")
    _table_errors = []
    for _t in a.get("tables", []) if isinstance(a.get("tables"), list) else []:
        _rows = _t.get("rows", []) if isinstance(_t, dict) else []
        if not _rows:
            continue
        _labels = [str(r[0]).strip().lower() for r in _rows[1:] if isinstance(r, list) and r]
        if len(_labels) != len(set(_labels)):
            _table_errors.append("duplicate row label (swapped/duplicated indicator)")
        _head = [str(h) for h in _rows[0]] if isinstance(_rows[0], list) else []
        for _ci, _h in enumerate(_head):
            if "%" in _h or "percent" in _h.lower():
                for _r in _rows[1:]:
                    if isinstance(_r, list) and _ci < len(_r):
                        _m = re.search(r"\d+(?:\.\d+)?", str(_r[_ci]))
                        if _m and float(_m.group()) > 100:
                            _table_errors.append(f"percentage over 100 in column {_h!r}: {_r[_ci]!r} (swapped indicator)")
    if _table_errors:
        hard.append("table indicator error: " + "; ".join(sorted(set(_table_errors))) + "; fix the table values/labels")
    return {"score": score, "min_score": MIN_SCORE,
            "criterion_min_fraction": CRITERION_MIN,
            "weak_criteria": weak, "hard_failures": hard,
            "approved": score >= MIN_SCORE and not weak and not hard,
            "criteria": crit}

def correction_block(rep, slug=""):
    """Self-sufficient block for the Muse that wrote the paper: where, current value,
    required value and exact action for every barred item, no
    interpretation needed (Paulo 2026-12-21)."""
    lines = ["=== DRAGONFLY CORRECTION REPORT - for the Muse that wrote the paper ===",
             f"Article slug: {slug or '(see JSON slug field)'}",
             "Fix ONLY the items below. Do not change the slug, discipline or article_type.",
             "Return the COMPLETE corrected JSON (not a diff, not an explanation).",
             "Exact targets: total 5500-6200 words (hard range 4900-8600, PDF 10-15 pages); abstract 150-250 words with objective/method/result/conclusion sentences; "
             "keywords 3-6; 5 sections in the required order, each >=120 words and cited (except Conclusion); references >=8, each with authors/year/title/source + bare DOI or clean https url, "
             ">=3 from recognized sources (exact alias in 'database', e.g. 'scielo', 'oxford academic', 'springer', 'taylor francis'), >=2 distinct recognized, Theoretical Background citing >=2 distinct recognized, "
             ">=2 references from the last 10 years, every reference cited, numbering in first-citation order; sentences average <=25 words, none over 60; paragraphs <=350 words separated by blank lines; no repeated sentence."]
    n = 0
    for h in rep.get("hard_failures", []):
        n += 1; lines.append(f"{n}. [HARD FAILURE - must fix] {h}")
    for name, c in rep["criteria"].items():
        for note in c["notes"]:
            n += 1; lines.append(f"{n}. [criterion {name} {c['score']}/{c['max']}] {note}")
    if n == 0:
        lines.append("No corrections: quality approved.")
    lines.append("=== END OF CORRECTION REPORT ===")
    return "\n".join(lines)

def format_report(rep, slug=""):
    lines = [f"Quality score: {rep['score']}/100 "
             f"({'APPROVED' if rep['approved'] else 'BARRED'}, minimum {rep['min_score']}, "
             f"every criterion >= {int(rep.get('criterion_min_fraction',0.8)*100)}%)"]
    if rep.get("weak_criteria"):
        lines.append("  WEAK CRITERIA (barred): " + ", ".join(rep["weak_criteria"]))
    if rep.get("hard_failures"):
        lines.append("  HARD FAILURES: " + "; ".join(rep["hard_failures"]))
    for name, c in rep["criteria"].items():
        line = f"  {name}: {c['score']}/{c['max']}"
        if c["notes"]:
            line += " — " + "; ".join(c["notes"])
        lines.append(line)
    if not rep["approved"]:
        lines.append(correction_block(rep, slug))
    return "\n".join(lines)

if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if x != "--json"]
    a = json.load(open(args[0], encoding="utf-8"))
    rep = quality_report(a)
    print(json.dumps(rep, ensure_ascii=False, indent=2) if "--json" in sys.argv
          else format_report(rep, a.get("slug", "") if isinstance(a, dict) else ""))
    sys.exit(0 if rep["approved"] else 1)
