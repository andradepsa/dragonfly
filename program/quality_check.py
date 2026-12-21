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
    if titles == _expected(a.get("article_type", "")):
        sc += 4
    else:
        notes.append("sections not in standard order for the article type")
    lens = [len(s.get("text", "").split()) for s in secs]
    if lens and min(lens) >= 120:
        sc += 2
    else:
        notes.append("a section is under 120 words")
    if lens and max(lens) <= 3 * max(1, min(lens)):
        sc += 1
    else:
        notes.append("sections very unbalanced")
    abw = len(abstract.split())
    if 150 <= abw <= 250:
        sc += 2
    else:
        notes.append(f"abstract {abw} words (150-250)")
    kw = a.get("keywords", [])
    if isinstance(kw, list) and 3 <= len(kw) <= 6:
        sc += 1
    else:
        notes.append("keywords must be 3-6")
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
    if lens and sum(lens) / len(lens) >= 700:
        sc += 3
    elif lens and sum(lens) / len(lens) >= 400:
        sc += 1.5; notes.append("sections could be deeper")
    else:
        notes.append("sections shallow on average")
    density = len(cited) / max(1, words / 1000)
    if density >= 3:
        sc += 2
    elif density >= 1.5:
        sc += 1; notes.append("citation density low")
    else:
        notes.append("almost no citations for the length")
    extras = sum(len(a.get(k, [])) for k in ("figures", "tables", "equations")
                 if isinstance(a.get(k), list))
    sc += 3 if extras >= 2 else (1.5 if extras == 1 else 0)
    if not extras:
        notes.append("no figure/table/equation")
    add("depth", sc, 15, notes)

    # --- references (20): grounded, linked, cited, recognized, current, precise
    notes, sc = [], 0
    if len(refs) >= 8:
        sc += 3
    elif len(refs) >= 5:
        sc += 2; notes.append("only 5-7 references")
    else:
        notes.append("fewer than 5 references")
    structured = sum(1 for r in refs if isinstance(r, dict)
                     and all(r.get(k) for k in ("authors", "year", "title", "source")))
    linked = sum(1 for r in refs if isinstance(r, dict) and
                 (re.fullmatch(r"10\.\d{4,9}/[A-Za-z0-9._;()/:+-]+", str(r.get("doi", "")))
                  or re.fullmatch(r"https?://[^\s{}<>\\]+", str(r.get("url", "")))))
    if refs and structured == len(refs):
        sc += 3
    else:
        notes.append("unstructured reference(s)")
    if refs and linked == len(refs):
        sc += 3
    else:
        notes.append("reference without DOI or clean link")
    rec = [_recognized(r) for r in refs]
    rec_idx = [i for i, s in enumerate(rec, 1) if s]
    if len(rec_idx) >= 3:
        sc += 3
    else:
        notes.append("under 3 references from recognized scientific sources")
    if len({rec[i-1]["name"] for i in rec_idx}) >= 2:
        sc += 2
    else:
        notes.append("recognized base from a single source")
    tb = next((s.get("text", "") for s in secs if s.get("title") == "Theoretical Background"), "")
    if len({rec[n-1]["name"] for n in _cited(tb) if 1 <= n <= len(rec) and rec[n-1]}) >= 2:
        sc += 2
    else:
        notes.append("Theoretical Background cites under 2 recognized sources")
    if refs and all(i in cited for i in range(1, len(refs) + 1)):
        sc += 1
    else:
        notes.append("reference never cited")
    # currency: literature must include recent work (classics still count
    # for the rest; this is 2 points, not a ban on old sources)
    pub_year = int(a["published_at"][:4]) if isinstance(a.get("published_at"), str) \
        and a["published_at"][:4].isdigit() else None
    years = [r.get("year") for r in refs if isinstance(r, dict)
             and isinstance(r.get("year"), int)]
    if pub_year and sum(1 for y in years if pub_year - 9 <= y <= pub_year) >= 2:
        sc += 2
    elif pub_year and any(pub_year - 9 <= y <= pub_year for y in years):
        sc += 1; notes.append("only one reference from the last 10 years")
    else:
        notes.append("no reference from the last 10 years (literature not current)")
    # citation accuracy: every [n] must point at a real reference, no
    # duplicated reference, no future-dated reference
    out_of_range = [n for n in cited if not 1 <= n <= len(refs)]
    seen, dup_ref = set(), False
    for r in refs:
        if isinstance(r, dict):
            key = str(r.get("doi", "")).lower() or " ".join(norm(r.get("title", "")))
            dup_ref = dup_ref or (bool(key) and key in seen)
            seen.add(key)
    future_ref = bool(pub_year and any(y > pub_year for y in years))
    if not out_of_range and not dup_ref and not future_ref:
        sc += 1
    else:
        if out_of_range: notes.append(f"citation(s) {sorted(set(out_of_range))} point to no reference")
        if dup_ref: notes.append("duplicated reference")
        if future_ref: notes.append("future-dated reference")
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
        sc += 4; notes.append("abstract-conclusion overlap modest")
    else:
        notes.append("abstract and conclusion barely share vocabulary")
    low = abstract.lower()
    parts = sum(1 for words_ in (["objective", "aim", "purpose", "goal"],
                                 ["method", "approach", "review", "analysis", "study", "design"],
                                 ["result", "finding", "show", "found", "evidence"],
                                 ["conclusion", "conclude", "therefore", "contribute"])
                if any(w in low for w in words_))
    sc += parts  # up to 4
    if parts < 4:
        notes.append("abstract missing objective/method/result/conclusion")
    if tw and len(tw & aw) / len(tw) >= 0.4:
        sc += 4
    elif tw and tw & aw:
        sc += 2; notes.append("title weakly reflected in abstract")
    else:
        notes.append("title not reflected in abstract")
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
    if problem < 2: notes.append("introduction states no clear problem/question/gap")
    contrib_text = (abstract + " " + intro + " " + concl).lower()
    contrib = sum(1 for w in ("contribut", "novel", "original", "advance",
                              "extend", "fill the gap", "new approach",
                              "new model", "new framework") if w in contrib_text)
    sc += 2 if contrib >= 2 else (1 if contrib == 1 else 0)
    if contrib < 2: notes.append("contribution/originality not explicitly stated")
    method_detail = sum(1 for w in ("step", "criteria", "selection", "sample",
                                    "data", "source", "search", "inclusion",
                                    "exclusion", "protocol", "procedure",
                                    "analysis", "compare", "review", "method")
                        if w in method)
    sc += 2 if method_detail >= 5 else (1 if method_detail >= 3 else 0)
    if method_detail < 5: notes.append("method not transparent/replicable enough")
    res_cites = len(_cited(results))
    res_nums = len(re.findall(r"\d+(?:\.\d+)?%?", results))
    res_mark = sum(1 for w in ("result", "finding", "show", "found",
                               "evidence", "indicat", "demonstrat", "reveal")
                   if w in results.lower())
    if res_cites >= 3 and res_mark >= 2 and (res_nums >= 5 or extras >= 1):
        sc += 2
    elif res_cites >= 1 and res_mark >= 1:
        sc += 1; notes.append("results weakly proven (citations/numbers/evidence)")
    else:
        notes.append("results not proven with cited evidence")
    rw = content_words(results)
    follow = len(rw & cw) / max(1, min(len(rw), len(cw))) if rw and cw else 0
    sc += 2 if follow >= 0.3 else (1 if follow >= 0.2 else 0)
    if follow < 0.3: notes.append("conclusion does not clearly follow the results")
    add("peer_review", sc, 10, notes)

    # --- repetition (10)
    notes, sc = [], 10
    sents = [" ".join(norm(s)) for s in _sentences(abstract + " " + body)]
    dup = [s for s in set(sents) if sents.count(s) > 1 and len(s.split()) >= 8]
    if dup:
        sc -= min(4, len(dup)); notes.append(f"{len(dup)} repeated sentence(s)")
    paras = [" ".join(norm(p)) for p in re.split(r"\n\s*\n", body) if len(p.split()) >= 20]
    if len(paras) != len(set(paras)):
        sc -= 3; notes.append("duplicate paragraph")
    sh = [_shingles(norm(s.get("text", ""))) for s in secs]
    worst = max((_sim(sh[i], sh[j]) for i in range(len(sh))
                 for j in range(i + 1, len(sh))), default=0)
    if worst >= 0.35:
        sc -= 3; notes.append(f"sections too similar ({worst:.2f})")
    elif worst >= 0.2:
        sc -= 1.5; notes.append(f"sections somewhat similar ({worst:.2f})")
    if _sim(_shingles(norm(abstract)), _shingles(norm(body))) >= 0.35:
        sc -= 2; notes.append("abstract copied from body")
    add("repetition", sc, 10, notes)

    # --- readability (10)
    notes, sc = [], 0
    sl = [len(s.split()) for s in _sentences(body)]
    if sl:
        avg = sum(sl) / len(sl)
        sc += 5 if avg <= 25 else (3 if avg <= 35 else 0)
        if avg > 25:
            notes.append(f"average sentence {avg:.0f} words")
        long_ = sum(1 for x in sl if x > 60)
        sc += 3 if not long_ else max(0, 3 - long_)
        if long_:
            notes.append(f"{long_} sentence(s) over 60 words")
        paras_w = [len(p.split()) for p in re.split(r"\n\s*\n", body) if p.strip()]
        sc += 2 if paras_w and max(paras_w) <= 350 else 0
        if paras_w and max(paras_w) > 350:
            notes.append("very long paragraph(s)")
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
            notes.append(f"lexical diversity {ttr:.2f}")
        all_sh = [" ".join(vocab[i:i+8]) for i in range(max(0, len(vocab) - 7))]
        uniq = len(set(all_sh)) / max(1, len(all_sh))
        sc += 5 if uniq >= 0.95 else (3 if uniq >= 0.85 else 0)
        if uniq < 0.95:
            notes.append(f"repeated phrasing (unique 8-grams {uniq:.2f})")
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
        hard.append("under 3 references from recognized scientific sources")
    if refs and linked < len(refs):
        hard.append("reference without DOI or clean link")
    if dup:
        hard.append("repeated sentence(s)")
    if out_of_range:
        hard.append(f"citation(s) {sorted(set(out_of_range))} point to no reference")
    if dup_ref:
        hard.append("duplicated reference")
    return {"score": score, "min_score": MIN_SCORE,
            "criterion_min_fraction": CRITERION_MIN,
            "weak_criteria": weak, "hard_failures": hard,
            "approved": score >= MIN_SCORE and not weak and not hard,
            "criteria": crit}

def format_report(rep):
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
    return "\n".join(lines)

if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if x != "--json"]
    a = json.load(open(args[0], encoding="utf-8"))
    rep = quality_report(a)
    print(json.dumps(rep, ensure_ascii=False, indent=2) if "--json" in sys.argv
          else format_report(rep))
    sys.exit(0 if rep["approved"] else 1)
