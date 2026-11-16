"""Assemble the pilot chapters into one page for reading and commenting,
published as a Claude Artifact like the reverse outline and the assessment.

    python tools/build-pilot.py          # writes pilot/index.html

The page holds the notes (pilot/NOTES.md), then every rendered pilot chapter
(pilot/NN-slug.html, the standalone Quarto output). Of a chapter it keeps the
main content only and styles Quarto's own markup, so the text, the numbers,
the figures and the cross-references are exactly what Quarto rendered.

Two markers in NOTES.md are replaced by measurements taken here, with
tools/pilot-check.py, on the pilot page and on the same chapter in the last
book render:

    <!-- measure:09 -->     today against pilot, the form in numbers
    <!-- sections:09 -->    the two section sequences side by side
"""
import html, importlib.util, io, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "pilot")
PAGE = os.path.join(DIR, "index.html")
BOOK = "D:/tmp/tidyaa_book/chapters"            # the last book render (output-dir of _quarto.yml)
SITE = "https://www.tidy-pm.com/dev/chapters/"
QUARTO = r"C:\R\RStudio\resources\app\bin\quarto\bin\quarto.exe"

CHAPTERS = [
    ("09", "09-mean-variance", "Chapter 9 · Mean-Variance Optimization"),
    ("14", "14-risk-based-allocation", "Chapter 14 · Risk-Based Allocation"),
]

_spec = importlib.util.spec_from_file_location("pilot_check", os.path.join(ROOT, "tools", "pilot-check.py"))
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)


def read(path):
    return io.open(path, encoding="utf-8").read()


def source_words(path):
    return len(read(path).split()) if os.path.exists(path) else None


# ---- the notes ---------------------------------------------------------------

def pandoc(text):
    out = subprocess.run([QUARTO, "pandoc", "-f", "gfm+tex_math_dollars", "-t", "html",
                          "--mathml", "--wrap=none", "--no-highlight"],
                         input=text.encode("utf-8"), capture_output=True)
    if out.returncode != 0:
        sys.exit("pandoc failed: %s" % out.stderr.decode("utf-8", "replace")[:400])
    return out.stdout.decode("utf-8")


def measure_pair(num, slug):
    new_html = os.path.join(DIR, slug + ".html")
    old_html = "%s/%s.html" % (BOOK, slug)
    if not (os.path.exists(new_html) and os.path.exists(old_html)):
        return None
    old, new = check.measure(old_html), check.measure(new_html)
    old["source_words"] = source_words(os.path.join(ROOT, "chapters", slug + ".qmd"))
    new["source_words"] = source_words(os.path.join(DIR, slug + ".qmd"))
    return old, new


def measure_table(pair):
    old, new = pair

    def figs(m):
        n = len(m["figures"])
        if not n:
            return "0"
        ok = sum(1 for f in m["figures"] if f["announced"] and f["read_after"])
        return "%d, of which %d announced before and read after" % (n, ok)

    def closing(m):
        return "%d takeaways, %d exercises" % (m["takeaways"], m["exercises"])

    rows = [
        ("Words in the source, code included", lambda m: "{:,}".format(m["source_words"])),
        ("Words of running text", lambda m: "{:,}".format(m["running_words"])),
        ("Sections before the takeaways", lambda m: str(m["step_sections"])),
        ("Third-level headings", lambda m: str(len(m["third_level_headings"]))),
        ("Paragraphs of running text", lambda m: str(m["paragraphs"])),
        ("Median paragraph, words", lambda m: "%d" % m["median_paragraph"]),
        ("Longest paragraph, words", lambda m: str(m["longest_paragraph"])),
        ("Paragraphs over 120 words", lambda m: str(len(m["over_length"]))),
        ("Paragraphs with more than five numbers", lambda m: str(len(m["over_numbers"]))),
        ("Figures", figs),
        ("Tables", lambda m: str(len(m["tables"]))),
        ("Lines of visible code", lambda m: str(m["code_lines"])),
        ("Callouts", lambda m: "%d, of which %d collapsed; %s words" % (
            m["callouts"], m["callouts_collapsed"], "{:,}".format(m["callout_words"]))),
        ("Closing", closing),
    ]
    body = "".join("<tr><th scope=\"row\">%s</th><td>%s</td><td>%s</td></tr>" % (
        html.escape(label), html.escape(f(old)), html.escape(f(new))) for label, f in rows)
    return ('<div class="tablewrap"><table class="measure"><thead><tr><th></th><th>Today</th><th>Pilot</th></tr></thead>'
            '<tbody>%s</tbody></table></div>' % body)


