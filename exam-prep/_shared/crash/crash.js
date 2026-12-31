/* Shared helpers for the numericals crash-course pages. No dependencies. */
const C={ink:'#dce9ff',dim:'#8fa3c8',line:'#2b3b5e',mint:'#38f0d8',amb:'#ffb454',pink:'#ff6b81',grn:'#62e88a',vio:'#b088ff',blu:'#6aa6ff',bg:'#060b14',panel:'#111c30'};
const NS='http://www.w3.org/2000/svg';
const VIZ={};
function el(tag,attrs,parent,text){const e=document.createElementNS(NS,tag);
  for(const k in (attrs||{})) e.setAttribute(k,attrs[k]); if(text!==undefined&&text!==null) e.textContent=text;
  if(parent) parent.appendChild(e); return e;}
function mkSvg(host,w,h){host=typeof host==='string'?document.getElementById(host):host;
  let s=host.querySelector(':scope > svg'); if(s) s.remove();
  s=el('svg',{viewBox:'0 0 '+w+' '+h,role:'img'}); const cap=host.querySelector(':scope > .cap'); host.insertBefore(s,cap?cap.nextSibling:host.firstChild); return s;}
function T(s,x,y,str,o){o=o||{};return el('text',{x:x,y:y,fill:o.fill||C.ink,'font-size':o.size||14,'text-anchor':o.anchor||'middle',
  'font-weight':o.bold?700:400,'dominant-baseline':o.base||'middle','font-family':o.mono?'ui-monospace,Menlo,monospace':'','class':o.cls||''},s,str);}
function L(s,x1,y1,x2,y2,o){o=o||{};return el('line',{x1:x1,y1:y1,x2:x2,y2:y2,stroke:o.stroke||C.line,'stroke-width':o.w||1.5,
  'stroke-dasharray':o.dash||'','stroke-linecap':'round','class':o.cls||'','marker-end':o.arrow?'url(#arr'+(o.arrow===true?'':o.arrow)+')':''},s);}
function R(s,x,y,w,h,o){o=o||{};return el('rect',{x:x,y:y,width:w,height:h,rx:o.rx===undefined?6:o.rx,fill:o.fill||C.panel,stroke:o.stroke||C.line,
  'stroke-width':o.w||1.5,'class':o.cls||'',opacity:o.op===undefined?1:o.op},s);}
function Ci(s,x,y,r,o){o=o||{};return el('circle',{cx:x,cy:y,r:r,fill:o.fill||C.panel,stroke:o.stroke||C.line,'stroke-width':o.w||1.5,'class':o.cls||''},s);}
function arrows(s){const d=el('defs',{},s);[['',C.dim],['m',C.mint],['a',C.amb],['p',C.pink],['g',C.grn],['v',C.vio]].forEach(a=>{
  const m=el('marker',{id:'arr'+a[0],viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:7,markerHeight:7,orient:'auto-start-reverse'},d);
  el('path',{d:'M0,0 L10,5 L0,10 z',fill:a[1]},m);});}
function fx(v,d){return (Math.round(v*Math.pow(10,d))/Math.pow(10,d)).toFixed(d);}
function slider(host,label,min,max,step,val,fn){host=typeof host==='string'?document.getElementById(host):host;
  const row=document.createElement('div');row.className='ctl';
  const lb=document.createElement('span');lb.textContent=label;
  const inp=document.createElement('input');inp.type='range';inp.min=min;inp.max=max;inp.step=step;inp.value=val;inp.setAttribute('aria-label',label);
  const out=document.createElement('output');out.textContent=val;
  row.append(lb,inp,out);host.appendChild(row);{const rd=host.querySelector(':scope > .read'); if(rd) host.appendChild(rd);}
  inp.addEventListener('input',()=>{out.textContent=inp.value;fn(parseFloat(inp.value));});
  return {get:()=>parseFloat(inp.value),set:v=>{inp.value=v;out.textContent=v;fn(parseFloat(v));}};}
function buttons(host,labels,fn,sel){host=typeof host==='string'?document.getElementById(host):host;
  const row=document.createElement('div');row.className='ctl';const bs=[];
  labels.forEach((t,i)=>{const b=document.createElement('button');b.className='btn'+(i===(sel||0)?' sel':'');b.type='button';b.textContent=t;
    b.addEventListener('click',()=>{bs.forEach(x=>x.classList.remove('sel'));b.classList.add('sel');fn(i);});row.appendChild(b);bs.push(b);});
  host.appendChild(row);{const rd=host.querySelector(':scope > .read'); if(rd) host.appendChild(rd);}return bs;}
