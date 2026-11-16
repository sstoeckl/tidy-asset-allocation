"""Assemble the story files into one page for reading and commenting,
published as a Claude Artifact like the outline and the pilot.

    python tools/build-story.py          # writes story/index.html

The page holds story/BOOK.md (stage 1), every chapter file story/NN-slug.md
(stages 2 and 3), the parked list PARKED.md, and story/README.md (the
method). It converts the Markdown with Quarto's pandoc and adds nothing: a
line on the page is a line in a file.
"""
import glob, html, io, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "story")
PAGE = os.path.join(DIR, "index.html")
QUARTO = r"C:\R\RStudio\resources\app\bin\quarto\bin\quarto.exe"


def read(path):
    return io.open(path, encoding="utf-8").read()


def pandoc(text):
    out = subprocess.run([QUARTO, "pandoc", "-f", "gfm", "-t", "html", "--wrap=none",
                          "--no-highlight"], input=text.encode("utf-8"), capture_output=True)
    if out.returncode != 0:
        sys.exit("pandoc failed: %s" % out.stderr.decode("utf-8", "replace")[:400])
    return out.stdout.decode("utf-8")


def fragment(path, prefix):
    """One file as HTML: title taken off, headings shifted down, ids prefixed."""
    text = read(path)
    m = re.match(r"#\s+(.*)\n", text)
    title = m.group(1).strip() if m else os.path.basename(path)
    frag = pandoc(text[m.end():] if m else text)
    frag = re.sub(r"<(/?)h3\b", r"<\1h4", frag)
    frag = re.sub(r"<(/?)h2\b", r"<\1h3", frag)
    frag = re.sub(r'\bid="([^"]+)"', lambda k: 'id="%s-%s"' % (prefix, k.group(1)), frag)
    frag = re.sub(r"<table>", '<div class="tw"><table>', frag).replace("</table>", "</table></div>")
    # the kind of a paragraph line, set off from the line itself
    frag = re.sub(r"<li>(?:<p>)?<em>([a-z ]+)</em>((?:,? ?<code>[^<]+</code>|, <em>[a-z]+</em>)*) · ",
                  lambda k: '<li><span class="kind">%s</span>%s ' % (k.group(1), k.group(2).replace("<em>", '<span class="kind">').replace("</em>", "</span>")),
                  frag)
    frag = re.sub(r"<p><strong>Parked:</strong>", '<p class="parked"><strong>Parked</strong>', frag)
    sections = re.findall(r'<h3 id="([^"]+)">(.*?)</h3>', frag)
    return title, frag, [(sid, re.sub(r"<[^>]+>", "", t)) for sid, t in sections]