def sections_table(pair):
    old, new = pair

    def col(m):
        items = []
        for s in m["sections"]:
            if s["title"] in ("Key Takeaways", "Exercises"):
                continue
            extra = []
            if s["figures"]:
                extra.append("%d fig." % s["figures"])
            if s["tables"]:
                extra.append("%d tab." % s["tables"])
            items.append('<li><span class="st">%s</span> <span class="sw">%s words%s</span></li>' % (
                html.escape(s["title"]), "{:,}".format(s["words"]),
                (", " + ", ".join(extra)) if extra else ""))
        subs = ""
        if m["third_level_headings"]:
            subs = '<p class="subs">with %d subsections: %s</p>' % (
                len(m["third_level_headings"]),
                html.escape(" · ".join(m["third_level_headings"])))
        return "<ol>%s</ol>%s" % ("".join(items), subs)

    return ('<div class="seq"><div><h5>Today</h5>%s</div><div><h5>Pilot</h5>%s</div></div>'
            % (col(old), col(new)))


def notes():
    path = os.path.join(DIR, "NOTES.md")
    if not os.path.exists(path):
        return "", []
    frag = pandoc(read(path))
    frag = re.sub(r"<h1[^>]*>.*?</h1>", "", frag, count=1, flags=re.S)
    for num, slug, _ in CHAPTERS:
        pair = measure_pair(num, slug)
        for marker, fn in (("measure", measure_table), ("sections", sections_table)):
            tag = "<!-- %s:%s -->" % (marker, num)
            if tag in frag:
                frag = frag.replace(tag, fn(pair) if pair else "<p><em>(not rendered yet)</em></p>")
    sections = []

    def h2(m):
        title = re.sub(r"<[^>]+>", "", m.group(2)).strip()
        sid = "notes-%d" % (len(sections) + 1)
        sections.append((sid, html.unescape(title)))
        return '<h3 id="%s">%s</h3>' % (sid, m.group(2))

    frag = re.sub(r"<h4([^>]*)>(.*?)</h4>", r"<h5>\2</h5>", frag, flags=re.S)
    frag = re.sub(r"<h3([^>]*)>(.*?)</h3>", r"<h4>\2</h4>", frag, flags=re.S)
    frag = re.sub(r"<h2([^>]*)>(.*?)</h2>", h2, frag, flags=re.S)
    frag = re.sub(r"<table>", '<div class="tablewrap"><table>', frag)
    frag = re.sub(r"</table>(?!</div>)", "</table></div>", frag)
    return frag, sections


# ---- a chapter ---------------------------------------------------------------

