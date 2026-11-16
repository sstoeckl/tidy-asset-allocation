"""Check that everything a rebuilt chapter leaves out is on the parked list.

A chapter rebuilt in the step form keeps the core and leaves the rest out.
What is left out is recorded in PARKED.md, so that it can be put back later
and in the right place. This script is the mechanical floor under that list.

For chapter NN it compares the chapter as it stood at the baseline commit
(named in the head of PARKED.md) with the rebuilt file: pilot/NN-*.qmd while
the pilot stands beside the book, chapters/NN-*.qmd afterwards. Every figure,
table and equation label, every citation and every callout title that the
baseline has and the rebuilt file has not must be named, in backticks, in
that chapter's block of PARKED.md. Chunk labels, headings and function calls
are listed for the person who fills the list, and are not enforced.

    python tools/parked-check.py             # every chapter that has a block
    python tools/parked-check.py 09          # one chapter
    python tools/parked-check.py 09 --list   # what the rebuild left out, in full

Exit status 1 if an enforced item is on no line of the list. Prose, that is an
argument or a number without a label, is not seen by this script: it has to be
read.
"""

import glob
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARKED = os.path.join(ROOT, "PARKED.md")

FENCE = re.compile(r"^\s*```")
CHUNK_OPEN = re.compile(r"^\s*```\{(r|python)\b")
XREF = re.compile(r"(?:fig|tbl|eq)-\d\d-[\w-]+")
CHUNK_LABEL = re.compile(r"^#\|\s*label:\s*(\S+)")
DIV_LABEL = re.compile(r"\{#((?:fig|tbl|eq)-[\w-]+)")
CITE = re.compile(r"(?<![\w`@])@([A-Za-z][\w:-]*\w)")
CALLOUT = re.compile(r"^:::+\s*\{\.callout-(\w+)(.*)\}")
TITLE = re.compile(r'title="([^"]+)"')
HEADING = re.compile(r"^(#{2,4})\s+(.*?)\s*(\{[^}]*\})?\s*$")
CALL = re.compile(r"(?<![\w.$@])([A-Za-z][\w.]*(?:::[A-Za-z][\w.]*)?)\(")


def baseline():
    with open(PARKED, encoding="utf-8") as fh:
        m = re.search(r"Baseline:\s*`([0-9a-f]{7,40})`", fh.read())
    if not m:
        sys.exit("PARKED.md names no baseline commit")
    return m.group(1)


def old_source(num, sha):
    names = subprocess.run(
        ["git", "ls-tree", "--name-only", sha, "chapters/"],
        cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    hits = [n for n in names if os.path.basename(n).startswith(num + "-")
            and n.endswith(".qmd")]
    if len(hits) != 1:
        sys.exit(f"chapter {num}: {len(hits)} files at {sha}")
    text = subprocess.run(["git", "show", f"{sha}:{hits[0]}"], cwd=ROOT,
                          capture_output=True, check=True).stdout
    return hits[0], text.decode("utf-8")


def new_source(num):
    for folder in ("pilot", "chapters"):
        hits = [p for p in glob.glob(os.path.join(ROOT, folder, num + "-*.qmd"))]
        if hits:
            with open(hits[0], encoding="utf-8") as fh:
                return os.path.relpath(hits[0], ROOT).replace(os.sep, "/"), fh.read()
    sys.exit(f"chapter {num}: no rebuilt file")


def inventory(text):
    """What a chapter source holds, by kind."""
    inv = {k: set() for k in
           ("labels", "citations", "callouts", "chunks", "headings", "calls")}
    in_code = in_chunk = False
    pending = None            # a callout waiting for its heading as title
    for line in text.splitlines():
        if FENCE.match(line):
            if in_code:
                in_code = in_chunk = False
            else:
                in_code, in_chunk = True, bool(CHUNK_OPEN.match(line))
            continue
        if in_code:
            m = CHUNK_LABEL.match(line)
            if m:
                (inv["labels"] if XREF.fullmatch(m.group(1)) else
                 inv["chunks"]).add(m.group(1))
            elif in_chunk and not line.lstrip().startswith("#"):
                inv["calls"].update(CALL.findall(line))
            continue
        inv["labels"].update(DIV_LABEL.findall(line))
        m = CALLOUT.match(line)
        if m:
            t = TITLE.search(m.group(2))
            if t:
                inv["callouts"].add(t.group(1))
            else:
                pending = True
            continue
        m = HEADING.match(line)
        if m:
            if pending:
                inv["callouts"].add(m.group(2))
                pending = None
            else:
                inv["headings"].add(m.group(2))
            continue
        if line.strip() and pending:
            pending = None
        for key in CITE.findall(re.sub(r"`[^`]*`", "", line)):
            if not re.match(r"(sec|fig|tbl|eq)-", key):
                inv["citations"].add("@" + key)
    return inv


def block(num):
    """The backticked tokens of one chapter's block in PARKED.md."""
    with open(PARKED, encoding="utf-8") as fh:
        text = fh.read()
    m = re.search(rf"^## Chapter {int(num)}\b.*?(?=^## |\Z)", text, re.S | re.M)
    if not m:
        return None
    return set(re.findall(r"`([^`]+)`", m.group(0)))


def chapters_with_blocks():
    with open(PARKED, encoding="utf-8") as fh:
        return [f"{int(n):02d}" for n in
                re.findall(r"^## Chapter (\d+)\b", fh.read(), re.M)]


def check(num, sha, listing):
    old_name, old = old_source(num, sha)
    new_name, new = new_source(num)
    a, b = inventory(old), inventory(new)
    named = block(num)
    if named is None:
        print(f"chapter {num}: no block in PARKED.md")
        return 1
    missing = 0
    print(f"chapter {num}: {old_name} at {sha} against {new_name}")
    for kind in ("labels", "citations", "callouts"):
        gone = sorted(a[kind] - b[kind])
        open_ = [g for g in gone if g not in named]
        missing += len(open_)
        print(f"  {kind}: {len(gone)} left out, {len(open_)} not on the list")
        for g in (gone if listing else open_):
            print(f"    {'  ' if g in named else '! '}{g}")
    if listing:
        for kind in ("chunks", "headings", "calls"):
            gone = sorted(a[kind] - b[kind])
            print(f"  {kind} (not enforced): {len(gone)} left out")
            for g in gone:
                print(f"      {g}")
    return missing


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    listing = "--list" in sys.argv
    sha = baseline()
    nums = [f"{int(x):02d}" for x in args] or chapters_with_blocks()
    missing = sum(check(n, sha, listing) for n in nums)
    if missing:
        print(f"\n{missing} item(s) left out and not on the parked list")
        sys.exit(1)
    print("\nevery label, citation and callout left out is on the parked list")


if __name__ == "__main__":
    main()
