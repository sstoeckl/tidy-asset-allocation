"""Measure the form of a rendered chapter against the rules of pilot/README.md.

    python tools/pilot-check.py pilot/09-mean-variance.html
    python tools/pilot-check.py D:/tmp/tidyaa_book/chapters/09-mean-variance.html
    python tools/pilot-check.py pilot/14-risk-based-allocation.html --json

Works on a pilot page and on a page of the rendered book alike, so the two can
be set side by side. It counts; it does not judge. What it reports:

  - the sections, with their words of running text, paragraphs, figures,
    tables and code blocks;
  - paragraphs longer than 120 words and paragraphs carrying more than five
    numbers (figure, table, equation and chapter numbers, years in citations
    and model years are not counted);
  - figures that are not announced in the text before they appear, or not
    read after;
  - headings that name a role, ask a question or sit at the third level;
  - wordings the house rules exclude, and sentences of six words or fewer,
    which is where a verdict sentence would show up;
  - callouts, takeaways and exercises.

"Running text" is every paragraph outside callouts, captions, takeaways and
exercises. A paragraph that holds only a display equation is not a paragraph.
"""
import io, json, re, statistics, sys

import lxml.html

MAX_WORDS = 120
MAX_NUMBERS = 5

ROLE = re.compile(r"\b(Theory|Implementation|Application|Results)\b")
REF = re.compile(r"\b(Figure|Table|Equation|Section|Chapter|Appendix|Exercise|Part)s?\s+[0-9A-Z][0-9.]*", re.I)
MODEL_YEAR = re.compile(r"\bmodel years?\s+[0-9]+(\s*(to|and|through)\s*[0-9]+)?", re.I)
NUMBER = re.compile(r"(?<![\w.])[-+\u2212]?[0-9][0-9,]*(?:\.[0-9]+)?%?")
SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z`(])")
BANNED = [
    ("beaten", re.compile(r"\bbeat(en|s|ing)?\b", re.I)),
    ("quiet", re.compile(r"\bquiet\w*\b", re.I)),
    ("second person", re.compile(r"\byou(r|rs)?\b", re.I)),
    ("dash as parenthesis", re.compile(r"\s[\u2014\u2013]\s|\w\u2014\w")),
    ("antithesis", re.compile(r"\b(is|are|was|does|do)\s+not\b[^.;?]*[.;]\s+(It|They|That|This)\s+(is|are|was|does)\b")),
]


def text_of(el, drop=("math", "code")):
    """Text of an element with mathematics and code replaced by a token, and
    with citations removed, so that neither counts as numbers."""
    el = lxml.html.fromstring(lxml.html.tostring(el))        # a private copy
    for bad in el.xpath(".//math | .//span[contains(@class,'math')] | .//span[contains(@class,'citation')]"):
        tail = bad.tail or ""
        parent = bad.getparent()
        if parent is None:
            continue
        token = " (cite) " if "citation" in (bad.get("class") or "") else " MATH "
        prev = bad.getprevious()
        if prev is not None:
            prev.tail = (prev.tail or "") + token + tail
        else:
            parent.text = (parent.text or "") + token + tail
        parent.remove(bad)
    return re.sub(r"\s+", " ", el.text_content()).strip()


def count_numbers(el):
    el = lxml.html.fromstring(lxml.html.tostring(el))
    for bad in el.xpath(".//math | .//span[contains(@class,'math')] | .//span[contains(@class,'citation')] | .//code"):
        tail = bad.tail or ""
        parent = bad.getparent()
        if parent is None:
            continue
        prev = bad.getprevious()
        if prev is not None:
            prev.tail = (prev.tail or "") + " " + tail
        else:
            parent.text = (parent.text or "") + " " + tail
        parent.remove(bad)
    t = re.sub(r"\s+", " ", el.text_content())
    t = REF.sub(" ", t)
    t = MODEL_YEAR.sub(" ", t)
    return len(NUMBER.findall(t))


def is_display_only(p):
    """A paragraph whose whole content is one display equation."""
    if not p.xpath(".//math[@display='block'] | .//span[contains(@class,'math display')]"):
        return False
    return len(text_of(p).replace("MATH", "").strip(" .,;")) == 0


def has_ancestor(el, pred):
    a = el.getparent()
    while a is not None:
        if pred(a):
            return True
        a = a.getparent()
    return False


def cls(el):
    return el.get("class") or ""


def measure(path):
    doc = lxml.html.fromstring(io.open(path, encoding="utf-8").read())
    mains = doc.xpath("//main")
    main = mains[0] if mains else doc
    for bad in main.xpath(".//*[@id='quarto-appendix'] | .//*[@id='refs'] | .//script | .//style"
                          " | .//nav | .//*[contains(@class,'chapter-banner')] | .//*[contains(@class,'giscus')]"
                          " | .//*[@id='quarto-margin-sidebar'] | .//*[contains(@class,'page-navigation')]"):
        if bad.getparent() is not None:
            bad.getparent().remove(bad)

    order = {el: i for i, el in enumerate(main.iter())}

    # ---- sections ---------------------------------------------------------
    def heading_text(h):
        h = lxml.html.fromstring(lxml.html.tostring(h))
        for n in h.xpath(".//*[contains(@class,'header-section-number')] | .//*[contains(@class,'chapter-number')]"):
            tail = n.tail or ""
            par = n.getparent()
            if par is not None:
                par.text = (par.text or "") + tail
                par.remove(n)
        return re.sub(r"\s+", " ", h.text_content()).strip()

    h2s = main.xpath(".//section[contains(@class,'level2')]/h2")
    h3s = [heading_text(h) for h in main.xpath(".//section[contains(@class,'level3')]/h3")
           if not has_ancestor(h, lambda a: "callout" in cls(a))]

    def section_of(el):
        a = el
        while a is not None:
            if a.tag == "section" and "level2" in cls(a):
                hs = a.xpath("./h2")
                return heading_text(hs[0]) if hs else "(untitled)"
            a = a.getparent()
        return "Opening"

    closing = ("Key Takeaways", "Exercises")

    # ---- paragraphs -------------------------------------------------------
    paragraphs = []
    for p in main.xpath(".//p"):
        if has_ancestor(p, lambda a: a.tag in ("figure", "figcaption", "li", "table", "header", "details")
                        or "callout" in cls(a) or "cell-output" in cls(a) or "caption" in cls(a)):
            continue
        if is_display_only(p):
            continue
        sec = section_of(p)
        if sec in closing:
            continue
        t = text_of(p)
        if not t:
            continue
        paragraphs.append({"section": sec, "text": t, "words": len(t.split()),
                           "numbers": count_numbers(p), "el": p})

    # ---- figures and tables ----------------------------------------------
    def floats(prefix):
        out = []
        for f in main.xpath(".//*[starts-with(@id,'%s-')]" % prefix):
            if "quarto-float" not in cls(f) and f.tag != "figure" and "quarto-figure" not in cls(f) and "cell" not in cls(f):
                if not f.xpath(".//figure | .//table"):
                    continue
            fid = f.get("id")
            if fid.endswith("-caption") or "caption" in fid:
                continue
            refs = [a for a in main.xpath(".//a[contains(@class,'quarto-xref')]")
                    if (a.get("href") or "").endswith("#" + fid)]
            refs = [a for a in refs if not has_ancestor(a, lambda x: x.tag in ("figcaption",) or x is f)]
            before = any(order[a] < order[f] for a in refs)
            after = any(order[a] > order[f] for a in refs)
            out.append({"id": fid, "section": section_of(f), "announced": before, "read_after": after,
                        "referenced": bool(refs)})
        seen, uniq = set(), []
        for o in out:
            if o["id"] not in seen:
                seen.add(o["id"])
                uniq.append(o)
        return uniq

    figures, tables = floats("fig"), floats("tbl")

    # ---- callouts, code, closing sections -------------------------------
    callouts = [c for c in main.xpath(".//div[contains(@class,'callout ') or @class='callout']")
                if "callout-" in cls(c)]
    callouts = [c for c in callouts if not has_ancestor(c, lambda a: "callout" in cls(a))]
    collapsed = [c for c in callouts if c.xpath(".//*[contains(@class,'callout-collapse')]")]
    kinds = {}
    for c in callouts:
        k = re.search(r"callout-(note|warning|important|tip|caution)", cls(c))
        kinds[k.group(1) if k else "other"] = kinds.get(k.group(1) if k else "other", 0) + 1
    callout_words = sum(len(text_of(c).split()) for c in callouts)

    code_blocks = [c for c in main.xpath(".//div[contains(@class,'sourceCode')]/pre | .//pre[contains(@class,'sourceCode')]")]
    code_blocks = list(dict.fromkeys(code_blocks))
    code_lines = sum(len([l for l in c.text_content().splitlines() if l.strip()]) for c in code_blocks)

    def list_items(title):
        for h in h2s:
            if heading_text(h) == title:
                return h.getparent().xpath("./ul/li | ./ol/li")
        return []

    takeaways = list_items("Key Takeaways")
    exercises = list_items("Exercises")
    takeaway_numbers = [count_numbers(li) for li in takeaways]

    # ---- per section ------------------------------------------------------
    names = ["Opening"] + [heading_text(h) for h in h2s]
    sections = []
    for name in names:
        ps = [p for p in paragraphs if p["section"] == name]
        sections.append({
            "title": name,
            "words": sum(p["words"] for p in ps),
            "paragraphs": len(ps),
            "figures": sum(1 for f in figures if f["section"] == name),
            "tables": sum(1 for t in tables if t["section"] == name),
            "code_blocks": sum(1 for c in code_blocks if section_of(c) == name
                               and not has_ancestor(c, lambda a: "callout" in cls(a))),
        })

    # ---- wording ----------------------------------------------------------
    wording, short = [], []
    for p in paragraphs:
        for label, rx in BANNED:
            for m in rx.finditer(p["text"]):
                s = max(0, m.start() - 50)
                wording.append({"kind": label, "section": p["section"],
                                "context": p["text"][s:m.end() + 50]})
        for sent in SENTENCE.split(p["text"]):
            n = len(sent.split())
            if 0 < n <= 6 and not REF.search(sent) and "MATH" not in sent:
                short.append({"section": p["section"], "sentence": sent})
            if sent.rstrip().endswith("?"):
                wording.append({"kind": "question", "section": p["section"], "context": sent})

    bad_headings = [t for t in names[1:] if t not in closing and (ROLE.search(t) or t.endswith("?"))]

    words = [p["words"] for p in paragraphs]
    out = {
        "file": path.replace("\\", "/"),
        "running_words": sum(words),
        "paragraphs": len(words),
        "median_paragraph": statistics.median(words) if words else 0,
        "longest_paragraph": max(words) if words else 0,
        "over_length": [{"section": p["section"], "words": p["words"], "starts": p["text"][:70]}
                        for p in paragraphs if p["words"] > MAX_WORDS],
        "over_numbers": [{"section": p["section"], "numbers": p["numbers"], "starts": p["text"][:70]}
                         for p in paragraphs if p["numbers"] > MAX_NUMBERS],
        "sections": sections,
        "step_sections": len([n for n in names[1:] if n not in closing]),
        "third_level_headings": h3s,
        "role_or_question_headings": bad_headings,
        "figures": figures,
        "tables": tables,
        "figures_unannounced": [f["id"] for f in figures if not f["announced"]],
        "figures_unread": [f["id"] for f in figures if not f["read_after"]],
        "tables_unreferenced": [t["id"] for t in tables if not t["referenced"]],
        "callouts": len(callouts), "callouts_collapsed": len(collapsed), "callout_kinds": kinds,
        "callout_words": callout_words,
        "code_blocks": len(code_blocks), "code_lines": code_lines,
        "takeaways": len(takeaways), "takeaways_over_one_number": sum(1 for n in takeaway_numbers if n > 1),
        "exercises": len(exercises),
        "wording": wording,
        "short_sentences": short,
    }
    return out


def report(m):
    w = sys.stdout.write
    w("%s\n" % m["file"])
    w("  running text %d words in %d paragraphs; median %d, longest %d\n" % (
        m["running_words"], m["paragraphs"], m["median_paragraph"], m["longest_paragraph"]))
    w("  %d sections before the takeaways; %d code blocks (%d lines); %d figures, %d tables\n" % (
        m["step_sections"], m["code_blocks"], m["code_lines"], len(m["figures"]), len(m["tables"])))
    w("  callouts %d (%d collapsed, %d words) %s; takeaways %d (%d with more than one number); exercises %d\n" % (
        m["callouts"], m["callouts_collapsed"], m["callout_words"], m["callout_kinds"],
        m["takeaways"], m["takeaways_over_one_number"], m["exercises"]))
    w("\n  %-58s %6s %5s %4s %4s %5s\n" % ("section", "words", "para", "fig", "tbl", "code"))
    for s in m["sections"]:
        w("  %-58s %6d %5d %4d %4d %5d\n" % (s["title"][:58], s["words"], s["paragraphs"],
                                             s["figures"], s["tables"], s["code_blocks"]))

    def block(title, rows, fmt):
        w("\n  %s: %d\n" % (title, len(rows)))
        for r in rows:
            w("    " + fmt(r) + "\n")

    block("paragraphs over %d words" % MAX_WORDS, m["over_length"],
          lambda r: "%4d  [%s] %s…" % (r["words"], r["section"][:28], r["starts"]))
    block("paragraphs with more than %d numbers" % MAX_NUMBERS, m["over_numbers"],
          lambda r: "%4d  [%s] %s…" % (r["numbers"], r["section"][:28], r["starts"]))
    block("figures not announced before they appear", m["figures_unannounced"], str)
    block("figures not read after they appear", m["figures_unread"], str)
    block("tables never referenced", m["tables_unreferenced"], str)
    block("third-level headings", m["third_level_headings"], str)
    block("headings that name a role or ask a question", m["role_or_question_headings"], str)
    block("wordings the rules exclude", m["wording"],
          lambda r: "%-20s [%s] …%s…" % (r["kind"], r["section"][:24], r["context"]))
    block("sentences of six words or fewer (read each: is it a verdict?)", m["short_sentences"],
          lambda r: "[%s] %s" % (r["section"][:28], r["sentence"]))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    for path in args:
        m = measure(path)
        if "--json" in sys.argv:
            sys.stdout.write(json.dumps(m, ensure_ascii=False, indent=1) + "\n")
        else:
            report(m)
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