function readout(host){host=typeof host==='string'?document.getElementById(host):host;
  const d=document.createElement('div');d.className='read';host.appendChild(d);return d;}

function initSteppers(){
  document.querySelectorAll('.stepper').forEach(sp=>{
    if(sp.dataset.ready) return; sp.dataset.ready='1';
    const steps=[...sp.querySelectorAll(':scope > .st')]; const n=steps.length; let k=0,timer=null;
    const bar=document.createElement('div');bar.className='bar';
    const ttl=document.createElement('span');ttl.className='ttl';ttl.textContent=sp.dataset.title||'Worked solution, one step at a time';
    const mk=(t,c)=>{const b=document.createElement('button');b.type='button';b.className='btn'+(c?' '+c:'');b.textContent=t;return b;};
    const bBack=mk('\u25C0 Back'),bNext=mk('Next step \u25B6','go'),bPlay=mk('\u25B6 Play'),bAll=mk('Show all');
    const cnt=document.createElement('span');cnt.className='cnt';
    bar.append(ttl,bBack,bNext,bPlay,bAll,cnt);
    const body=document.createElement('div');body.className='body';
    steps.forEach((s,i)=>{const h=s.querySelector('h5');if(h){const sp2=document.createElement('span');sp2.className='k';sp2.textContent=i+1;h.insertBefore(sp2,h.firstChild);}body.appendChild(s);});
    let vh=null; if(sp.dataset.viz){vh=document.createElement('div');vh.className='vizhost';vh.id='vh-'+sp.dataset.viz;}
    sp.append(bar); if(vh) sp.append(vh); sp.append(body);
    const stop=()=>{if(timer){clearInterval(timer);timer=null;bPlay.textContent='\u25B6 Play';}};
    const show=(j,scroll)=>{k=Math.max(0,Math.min(n-1,j));
      steps.forEach((s,i)=>{s.classList.toggle('hid',i>k);s.classList.toggle('cur',i===k);});
      cnt.textContent='step '+(k+1)+' of '+n; bBack.disabled=k===0; bNext.disabled=k===n-1;
      if(sp.dataset.viz&&VIZ[sp.dataset.viz]){try{VIZ[sp.dataset.viz](k,n,vh);}catch(e){console.error('viz '+sp.dataset.viz,e);}}
      if(scroll){const r=steps[k].getBoundingClientRect();const top=(vh?vh.getBoundingClientRect().bottom:60)+8;
        if(r.bottom>window.innerHeight-20||r.top<top) window.scrollBy({top:r.top-top-10,behavior:'smooth'});}
      if(k===n-1) stop();};
    bBack.onclick=()=>{stop();show(k-1,true);}; bNext.onclick=()=>{stop();show(k+1,true);};
    bAll.onclick=()=>{stop();show(n-1,false);};
    bPlay.onclick=()=>{if(timer){stop();return;} if(k===n-1) show(0,true); bPlay.textContent='\u275A\u275A Pause';
      timer=setInterval(()=>show(k+1,true),parseInt(sp.dataset.ms||'2600',10));};
    show(0,false);
  });
}
function initToc(){
  const links=[...document.querySelectorAll('.side a[href^="#"]')];
  const map=new Map(); links.forEach(a=>{const t=document.getElementById(a.getAttribute('href').slice(1)); if(t) map.set(t,a);});
  if(!('IntersectionObserver' in window)) return;
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.classList.remove('on'));map.get(e.target).classList.add('on');}});},{rootMargin:'-10% 0px -80% 0px'});
  map.forEach((a,t)=>io.observe(t));
}
function initTools(){
  const d=document.createElement('div');d.className='tools';
  const a=document.createElement('button');a.className='btn';a.textContent='Open all answers';
  a.onclick=()=>{const open=a.textContent.startsWith('Open');document.querySelectorAll('details.ans').forEach(x=>x.open=open);a.textContent=open?'Close all answers':'Open all answers';};
  d.append(a);document.body.appendChild(d);
}
function crashStart(){ initSteppers(); initToc(); initTools(); if(window.pageViz) { try{window.pageViz();}catch(e){console.error(e);} } }
(function(){ let done=false; const go=()=>{ if(done) return; done=true; crashStart(); };
  const wait=()=>{ if(window.MathJax&&MathJax.startup&&MathJax.startup.promise){ MathJax.startup.promise.then(go,go); } setTimeout(go,2500); };
  if(document.readyState==='complete') wait(); else window.addEventListener('load',wait); })();