def chapter(num, slug):
    path = os.path.join(DIR, slug + ".html")
    if not os.path.exists(path):
        return None, []
    s = read(path)
    m = re.search(r"<main[^>]*>(.*)</main>", s, flags=re.S)
    if not m:
        sys.exit("no <main> in %s" % path)
    body = m.group(1)

    body = re.sub(r"<header id=\"title-block-header\".*?</header>", "", body, count=1, flags=re.S)
    body = re.sub(r"<script.*?</script>", "", body, flags=re.S)
    body = re.sub(r"<button[^>]*code-copy-button.*?</button>", "", body, flags=re.S)

    # The references: kept, but folded away under the chapter.
    refs = ""
    r = re.search(r"<div id=\"quarto-appendix\".*$", body, flags=re.S)
    if r:
        entries = re.findall(r"<div id=\"ref-[^\"]+\" class=\"csl-entry\".*?</div>", r.group(0), flags=re.S)
        body = body[:r.start()]
        if entries:
            refs = ('<details class="refs"><summary>References cited in this chapter (%d)</summary>'
                    '<div class="references">%s</div></details>' % (len(entries), "\n".join(entries)))
    body += refs

    # One page holds several chapters: make every id and every local link unique.
    pre = "c%s-" % num
    body = re.sub(r"\bid=\"([^\"]+)\"", lambda g: 'id="%s%s"' % (pre, g.group(1)), body)
    body = re.sub(r"\bhref=\"#([^\"]+)\"", lambda g: 'href="#%s%s"' % (pre, g.group(1)), body)
    body = re.sub(r"\baria-(describedby|controls|labelledby)=\"([^\"]+)\"",
                  lambda g: 'aria-%s="%s%s"' % (g.group(1), pre, g.group(2)), body)

    # Section numbers as in the book: 9.1, 9.2, ...
    n = str(int(num))
    body = re.sub(r"(<span class=\"header-section-number\">)([0-9.]+)(</span>)",
                  lambda g: g.group(1) + n + "." + g.group(2) + g.group(3), body)
    body = re.sub(r"(class=\"quarto-xref\">Section&nbsp;|class=\"quarto-xref\">Section )([0-9.]+)",
                  lambda g: g.group(1) + n + "." + g.group(2), body)

    sections = []

    def h2(g):
        attrs, inner = g.group(1), g.group(2)
        title = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        title = re.sub(r"^[0-9.]+\s*", "", title)
        sid = "%ss%d" % (pre, len(sections) + 1)
        sections.append((sid, title))
        return '<h3 id="%s" class="step">%s</h3>' % (sid, inner)

    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", h2, body, flags=re.S)
    return body, sections


# ---- the page ----------------------------------------------------------------

