#!/usr/bin/env python3
"""Regenerate the exam-prep website from whatever units exist on disk.

Run it after adding or changing any unit:
    python3 _shared/build_site.py
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUBJECTS = [
    ("NLP", "Natural Language Processing", "26 Dec 2026", "#38f0d8"),
    ("DRL", "Deep Reinforcement Learning", "27 Dec 2026", "#ff6ec7"),
    ("UDL", "Unsupervised Deep Learning", "2 Jan 2027",  "#9b8cff"),
    ("ACI", "Artificial & Computational Intelligence", "3 Jan 2027", "#ffb454"),
    ("ML",  "Machine Learning", "self-paced review", "#7ee787"),
]

PACK_BLURB = {
    None: ("Consolidated past-paper revision pack",
           "Past papers merged into one worked paper &mdash; answers, diagrams, "
           "formula sheet. Answers hidden until you click."),
    "NLP": ("Consolidated past-paper revision pack",
            "Both midsem sets merged into one paper &mdash; worked answers, "
            "diagrams, formula sheet. Answers hidden until you click."),
    "UDL": ("Past papers, split by chapter",
            "Four past papers sorted into the eight chapters, so you can study a "
            "chapter and then do its numericals. Plus a formula sheet and the traps."),
}

# Standalone pages that sit beside a subject's units rather than inside one.
# The UDL flows page lived here while no chapter covered RealNVP; it is now
# U8's own practice.html, so this is empty. Entries render only if the file
# exists, so the mechanism stays available for the next orphan.
EXTRA_PAGES = {
    code: [("numericals-crash-course.html",
            "Numericals crash course \u2014 start here if short on time",
            "Every past-paper numerical by type: the idea in plain words, the real "
            "question solved step by step with animations, then one to solve yourself. "
            "Short theory answers at the end.")]
    for code in ("UDL", "ACI", "DRL")
}

def natkey(p):
    """A1, A2, ... A10 — not A1, A10, A2. Splits the leading code into letters+number."""
    m = re.match(r"([A-Za-z]+)(\d+)", p.name)
    return (m.group(1), int(m.group(2))) if m else (p.name, 0)

def unit_title(d: Path) -> str:
    tex = d / "companion.tex"
    if tex.exists():
        m = re.search(r"\\titlebanner\s*\n\s*\{[^}]*\}%?\s*\n\s*\{(.+?)\}%", tex.read_text(), re.S)
        if m:
            return m.group(1).strip()
    return d.name.split("-", 1)[-1].replace("-", " ").title()

def revision_pack(code):
    """A subject may carry one consolidated past-paper pack beside its units."""
    f = ROOT / code / "midsem-revision-pack.html"
    return f"{code}/midsem-revision-pack.html" if f.exists() else None

def scan():
    out = {}
    for code, _, _, _ in SUBJECTS:
        units = []
        sub = ROOT / code
        if not sub.exists():
            out[code] = units; continue
        for d in sorted((p for p in sub.iterdir() if p.is_dir()), key=natkey):
            epub = next(iter(d.glob("*.epub")), None)
            units.append({
                "dir": f"{code}/{d.name}",
                "code": d.name.split("-")[0],
                "title": unit_title(d),
                "pdf": (d / "companion.pdf").exists(),
                "epub": epub.name if epub else None,
                "lecture": (d / "lecture.html").exists(),
                "cards": (d / "flashcards.html").exists(),
                "lab": (d / "lab" / "lab.py").exists(),
                "practice": (d / "practice.html").exists(),
            })
        out[code] = units
    return out

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#070d18;color:#cfe6ff;
 font:16px/1.65 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:inherit;text-decoration:none}
.wrap{max-width:1080px;margin:0 auto;padding:40px 24px 80px}
h1{font-size:40px;line-height:1.1;margin:0 0 6px;letter-spacing:-.02em}
.sub{color:#8aa0c4;margin:0 0 34px;font-size:17px}
.bar{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 38px}
.bar a{background:#101c30;border:1px solid #1e2f4c;border-radius:999px;
 padding:7px 15px;font-size:13.5px;color:#9fb6d8}
.bar a:hover{border-color:#38f0d8;color:#cfe6ff}
.subj{margin:0 0 42px;border:1px solid #1a2840;border-radius:16px;
 background:#0b1322;overflow:hidden}
.subjhead{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;
 padding:20px 24px;border-bottom:1px solid #1a2840}
.subjhead h2{margin:0;font-size:22px}
.subjhead .full{color:#7e93b5;font-size:14px}
.pill.prac{background:#10243a;border-color:#38f0d8;color:#38f0d8;font-weight:650}
.pill.prac:hover{background:#163a52}
.pack.alt{border-left-color:#ff6b81;background:linear-gradient(90deg,#241019,#0d1626)}
.pack.alt b{color:#ff6b81}
.pack{display:block;margin:0 0 14px;padding:13px 17px;border-radius:11px;
 background:linear-gradient(90deg,#10243a,#0d1626);border:1px solid #2a4a63;
 border-left:4px solid #38f0d8;text-decoration:none}
.pack:hover{border-color:#38f0d8}
.pack b{display:block;color:#38f0d8;font-size:15px;margin-bottom:2px}
.pack span{display:block;color:#8fa3c8;font-size:13px;line-height:1.5}
.exam{margin-left:auto;font-size:13px;color:#0a0f1a;padding:4px 12px;border-radius:999px;font-weight:700}
table{width:100%;border-collapse:collapse}
td,th{padding:12px 14px;border-bottom:1px solid #16233a;text-align:left;vertical-align:middle}
th{font-size:11px;letter-spacing:.09em;text-transform:uppercase;color:#6b7f9f;font-weight:600}
tr:last-child td{border-bottom:0}
tr:hover td{background:#0e182a}
.u{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:13px;color:#8aa0c4}
.t{font-weight:600}
.links{display:flex;gap:7px;flex-wrap:wrap;justify-content:flex-end}
.pill{font-size:12px;padding:4px 11px;border-radius:7px;border:1px solid #24375a;
 background:#101c30;color:#9fb6d8;white-space:nowrap}
.pill:hover{border-color:#38f0d8;color:#fff}
.pill.na{opacity:.3;pointer-events:none}
.empty{padding:24px;color:#6b7f9f;font-size:14.5px;font-style:italic}
.foot{color:#6b7f9f;font-size:13.5px;border-top:1px solid #1a2840;padding-top:22px;margin-top:10px}
.how{background:#0b1322;border:1px solid #1a2840;border-radius:16px;padding:22px 24px;margin:0 0 38px}
.how h3{margin:0 0 12px;font-size:16px}
.how ol{margin:0;padding-left:20px;color:#9fb6d8;font-size:14.5px}
.how li{margin:5px 0}
.how b{color:#cfe6ff}
"""

