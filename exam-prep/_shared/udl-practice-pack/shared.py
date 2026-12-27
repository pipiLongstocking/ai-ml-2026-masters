CSS = r'''
<style>
:root{--bg:#070d18;--panel:#0d1626;--panel2:#111c30;--line:#22304d;--ink:#dce9ff;
 --dim:#8fa3c8;--mint:#38f0d8;--amb:#ffb454;--pink:#ff6b81;--grn:#62e88a;
 --vio:#b088ff;--blu:#6aa6ff}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
 font:16px/1.65 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.shell{display:grid;grid-template-columns:262px 1fr;gap:30px;max-width:1240px;
 margin:0 auto;padding:30px 26px 90px}
.side{position:sticky;top:22px;align-self:start;background:var(--panel);
 border:1px solid var(--line);border-radius:14px;padding:18px 16px;max-height:92vh;overflow:auto}
.side h4{margin:14px 0 7px;font-size:11px;letter-spacing:.11em;text-transform:uppercase;color:var(--dim)}
.side h4:first-child{margin-top:0}
.side a{display:block;color:var(--ink);text-decoration:none;padding:5px 9px;border-radius:7px;
 font-size:13.5px;line-height:1.4}
.side a:hover{background:var(--panel2);color:var(--mint)}
.side a .mk{float:right;color:var(--dim);font-size:11.5px}
.side .back{color:var(--mint);font-size:12.5px;margin-bottom:10px;padding-left:9px}
main{min-width:0}
h1{font-size:30px;line-height:1.25;margin:0 0 8px}
h2{font-size:22px;margin:40px 0 14px;padding-top:16px;border-top:1px solid var(--line)}
h3{font-size:17.5px;margin:26px 0 10px;color:var(--mint)}
h4{font-size:15.5px;margin:20px 0 8px;color:var(--amb)}
p{margin:11px 0}
.lede{font-size:17px;color:var(--dim);margin-bottom:22px}
.src{font-size:12.5px;color:var(--dim);font-style:italic;margin:-4px 0 16px}
code{background:var(--panel2);padding:1px 5px;border-radius:4px;font-size:.9em}
.box{background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--line);
 border-radius:11px;padding:15px 19px;margin:17px 0}
.box .tag{display:block;font-size:11px;letter-spacing:.1em;text-transform:uppercase;
 font-weight:700;margin-bottom:7px}
.refresh{border-left-color:var(--blu)}.refresh .tag{color:var(--blu)}
.trap{border-left-color:var(--pink)}.trap .tag{color:var(--pink)}
.key{border-left-color:var(--grn)}.key .tag{color:var(--grn)}
.pat{border-left-color:var(--vio)}.pat .tag{color:var(--vio)}
.q{border-left-color:var(--amb);background:var(--panel2)}.q .tag{color:var(--amb)}
.qhead{display:flex;align-items:center;gap:13px;margin:42px 0 4px;padding-top:18px;
 border-top:1px solid var(--line);flex-wrap:wrap}
.qhead .num{background:var(--mint);color:#06121f;font-weight:800;border-radius:7px;
 padding:3px 10px;font-size:13.5px}
.qhead .marks{margin-left:auto;color:var(--dim);font-size:13px;white-space:nowrap}
details.ans{background:var(--panel);border:1px solid var(--line);border-radius:11px;margin:17px 0}
details.ans>summary{cursor:pointer;padding:13px 19px;font-weight:650;color:var(--mint);
 list-style:none;user-select:none}
details.ans>summary::-webkit-details-marker{display:none}
details.ans>summary::before{content:"\25B8  ";color:var(--dim)}
details.ans[open]>summary::before{content:"\25BE  "}
details.ans>summary:hover{color:#8ff7e8}
.ansbody{padding:2px 19px 17px;border-top:1px solid var(--line)}
.calc{background:#060b14;border:1px solid var(--line);border-radius:9px;padding:13px 16px;
 margin:13px 0;font:13.2px/1.75 ui-monospace,SFMono-Regular,Menlo,monospace;
 white-space:pre;overflow-x:auto;color:#c7dbff}
.calc b{color:var(--mint)}.calc .z{color:var(--pink)}.calc .c{color:var(--dim)}
table{border-collapse:collapse;width:100%;margin:15px 0;font-size:14px}
th,td{border:1px solid var(--line);padding:7px 11px;text-align:left}
th{background:var(--panel2);color:var(--mint);font-size:12.5px;letter-spacing:.03em}
td.u{font-family:ui-monospace,monospace;color:var(--amb);white-space:nowrap}
tr.hi td{background:#10251d}tr.dead td{color:#5b6b86}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:15px}
@media(max-width:900px){.shell{grid-template-columns:1fr}.side{position:static;max-height:none}
 .grid2{grid-template-columns:1fr}}
svg{display:block;margin:17px auto;max-width:100%;height:auto}
.chapnav{display:flex;gap:10px;flex-wrap:wrap;margin:22px 0 6px}
.chapnav a{background:var(--panel2);border:1px solid var(--line);border-radius:9px;
 padding:8px 13px;color:var(--ink);text-decoration:none;font-size:13.5px}
.chapnav a:hover{border-color:var(--mint);color:var(--mint)}
.chapnav a.on{background:#10243a;border-color:var(--mint);color:var(--mint)}
@media print{
 .side,.floatbar,.chapnav{display:none !important}
 .shell{grid-template-columns:1fr;max-width:100%}
 body{background:#fff;color:#111}.box,.calc,details.ans{background:#fafafa;border-color:#bbb}
 details.ans>summary{color:#060}details.ans>.ansbody{display:block !important}
 h2{border-color:#bbb}th{background:#eee;color:#111}.calc{color:#111}
 .qhead,.box,details.ans,svg{break-inside:avoid;page-break-inside:avoid}
}
/* ---- staged answer reveal -------------------------------------------
   A worked answer is a process, so the steps arrive in the order you
   would write them on paper. The .staged class is added by JS on open:
   with JS off, or before any click, the answer is simply all there.
   Motion may sequence an answer; it must never be the only way to read
   one -- hence the print and reduced-motion overrides below. */
.ansbody.staged > *{animation:ansIn .40s cubic-bezier(.22,.9,.3,1) backwards;
  /* backwards, NOT both: `both` holds the final keyframe, so a staged
     answer whose animation never ran would sit at opacity 0 and be
     unreadable. With backwards the hidden state applies only during
     the delay, and the element always ENDS at its natural style. */
  animation-delay:calc(var(--i,0) * 70ms)}
@keyframes ansIn{from{opacity:0;transform:translateY(7px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.ansbody.staged > *{animation:none}}
@media print{.ansbody.staged > *{animation:none!important;opacity:1!important;
  transform:none!important}}
</style>
'''

