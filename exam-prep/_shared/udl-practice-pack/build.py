#!/usr/bin/env python3
"""Rebuild the nine UDL past-paper practice pages.

    python3 -I _shared/udl-practice-pack/build.py

Each page is head() + sidebar() + chapnav() + the chapter module's BODY + TAIL.
Edit the c_*.py modules or shared.py and re-run; the pages are generated, so
never hand-edit the HTML in UDL/ -- a rebuild would silently throw it away.
(That has happened: a fix applied only to the generated HTML was reverted by
the next rebuild.)
"""
import importlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
UDL = HERE.parent.parent / "UDL"

import shared  # noqa: E402

JOBS = [
    # module,    nav key, depth, back href,                      back text,         output
    ("c_hub",   "hub", 0, "../index.html",                "Exam prep home", "midsem-revision-pack.html"),
    ("c_u1",    "U1",  1, "../midsem-revision-pack.html", "All chapters",   "U1-map-of-unsupervised-deep-learning/practice.html"),
    ("c_u2",    "U2",  1, "../midsem-revision-pack.html", "All chapters",   "U2-principal-component-analysis/practice.html"),
    ("c_u3",    "U3",  1, "../midsem-revision-pack.html", "All chapters",   "U3-kernel-pca-ica-and-cca/practice.html"),
    ("c_u4",    "U4",  1, "../midsem-revision-pack.html", "All chapters",   "U4-autoencoders/practice.html"),
    ("c_u5",    "U5",  1, "../midsem-revision-pack.html", "All chapters",   "U5-sparse-autoencoders/practice.html"),
    ("c_u6",    "U6",  1, "../midsem-revision-pack.html", "All chapters",   "U6-likelihood-and-autoregressive/practice.html"),
    ("c_u7",    "U7",  1, "../midsem-revision-pack.html", "All chapters",   "U7-masking-autoregressive/practice.html"),
    ("c_flows", "U8",  1, "../midsem-revision-pack.html", "All chapters",   "U8-normalizing-flows/practice.html"),
]


def render(mod, active, depth, back_href, back_text):
    m = importlib.import_module(mod)
    return (shared.head(m.TITLE)
            + shared.sidebar(m.NAV, back_href, back_text)
            + shared.chapnav(active, depth)
            + m.BODY
            + shared.TAIL)


def main():
    for mod, active, depth, bh, bt, out in JOBS:
        html = render(mod, active, depth, bh, bt)
        p = UDL / out
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(html)
        print(f"  {len(html):7,}  UDL/{out}")
    print(f"{len(JOBS)} pages written")


if __name__ == "__main__":
    main()