CSS = r"""
:root {
  /* A fixed left rail with the notes and the steps of each chapter; one
     reading column in the book's own face and palette. Figures are the
     book's light-ground PNGs, so they sit on a white plate in either theme. */
  --bg: #FFFFFF; --surface: #F6F8FA; --fg: #212529; --muted: #6C757D; --rule: #DEE2E6;
  --accent: #2E77A6; --accent-soft: #EAF2F8; --accent-deep: #1B4F6F;
  --warn: #9A6B00; --warn-soft: #FBF3DC; --plate: #FFFFFF;
  --tok-fn: #1F6392; --tok-str: #2C6A4C; --tok-num: #8A5A00; --tok-com: #6C757D; --tok-key: #7A3E9D; --tok-arg: #495057;
  --font: "Source Sans 3", "Source Sans Pro", -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --mono: "IBM Plex Mono", SFMono-Regular, Menlo, Consolas, monospace;
  --math: "STIX Two Math", "Cambria Math", "Latin Modern Math", "Times New Roman", serif;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #15191E; --surface: #1C2229; --fg: #E6E9ED; --muted: #9AA4AE; --rule: #2E3741;
  --accent: #6FB1DC; --accent-soft: #1E3346; --accent-deep: #BFE0F5;
  --warn: #E2B64A; --warn-soft: #3A3119; --plate: #FFFFFF;
  --tok-fn: #8CC4EA; --tok-str: #8FCBA8; --tok-num: #E2B64A; --tok-com: #8B95A0; --tok-key: #CFA6E8; --tok-arg: #C3CAD2;
  color-scheme: dark; } }
:root[data-theme="dark"] {
  --bg: #15191E; --surface: #1C2229; --fg: #E6E9ED; --muted: #9AA4AE; --rule: #2E3741;
  --accent: #6FB1DC; --accent-soft: #1E3346; --accent-deep: #BFE0F5;
  --warn: #E2B64A; --warn-soft: #3A3119; --plate: #FFFFFF;
  --tok-fn: #8CC4EA; --tok-str: #8FCBA8; --tok-num: #E2B64A; --tok-com: #8B95A0; --tok-key: #CFA6E8; --tok-arg: #C3CAD2;
  color-scheme: dark; }
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body { background: var(--bg); color: var(--fg); font-family: var(--font); font-size: 17px; line-height: 1.6; margin: 0; }
a { color: var(--accent); text-decoration: none; } a:hover { text-decoration: underline; }
code { font-family: var(--mono); font-size: 0.84em; background: var(--accent-soft); padding: 0.05em 0.3em; border-radius: 3px; }
.shell { display: grid; grid-template-columns: 280px minmax(0, 1fr); min-height: 100%; }
nav.rail { position: sticky; top: env(safe-area-inset-top, 0px); align-self: start; height: calc(100vh - env(safe-area-inset-top, 0px)); overflow-y: auto;
  border-right: 1px solid var(--rule); background: var(--surface); padding-block: 1rem;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: 12px; font-size: 0.88rem; line-height: 1.4; }
nav.rail h1 { font-size: 1rem; margin: 0 0 0.25rem; letter-spacing: -0.01em; }
nav.rail h1::before { content: ""; display: block; width: 2.4rem; height: 4px; background: var(--accent); margin-bottom: 0.5rem; }
nav.rail .sub { color: var(--muted); font-size: 0.8rem; margin: 0 0 0.8rem; }
nav.rail .doc { font-weight: 600; margin: 1rem 0 0.25rem; }
nav.rail .doc a { color: var(--fg); }
nav.rail ol, nav.rail ul { list-style: none; margin: 0; padding: 0; }
nav.rail li a { display: block; padding: 0.14rem 0.4rem; border-radius: 3px; color: var(--muted); }
nav.rail li a:hover { background: var(--accent-soft); color: var(--fg); text-decoration: none; }
nav.rail ol { counter-reset: step; }
nav.rail ol li a::before { counter-increment: step; content: counter(step) "  "; color: var(--accent); font-variant-numeric: tabular-nums; }
nav.rail ol li.plain a::before { counter-increment: none; content: ""; }
main { padding-block: 1.4rem 5rem; padding-left: 2.2rem; padding-right: max(16px, env(safe-area-inset-right, 0px)); max-width: 80ch; min-width: 0; }
article { margin: 0 0 4rem; min-width: 0; }
article > h2 { font-size: 1.9rem; letter-spacing: -0.02em; line-height: 1.15; margin: 0 0 0.3rem; padding-top: 0.9rem; position: relative; text-wrap: balance; }
article > h2::before { content: ""; position: absolute; top: 0; left: 0; width: 3.25rem; height: 4px; background: var(--accent); }
article .kicker { color: var(--muted); font-size: 0.88rem; margin: 0 0 1.5rem; }
article.chapter { border-top: 1px solid var(--rule); padding-top: 1.8rem; }
h3 { font-size: 1.32rem; margin: 2.4rem 0 0.7rem; letter-spacing: -0.01em; text-wrap: balance; scroll-margin-top: 1rem; }
h3.step .header-section-number { color: var(--accent); font-weight: 600; margin-right: 0.45rem; font-variant-numeric: tabular-nums; }
h4 { font-size: 1.06rem; margin: 1.7rem 0 0.5rem; }
h5 { font-size: 0.82rem; margin: 1.2rem 0 0.4rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }
p { margin: 0 0 0.95rem; }
ul, ol { padding-left: 1.3rem; margin: 0 0 0.95rem; }
li { margin-bottom: 0.35rem; }
blockquote { margin: 0 0 0.95rem; padding: 0.5rem 0.9rem; border-left: 3px solid var(--accent); background: var(--accent-soft); border-radius: 0 4px 4px 0; }
blockquote p:last-child { margin-bottom: 0; }

/* tables */
.tablewrap, .cell-output-display { overflow-x: auto; margin: 0 0 1.1rem; }
table { border-collapse: collapse; font-size: 0.9rem; font-variant-numeric: tabular-nums; margin: 0 auto; }
.tablewrap table { min-width: 100%; }
th, td { padding: 0.38rem 0.7rem; border-bottom: 1px solid var(--rule); text-align: left; vertical-align: top; }
thead th { border-bottom: 1.5px solid var(--fg); font-weight: 600; }
table.measure th[scope="row"] { font-weight: 400; color: var(--muted); }
table.measure td { white-space: normal; }
td[style*="text-align: right"], th[style*="text-align: right"] { text-align: right; }
td[style*="text-align: center"], th[style*="text-align: center"] { text-align: center; }
caption, .quarto-float-tbl figcaption { caption-side: top; color: var(--muted); font-size: 0.86rem; text-align: left; padding-bottom: 0.4rem; }

/* the two section sequences */
.seq { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1.5rem; margin: 0 0 1.2rem; }
.seq ol { margin: 0; padding-left: 1.2rem; font-size: 0.93rem; }
.seq .sw { color: var(--muted); font-size: 0.82rem; white-space: nowrap; }
.seq .subs { color: var(--muted); font-size: 0.82rem; margin: 0.5rem 0 0; }

/* code, as Quarto marks it up */
div.sourceCode, .cell-output pre { margin: 0 0 0.9rem; }
pre { background: var(--surface); border: 1px solid var(--rule); border-radius: 4px; padding: 0.7rem 0.9rem; overflow-x: auto;
  font-family: var(--mono); font-size: 0.8rem; line-height: 1.5; margin: 0 0 0.9rem; }
pre code { background: none; padding: 0; font-size: inherit; white-space: pre; }
pre.sourceCode a { color: inherit; text-decoration: none; }
.cell-output pre { background: none; border: 0; border-left: 3px solid var(--rule); border-radius: 0; color: var(--muted); padding: 0.2rem 0 0.2rem 0.9rem; }
code span.fu { color: var(--tok-fn); }
code span.st, code span.ss, code span.ch { color: var(--tok-str); }
code span.dv, code span.fl, code span.bn, code span.cn { color: var(--tok-num); }
code span.co { color: var(--tok-com); font-style: italic; }
code span.kw, code span.cf { color: var(--tok-key); }
code span.at { color: var(--tok-arg); }
details.code-fold > summary { color: var(--muted); font-size: 0.85rem; cursor: pointer; margin-bottom: 0.3rem; }

/* figures: light-ground PNGs on a white plate */
figure { margin: 1.2rem 0 1.3rem; }
figure img, .cell-output-display > p > img { display: block; max-width: 100%; height: auto; margin: 0 auto; background: var(--plate); border-radius: 4px; }
figcaption { color: var(--muted); font-size: 0.88rem; margin-top: 0.5rem; text-align: left; }

/* mathematics (MathML) */
math { font-family: var(--math); font-size: 1.06em; }
math[display="block"] { display: block math; width: fit-content; max-width: 100%; margin: 1.1rem auto; }
p:has(math[display="block"]) { overflow-x: auto; overflow-y: hidden; }

/* callouts, as Quarto marks them up */
.callout { border-left: 3px solid var(--accent); background: var(--accent-soft); border-radius: 0 4px 4px 0; margin: 1.1rem 0 1.2rem; }
.callout-warning, .callout-important, .callout-caution { border-left-color: var(--warn); background: var(--warn-soft); }
.callout-header { display: flex; align-items: baseline; gap: 0.5rem; padding: 0.5rem 0.9rem 0; font-weight: 600; }
.callout-header[data-bs-toggle] { cursor: pointer; padding-bottom: 0.5rem; }
.callout-header[data-bs-toggle]::after { content: "show"; margin-left: auto; font-weight: 400; font-size: 0.8rem; color: var(--muted); }
.callout-header[aria-expanded="true"]::after { content: "hide"; }
.callout-icon-container, .callout-btn-toggle, .screen-reader-only { display: none; }
.callout-title-container::before { font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.07em; margin-right: 0.55rem; color: var(--accent-deep); content: "Note"; }
.callout-warning .callout-title-container::before, .callout-important .callout-title-container::before { content: "Warning"; color: var(--warn); }
.callout-body { padding: 0.45rem 0.9rem 0.15rem; }
.callout-body > :last-child { margin-bottom: 0.6rem; }
.callout pre { background: var(--bg); }

/* references and cross-references */
details.refs { margin-top: 2.5rem; border-top: 1px solid var(--rule); padding-top: 0.8rem; }
details.refs > summary { cursor: pointer; color: var(--muted); font-size: 0.9rem; }
.references { font-size: 0.86rem; margin-top: 0.8rem; }
.csl-entry { margin: 0 0 0.5rem; padding-left: 1.4rem; text-indent: -1.4rem; overflow-wrap: anywhere; }
.meta { display: flex; flex-wrap: wrap; gap: 0.4rem 1.2rem; font-size: 0.86rem; color: var(--muted); border: 1px solid var(--rule); border-radius: 4px; padding: 0.55rem 0.8rem; margin: 0 0 1.6rem; }
.meta b { color: var(--fg); font-weight: 600; }

@media (max-width: 880px) {
  .shell { grid-template-columns: 1fr; }
  nav.rail { position: static; height: auto; border-right: 0; border-bottom: 1px solid var(--rule); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
  main { padding-left: max(16px, env(safe-area-inset-left, 0px)); }
  .seq { grid-template-columns: 1fr; }
}
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }
"""