MATHJAX = r'''
<script>window.MathJax={tex:{inlineMath:[['\\(','\\)']],displayMath:[['$$','$$']]},
 svg:{fontCache:'global'},options:{renderActions:{addMenu:[]}}};</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js" async></script>'''

TAIL = r'''
</main></div>
<script>
(function(){
  const bar=document.createElement('div'); bar.className='floatbar';
  bar.style.cssText='position:fixed;right:16px;bottom:16px;display:flex;gap:8px;z-index:50';
  function mk(t,fn){const b=document.createElement('button');b.textContent=t;
    b.style.cssText='background:#111c30;color:#38f0d8;border:1px solid #22304d;'+
    'border-radius:9px;padding:8px 13px;font:13px system-ui;cursor:pointer';
    b.onclick=fn;bar.appendChild(b);}
  mk('Expand all',()=>document.querySelectorAll('details.ans').forEach(d=>d.open=true));
  mk('Collapse all',()=>document.querySelectorAll('details.ans').forEach(d=>d.open=false));
  mk('Print',()=>window.print());
  document.body.appendChild(bar);
  // A closed <details> is not rendered at all, so CSS cannot force it open for
  // printing. Open them on the way into the dialog, restore afterwards.
  // Staged reveal: walk the steps in, one after another, when an answer opens.
  const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('details.ans').forEach(d=>{
    d.addEventListener('toggle',()=>{
      const b=d.querySelector('.ansbody'); if(!b) return;
      if(!d.open || RM){b.classList.remove('staged');return;}
      // cap the stagger so a long answer never makes the reader wait
      [...b.children].forEach((el,i)=>el.style.setProperty('--i',Math.min(i,8)));
      b.classList.remove('staged'); void b.offsetWidth; b.classList.add('staged');
    });
  });
  let was=null;
  addEventListener('beforeprint',()=>{const d=[...document.querySelectorAll('details.ans')];
    was=d.map(x=>x.open); d.forEach(x=>x.open=true);
    document.querySelectorAll('.ansbody').forEach(b=>b.classList.remove('staged'));});
  addEventListener('afterprint',()=>{if(!was)return;
    document.querySelectorAll('details.ans').forEach((x,i)=>x.open=was[i]); was=null;});
})();
</script>
</body></html>'''

CHAPTERS = [
    ("U1-map-of-unsupervised-deep-learning", "U1", "The map"),
    ("U2-principal-component-analysis",      "U2", "PCA"),
    ("U3-kernel-pca-ica-and-cca",            "U3", "Kernel PCA, ICA, CCA"),
    ("U4-autoencoders",                      "U4", "Autoencoders"),
    ("U5-sparse-autoencoders",               "U5", "Sparse autoencoders"),
    ("U6-likelihood-and-autoregressive",     "U6", "Likelihood"),
    ("U7-masking-autoregressive",            "U7", "Masking autoregressive"),
    ("U8-normalizing-flows",                 "U8", "Normalizing flows"),
]

def head(title, subtitle=""):
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{title}</title>{MATHJAX}{CSS}</head><body><div class="shell">')

def chapnav(active, depth=1):
    """depth 1 = page sits in UDL/<unit>/, depth 0 = page sits in UDL/."""
    up = "../" if depth else ""
    out = ['<div class="chapnav">']
    out.append(f'<a href="{up}midsem-revision-pack.html"{" class=\"on\"" if active=="hub" else ""}>Overview</a>')
    for d, code, short in CHAPTERS:
        cls = ' class="on"' if active == code else ''
        out.append(f'<a href="{up}{d}/practice.html"{cls}>{code}</a>')
    out.append('</div>')
    return "".join(out)

def sidebar(items, back_href, back_text):
    """items: list of (kind, text, href-or-marks). kind 'h'=heading, 'a'=link."""
    out = ['<aside class="side">', f'<a class="back" href="{back_href}">&larr; {back_text}</a>']
    for it in items:
        if it[0] == 'h':
            out.append(f'<h4>{it[1]}</h4>')
        else:
            mk = f'<span class="mk">{it[3]}</span>' if len(it) > 3 and it[3] else ''
            out.append(f'<a href="#{it[2]}">{mk}{it[1]}</a>')
    out.append('</aside><main>')
    return "".join(out)