def page(title, body):
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>{CSS}</style>
</head><body><div class="wrap">{body}</div></body></html>"""

def links_for(u, prefix=""):
    p = prefix + u["dir"] + "/"
    def pill(ok, href, label):
        return (f'<a class="pill" href="{p}{href}">{label}</a>' if ok
                else f'<span class="pill na">{label}</span>')
    return ('<div class="links">'
            + pill(u["lecture"], "lecture.html", "Interactive")
            + pill(u["pdf"], "companion.pdf", "PDF")
            + pill(bool(u["epub"]), u["epub"] or "", "EPUB")
            + pill(u["cards"], "flashcards.html", "Cards")
            + pill(u["lab"], "lab/lab.py", "Lab")
            + (f'<a class="pill prac" href="{p}practice.html">Practice</a>'
               if u.get("practice") else '')
            + '</div>')

def build():
    data = scan()
    total = sum(len(v) for v in data.values())

    nsub = len([k for k, v in data.items() if v])
    words = {1: "One", 2: "Two", 3: "Three", 4: "Four",
             5: "Five", 6: "Six", 7: "Seven", 8: "Eight"}
    sword = words.get(nsub, str(nsub))

    body = ['<h1>Exam Prep</h1>',
            f'<p class="sub">{sword} subject{"s" if nsub!=1 else ""} &middot; '
            f'{total} study unit{"s" if total!=1 else ""} built &middot; '
            'companion PDF, Kindle EPUB, interactive lecture, flashcards and a guided coding lab for each.</p>',
            '<div class="bar">'
            '<a href="STUDY-MAP.md">Study map</a>'
            '<a href="GEMINI-PROMPT.md">Gemini planning prompt</a>'
            '</div>',
            '<div class="how"><h3>How one unit works &mdash; about 2 to 2.5 hours, splittable across the day</h3><ol>'
            '<li><b>Read</b> (60&ndash;90 min) &mdash; the companion PDF, or the EPUB on the Kindle. It replaces the slides.</li>'
            '<li><b>Play</b> (20&ndash;30 min) &mdash; the interactive lecture. Drag every control.</li>'
            '<li><b>Build</b> (30&ndash;45 min) &mdash; the guided lab. Fill the TODOs; it self-checks.</li>'
            '<li><b>Recall</b> (10 min) &mdash; the flashcards, the same evening and again two days later.</li>'
            '</ol></div>']

    for code, full, exam, colour in SUBJECTS:
        units = data[code]
        body.append(f'<div class="subj"><div class="subjhead">'
                    f'<h2>{code}</h2><span class="full">{full}</span>'
                    f'<span class="exam" style="background:{colour}">'
                    f'{exam if exam.startswith("self") else "exam " + exam}</span></div>')
        pack = revision_pack(code)
        if pack:
            body.append(
                f'<a class="pack" href="{pack}">'
                f'<b>{PACK_BLURB.get(code, PACK_BLURB[None])[0]}</b>'
                f'<span>{PACK_BLURB.get(code, PACK_BLURB[None])[1]}</span></a>')
        for extra, label, blurb in EXTRA_PAGES.get(code, []):
            if (ROOT / code / extra).exists():
                body.append(f'<a class="pack alt" href="{code}/{extra}">'
                            f'<b>{label}</b><span>{blurb}</span></a>')
        if not units:
            body.append('<div class="empty">Not built yet &mdash; units are produced in exam order.</div></div>')
            continue
        rows = "".join(
            f'<tr><td class="u">{u["code"]}</td><td class="t">{u["title"]}</td>'
            f'<td>{links_for(u)}</td></tr>' for u in units)
        body.append('<table><thead><tr><th>Unit</th><th>Title</th><th></th></tr></thead>'
                    f'<tbody>{rows}</tbody></table></div>')

    body.append('<div class="foot">Serve this folder to open the interactive pages: '
                '<code>python3 -m http.server 8731</code> from <code>_exam-prep/</code>, '
                'then visit <code>http://127.0.0.1:8731/</code>. '
                'The PDFs, EPUBs and labs work straight from the file system.</div>')

    (ROOT / "index.html").write_text(page("Exam Prep — NLP, DRL, UDL, ACI, ML", "\n".join(body)))
    print(f"index.html written — {total} units")
    for code, units in data.items():
        print(f"  {code}: {len(units)}")

if __name__ == "__main__":
    build()