JS = r"""
// Collapsed boxes: Quarto marks them for Bootstrap, which this page does not load.
document.querySelectorAll('.callout-header[data-bs-toggle]').forEach(function (head) {
  var body = head.nextElementSibling;
  if (!body) return;
  body.hidden = true;
  head.setAttribute('role', 'button');
  head.setAttribute('tabindex', '0');
  head.setAttribute('aria-expanded', 'false');
  function toggle() {
    body.hidden = !body.hidden;
    head.setAttribute('aria-expanded', String(!body.hidden));
  }
  head.addEventListener('click', toggle);
  head.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); }
  });
});
"""


def main():
    nav, body = [], []

    frag, sections = notes()
    if frag:
        nav.append('<p class="doc"><a href="#notes">Notes</a></p><ul>%s</ul>' % "".join(
            '<li><a href="#%s">%s</a></li>' % (sid, html.escape(t)) for sid, t in sections))
        body.append('<article class="notes" id="notes"><h2>Notes on the pilot</h2>'
                    '<p class="kicker">What was built, what to compare, and what is left to decide.</p>%s</article>' % frag)

    for num, slug, label in CHAPTERS:
        frag, sections = chapter(num, slug)
        if frag is None:
            continue
        words = source_words(os.path.join(DIR, slug + ".qmd"))
        old_words = source_words(os.path.join(ROOT, "chapters", slug + ".qmd"))
        nav.append('<p class="doc"><a href="#c%s">%s</a></p><ol>%s</ol>' % (
            num, html.escape(label),
            "".join('<li%s><a href="#%s">%s</a></li>' % (
                ' class="plain"' if t in ("Key Takeaways", "Exercises") else "", sid, html.escape(t))
                    for sid, t in sections)))
        meta = ('<div class="meta"><span><b>Pilot</b> {:,} words, code included</span>'
                '<span><b>Today</b> {:,} words · <a href="{}{}.html">the present chapter</a></span></div>'
                ).format(words or 0, old_words or 0, SITE, slug)
        body.append('<article class="chapter" id="c%s"><h2>%s</h2><p class="kicker">Pilot, in the step form.</p>%s%s</article>' % (
            num, html.escape(label.split(" · ", 1)[1]), meta, frag))

    page = (
        '<title>Tidy Asset Allocation Pilot</title>\n'
        '<meta name="claude:viewport-fit-sides" content="cover">\n'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&family=IBM+Plex+Mono:wght@400&display=swap">\n'
        '<style>%s</style>\n'
        '<div class="shell">\n<nav class="rail"><h1>Tidy Asset Allocation in R</h1>'
        '<p class="sub">Pilot of the step form, 16 November 2026 · chapters 9 and 14 rebuilt beside the present versions. Select any passage to comment on it.</p>%s</nav>\n'
        '<main>\n%s\n</main>\n</div>\n<script>%s</script>\n'
    ) % (CSS, "\n".join(nav), "\n".join(body), JS)
    io.open(PAGE, "w", encoding="utf-8", newline="\n").write(page)
    print("pilot page: %d parts, %.1f MB -> %s" % (len(body), len(page.encode("utf-8")) / 1e6, PAGE))


if __name__ == "__main__":
    main()