CSS = r"""
:root {
  --bg: #FFFFFF; --surface: #F6F8FA; --fg: #212529; --muted: #6C757D; --rule: #DEE2E6;
  --accent: #2E77A6; --accent-soft: #EAF2F8; --accent-deep: #1B4F6F;
  --warn: #8A5A00; --warn-soft: #FBF3DC;
  --font: "Source Sans 3", "Source Sans Pro", -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --mono: "IBM Plex Mono", SFMono-Regular, Menlo, Consolas, monospace;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #15191E; --surface: #1C2229; --fg: #E6E9ED; --muted: #9AA4AE; --rule: #2E3741;
  --accent: #6FB1DC; --accent-soft: #1E3346; --accent-deep: #BFE0F5;
  --warn: #E2B64A; --warn-soft: #3A3119; color-scheme: dark } }
:root[data-theme="dark"] {
  --bg: #15191E; --surface: #1C2229; --fg: #E6E9ED; --muted: #9AA4AE; --rule: #2E3741;
  --accent: #6FB1DC; --accent-soft: #1E3346; --accent-deep: #BFE0F5;
  --warn: #E2B64A; --warn-soft: #3A3119; color-scheme: dark }
body { background: var(--bg); color: var(--fg); font-family: var(--font); font-size: 16px; line-height: 1.5; }
.wrap { max-width: 900px; margin: 0 auto; padding-block: 28px 80px;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
header h1 { font-size: 1.7rem; font-weight: 700; margin: 0 0 4px; text-wrap: balance; }
header h1::before { content: ""; display: block; width: 56px; height: 5px; background: var(--accent); margin-bottom: 14px; }
header p { color: var(--muted); margin: 0 0 14px; max-width: 68ch; }
nav.jump { display: flex; flex-wrap: wrap; gap: 6px 8px; padding: 10px 0 14px; border-bottom: 1px solid var(--rule); }
nav.jump a { text-decoration: none; color: var(--accent-deep); background: var(--accent-soft); padding: 4px 10px; border-radius: 4px; font-size: .93rem; }
nav.jump a:hover { text-decoration: underline; }
article { padding-top: 34px; }
article > h2 { font-size: 1.45rem; margin: 0 0 2px; padding-top: 14px; border-top: 3px solid var(--accent); text-wrap: balance; }
article .file { font-family: var(--mono); font-size: .8rem; color: var(--muted); margin: 0 0 10px; }
h3 { font-size: 1.12rem; margin: 30px 0 8px; color: var(--accent-deep); }
h4 { font-size: 1rem; margin: 24px 0 6px; padding-top: 10px; border-top: 1px solid var(--rule); }
p { margin: 0 0 10px; max-width: 72ch; }
a { color: var(--accent); }
code { font-family: var(--mono); font-size: .84em; background: var(--surface); padding: 1px 4px; border-radius: 3px; overflow-wrap: anywhere; }
pre { background: var(--surface); padding: 10px 12px; border-radius: 4px; overflow-x: auto; }
pre code { background: none; padding: 0; }
ol, ul { margin: 0 0 12px; padding-left: 1.5em; }
li { margin: 0 0 6px; max-width: 74ch; }
li > p { margin: 0; }
.kind { display: inline-block; font-size: .72rem; letter-spacing: .04em; text-transform: uppercase; font-weight: 600;
  color: var(--accent-deep); background: var(--accent-soft); border-radius: 3px; padding: 0 6px; margin-right: 6px; line-height: 1.6; }
li > code:first-of-type { margin-right: 4px; }
p.parked { background: var(--warn-soft); border-left: 3px solid var(--warn); padding: 6px 10px; font-size: .92rem; border-radius: 0 4px 4px 0; }
p.parked strong { color: var(--warn); text-transform: uppercase; font-size: .72rem; letter-spacing: .04em; margin-right: 6px; }
.tw { overflow-x: auto; margin: 0 0 14px; }
table { border-collapse: collapse; width: 100%; font-size: .9rem; }
th, td { text-align: left; vertical-align: top; padding: 6px 10px 6px 0; border-bottom: 1px solid var(--rule); }
th { font-weight: 600; color: var(--muted); font-size: .78rem; text-transform: uppercase; letter-spacing: .04em; border-bottom: 2px solid var(--rule); white-space: nowrap; }
thead tr:has(th:empty:only-child), thead:has(th:empty):not(:has(th:not(:empty))) { display: none; }
td:first-child { white-space: nowrap; font-weight: 600; }
td strong:only-child { color: var(--accent-deep); }
@media (max-width: 560px) { td:first-child { white-space: normal; } table { min-width: 520px; } }
"""


def main():
    parts = [("book", os.path.join(DIR, "BOOK.md"), "Stage 1")]
    for path in sorted(glob.glob(os.path.join(DIR, "[0-9][0-9]-*.md"))):
        parts.append(("c" + os.path.basename(path)[:2], path, "Stages 2 and 3"))
    parts.append(("parked", os.path.join(ROOT, "PARKED.md"), "Left out of the rebuilt chapters, with the place each piece could return to"))
    parts.append(("method", os.path.join(DIR, "README.md"), "How the story files work"))

    nav, body = [], []
    for prefix, path, kicker in parts:
        if not os.path.exists(path):
            continue
        title, frag, _ = fragment(path, prefix)
        nav.append('<a href="#%s">%s</a>' % (prefix, html.escape(title.split(" · ")[0])))
        body.append('<article id="%s"><h2>%s</h2><p class="file">%s · %s</p>%s</article>' % (
            prefix, html.escape(title), html.escape(os.path.relpath(path, ROOT).replace(os.sep, "/")),
            html.escape(kicker), frag))

    page = (
        '<title>Tidy Asset Allocation Story</title>\n'
        '<meta name="claude:viewport-fit-sides" content="cover">\n'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&family=IBM+Plex+Mono:wght@400&display=swap">\n'
        '<style>%s</style>\n'
        '<div class="wrap">\n<header><h1>Tidy Asset Allocation in R: the story, top down</h1>'
        '<p>The book, then each chapter, then one line per paragraph. No prose is written before the lines above it are approved. '
        'Everything here is a proposal. Select any line to comment on it.</p>'
        '<nav class="jump">%s</nav></header>\n%s\n</div>\n'
    ) % (CSS, "".join(nav), "\n".join(body))
    io.open(PAGE, "w", encoding="utf-8", newline="\n").write(page)
    print("story page: %d parts, %.0f KB -> %s" % (len(body), len(page.encode("utf-8")) / 1e3, PAGE))


if __name__ == "__main__":
    main()
