#!/usr/bin/env python3
"""Catch the known LaTeX traps BEFORE a slow build. Usage: preflight.py <unit-dir>"""
import re, sys, pathlib

BOXES = "worked|exam|intuition|everyday|watchout|keytake|lab"

def check(tex: pathlib.Path):
    s = tex.read_text()
    bad = []
    # 1. a breakable tcolorbox must not open with a bare display: it kills the .aux
    #    and every \ref in the document reports as unresolved.
    for m in re.finditer(r'\\begin\{(%s)\}(?:\{[^}]*\})?\n(\\\[|\\begin\{align)' % BOXES, s):
        bad.append((s[:m.start()].count("\n") + 1,
                    "box '%s' opens with a bare display — add a lead-in sentence" % m.group(1)))
    # 2. commands pandoc silently drops
    # \titlebanner takes FOUR arguments; a bare call silently swallows the
    # text that follows it (usually the first \section) and breaks titlesec.
    # the real \begin{document} is the LAST line-anchored one (the template's
    # header comment contains an example of it).
    _starts = [m.start() for m in re.finditer(r"(?m)^\\begin\{document\}", s)]
    _doc = _starts[-1] if _starts else -1
    for m in re.finditer(r"(?<!newcommand\{)(?<!renewcommand\{)"
                         r"\\titlebanner(?!\s*[\[{])", s):
        _ls = s.rfind("\n", 0, m.start()) + 1
        if s[_ls:m.start()].lstrip().startswith("%"):
            continue                      # a comment, not a call
        if _doc != -1 and m.start() > _doc:
            bad.append((s[:m.start()].count("\n") + 1,
                        "bare \\titlebanner: it takes 4 arguments and will "
                        "swallow the following text"))
    for env in ("vocab", "titlebanner", "housefig"):
        for m in re.finditer(r"\\begin\{%s\}" % env, s):
            bad.append((s[:m.start()].count("\n") + 1,
                        "\\%s is an inline COMMAND, not an environment" % env))
    for cmd in (r"\\ttfamily", r"\\addlinespace", r"\\textsubscript", r"\\textsuperscript", r"\\setcounter"):
        for m in re.finditer(cmd, s):
            bad.append((s[:m.start()].count("\n") + 1,
                        "%s is dropped by pandoc in the EPUB" % cmd.replace("\\\\", "\\")))
    # 3. tables wider than 4 columns get stacked in the EPUB
    for m in re.finditer(r'\\begin\{tabular\}\{@?\{?\}?([^}]*)\}', s):
        spec = re.sub(r'[^lcrp]', ' ', m.group(1))
        n = len(spec.split())
        if n > 4:
            bad.append((s[:m.start()].count("\n") + 1,
                        "tabular has %d columns (max 4 before the EPUB stacks it)" % n))
    return bad

if __name__ == "__main__":
    tex = pathlib.Path(sys.argv[1]) / "companion.tex"
    issues = check(tex)
    if not issues:
        print("[ ok ] preflight clean")
        sys.exit(0)
    for line, msg in issues:
        print(f"[warn] {tex.name}:{line}: {msg}")
    sys.exit(1)
