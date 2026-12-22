#!/usr/bin/env python3
"""Scaffold a unit folder: preamble-filled companion.tex, figure header, dirs.

    python3 _shared/new_unit.py NLP N2 word-meaning-sparse-vectors "2" "Word Meaning and Sparse Vectors"
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = pathlib.Path.home() / ".claude/skills/make-lecture-kit-detailed"

COURSE_NAME = {"NLP": "NLP Companion", "DRL": "DRL Companion",
               "UDL": "UDL Companion", "ACI": "ACI Companion",
               "ML": "ML Companion"}

FIG_HDR = '''import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "%s/_shared")
from figstyle import use_house_style, PALETTE  # noqa: E402
import numpy as np                             # noqa: E402
import matplotlib.pyplot as plt                # noqa: E402
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon  # noqa: E402
use_house_style()
def save(fig, name):
    out = os.path.join(_HERE, name); fig.savefig(out); plt.close(fig); print("wrote", out)
def rbox(ax, x, y, w, h, t, c, fs=11, fc="white", bold=True):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                                fc=fc, ec=c, lw=1.8, zorder=2))
    ax.text(x + w/2, y + h/2, t, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", color=c, zorder=3)
def arrow(ax, p0, p1, c, lw=1.8, style="-|>"):
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle=style, color=c, lw=lw, mutation_scale=16), zorder=1)
''' % ROOT

def main():
    subj, code, slug, session, title = sys.argv[1:6]
    d = ROOT / subj / f"{code}-{slug}"
    (d / "figures").mkdir(parents=True, exist_ok=True)
    (d / "lab").mkdir(exist_ok=True)
    (d / "figures" / "_hdr.py").write_text(FIG_HDR)

    tpl = (SKILL / "templates/companion.tex").read_text().split("\n")
    i = next(k for k, l in enumerate(tpl) if l.strip() == "\\begin{document}")
    pre = "\n".join(tpl[:i])
    pre = pre.replace("\\newcommand{\\CourseShort}{{{COURSE_SHORT}}}",
                      "\\newcommand{\\CourseShort}{%s}" % COURSE_NAME[subj])
    pre = pre.replace("\\newcommand{\\SessionNo}{{{SESSION}}}",
                      "\\newcommand{\\SessionNo}{%s}" % session)
    pre = pre.replace("\\newcommand{\\LectureTitle}{{{LECTURE_TITLE}}}",
                      "\\newcommand{\\LectureTitle}{%s}" % title)
    pre += (ROOT / "_shared/preamble_extra.tex").read_text()
    (d / "companion.tex").write_text(pre + "\n\\begin{document}\n")
    print(d)

if __name__ == "__main__":
    main()
