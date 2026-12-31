/* Visuals for the DRL numericals crash course. Uses helpers from ../_shared/crash/crash.js */
function P(s,d,o){o=o||{};return el('path',{d:d,fill:'none',stroke:o.stroke||C.dim,'stroke-width':o.w||1.8,'stroke-dasharray':o.dash||'','marker-end':o.arrow?'url(#arr'+(o.arrow===true?'':o.arrow)+')':''},s);}

/* ---------- 1. Bandit Q-table ---------- */
VIZ.bq=function(k,n,host){
  const s=mkSvg(host,640,262);
  const seq=[['A',1],['B',0],['C',2],['C',1],['A',3],['B',1]];
  const QS=[[0,0,0],[1,0,0],[1,0,0],[1,0,2],[1,0,1.5],[2,0,1.5],[2,0.5,1.5]], NS_=[[0,0,0],[1,0,0],[1,1,0],[1,1,1],[1,1,2],[2,1,2],[2,2,2]];
  const verdict=['g','e','e','g','e','e'];
  const done=Math.min(k+1,6), cur=k<6?k:-1, arms='ABC';
  T(s,20,26,'steps',{anchor:'start',size:12,fill:C.dim});
  seq.forEach((p,i)=>{const x=78+i*90, on=i<done, cls=k>=7?verdict[i]:null;
    R(s,x,8,82,36,{fill:on?(cls==='e'?'#3d1420':cls==='g'?'#133a22':(i===cur?'#3a2c10':C.panel)):C.bg,stroke:on?(cls==='e'?C.pink:cls==='g'?C.grn:(i===cur?C.amb:C.line)):'#1b2742',w:i===cur?2.5:1.5});
    T(s,x+41,19,'t = '+(i+1),{size:11,fill:on?C.dim:'#3b4a6b'});
    T(s,x+41,34,on?(p[0]+',  R = '+p[1]):'?',{size:13,bold:true,fill:on?C.ink:'#3b4a6b'});});
  if(k>=7){T(s,78,56,'pink = surely exploration',{anchor:'start',size:11.5,fill:C.pink}); T(s,258,56,'green = possibly greedy',{anchor:'start',size:11.5,fill:C.grn});}
  const base=226, sc=50, Q=QS[done], N=NS_[done], Qold=QS[done-1];
  L(s,120,base,560,base,{stroke:C.line});
  for(let v=1;v<=3;v++){L(s,120,base-v*sc,560,base-v*sc,{stroke:'#16223c',dash:'3 5'}); T(s,110,base-v*sc,v,{anchor:'end',size:11,fill:C.dim});}
  T(s,110,base,'0',{anchor:'end',size:11,fill:C.dim}); T(s,40,base-80,'Q',{size:13,fill:C.dim});
  arms.split('').forEach((a,i)=>{const x=170+i*140, isCur=cur>=0&&seq[cur][0]===a, h=Q[i]*sc;
    if(isCur&&Qold[i]!==Q[i]) R(s,x,base-Qold[i]*sc,76,Math.max(Qold[i]*sc,1),{fill:'none',stroke:C.dim,w:1.2,rx:3,op:0.8});
    R(s,x,base-Math.max(h,2),76,Math.max(h,2),{fill:isCur?'#7a5a1c':'#12595a',stroke:isCur?C.amb:C.mint,w:isCur?2.5:1.5,rx:3});
    T(s,x+38,base-Math.max(h,2)-11,'Q = '+Q[i],{size:13.5,bold:true,fill:isCur?C.amb:C.ink});
    T(s,x+38,base+14,'ad '+a,{size:13,bold:true}); T(s,x+38,base+29,'shown '+N[i]+'×',{size:11.5,fill:C.dim});
    if(isCur){const r=seq[cur][1]; L(s,x-12,base-r*sc,x+88,base-r*sc,{stroke:C.pink,w:2,dash:'5 4'}); T(s,x+94,base-r*sc,'reward '+r,{anchor:'start',size:12,fill:C.pink});}});
};

/* ---------- 4. Returns ---------- */
VIZ.ret=function(k,n,host){
  const s=mkSvg(host,640,176); arrows(s);
  const Rw=[3,-1,5,2,4,1], G=[8.39008,6.7376,9.672,5.84,4.8,1,0], lab=['8.390','6.738','9.672','5.84','4.8','1','0'];
  const first=[5,3,1,0][Math.min(k,3)];              // lowest index of G shown
  const X=t=>52+t*89;
  L(s,X(0),70,X(6),70,{stroke:C.line,w:2});
  for(let t=0;t<=6;t++){Ci(s,X(t),70,5,{fill:C.dim,stroke:C.bg}); T(s,X(t),88,'t = '+t,{size:11,fill:C.dim});
    const on=t>=first, fresh=on&&t<first+2&&!(k===3&&t>0);
    R(s,X(t)-34,104,68,36,{fill:on?(fresh?'#12595a':C.panel):C.bg,stroke:on?(fresh?C.mint:C.line):'#1b2742',w:fresh?2.5:1.5});
    T(s,X(t),116,'G'+'₀₁₂₃₄₅₆'[t],{size:11.5,fill:on?C.dim:'#3b4a6b'}); T(s,X(t),130,on?lab[t]:'?',{size:13.5,bold:true,fill:on?C.ink:'#3b4a6b'});
    if(fresh&&t<6) P(s,'M'+(X(t+1)-10)+',146 Q'+(X(t)+44)+',170 '+(X(t)+8)+',146',{stroke:C.mint,arrow:'m'});}
  Rw.forEach((r,i)=>{const x=(X(i)+X(i+1))/2; R(s,x-26,22,52,28,{fill:'#3a2c10',stroke:C.amb}); T(s,x,36.5,'R'+'₁₂₃₄₅₆'[i]+' = '+r,{size:12,bold:true,fill:C.amb});});
  T(s,X(6)+8,160,'γ = 0.8',{anchor:'end',size:12,fill:C.dim});
};

/* ---------- 5. Bellman: the Fresh / Tired learner ---------- */
VIZ.bell=function(k,n,host){
  const s=mkSvg(host,640,232); arrows(s);
  const fx_=170, tx=430, y=112, r=38;
  P(s,'M'+(fx_-24)+','+(y-30)+' C'+(fx_-90)+','+(y-110)+' '+(fx_+60)+','+(y-112)+' '+(fx_+20)+','+(y-36),{stroke:C.mint,w:2.2,arrow:'m'});
  T(s,fx_-10,18,'Study, +6  (stay Fresh 0.6)',{size:12,fill:C.mint});
  P(s,'M'+(fx_+r)+','+(y-12)+' Q'+((fx_+tx)/2)+','+(y-52)+' '+(tx-r-4)+','+(y-14),{stroke:C.mint,w:2.2,arrow:'m'});
  T(s,(fx_+tx)/2,y-46,'Study  (get Tired 0.4)',{size:12,fill:C.mint});
  P(s,'M'+(tx-r)+','+(y+14)+' Q'+((fx_+tx)/2)+','+(y+54)+' '+(fx_+r+4)+','+(y+16),{stroke:C.amb,w:2.2,arrow:'a'});
  T(s,(fx_+tx)/2,y+50,'Rest, 0  (back to Fresh 1.0)',{size:12,fill:C.amb});
  [['F','Fresh',fx_,'22.73'],['T','Tired',tx,'18.18']].forEach(a=>{Ci(s,a[2],y,r,{fill:'#10233c',stroke:k>=4?C.grn:C.blu,w:2.5});
    T(s,a[2],y-(k>=2?10:0),a[1],{size:14,bold:true}); if(k>=2) T(s,a[2],y+11,'v = '+a[3],{size:13,bold:true,fill:C.mint,mono:true});});
  if(k===1) T(s,320,214,'two unknowns, v(F) and v(T): one equation for each state',{size:12.5,fill:C.dim});
  if(k===0) T(s,320,214,'the policy π: Study when Fresh, Rest when Tired   (γ = 0.8)',{size:12.5,fill:C.dim});
  if(k===2) T(s,320,214,'0.264 v(F) = 6',{size:13,fill:C.dim,mono:true});
  if(k>=3){T(s,24,196,'q(F, Study) = 22.73 ✓',{anchor:'start',size:12.5,mono:true,fill:C.grn,bold:true}); T(s,24,216,'q(F, Rest)  = 18.18',{anchor:'start',size:12.5,mono:true,fill:C.dim});
    T(s,616,196,'q(T, Rest)  = 18.18 ✓',{anchor:'end',size:12.5,mono:true,fill:C.grn,bold:true}); T(s,616,216,'q(T, Study) = 15.55',{anchor:'end',size:12.5,mono:true,fill:C.dim});}
  if(k>=4) T(s,320,206,'π is optimal',{size:14,bold:true,fill:C.grn});
};

/* ---------- 6. Gambler ---------- */
VIZ.gam=function(k,n,host){
  const s=mkSvg(host,640,250); arrows(s);
  const X=i=>90+i*115, y=66;
  L(s,X(0),y,X(4),y,{stroke:C.line,w:2});
  if(k===3){P(s,'M'+(X(2)+14)+','+(y-22)+' Q'+X(3)+','+(y-62)+' '+(X(4)-16)+','+(y-24),{stroke:C.grn,w:2.5,arrow:'g'}); T(s,X(3),y-48,'win 0.4',{size:12,fill:C.grn});
    P(s,'M'+(X(2)-14)+','+(y-22)+' Q'+X(1)+','+(y-62)+' '+(X(0)+16)+','+(y-24),{stroke:C.pink,w:2.5,arrow:'p'}); T(s,X(1),y-48,'lose 0.6',{size:12,fill:C.pink});}
  for(let i=0;i<=4;i++){const term=i===0||i===4; Ci(s,X(i),y,22,{fill:i===0?'#3d1420':i===4?'#133a22':'#10233c',stroke:i===0?C.pink:i===4?C.grn:C.blu,w:2.2});
    T(s,X(i),y+0.5,'₹'+i,{size:15,bold:true}); if(term) T(s,X(i),y+34,i===0?'broke':'goal, +1',{size:11.5,fill:i===0?C.pink:C.grn});}
  const rows=[['V₀',[0,0,0],0],['V₁',[0,0.4,0.4],1],['V₂',[0.16,0.4,0.64],2]];
  rows.forEach((rw,j)=>{if(k<rw[2]) return; const yy=126+j*32, cur=(k===rw[2])||(k===3&&j===2);
    T(s,30,yy,rw[0],{size:14,bold:true,fill:cur?C.mint:C.dim});
    rw[1].forEach((v,i)=>{R(s,X(i+1)-34,yy-13,68,26,{fill:cur?'#12595a':C.panel,stroke:cur?C.mint:C.line}); T(s,X(i+1),yy+0.5,v,{size:14,bold:cur,mono:true,fill:cur?C.ink:C.dim});});
    T(s,X(0),yy,'0',{size:13,fill:'#4b5d82',mono:true}); T(s,X(4),yy,'0',{size:13,fill:'#4b5d82',mono:true});});
  if(k===3){T(s,30,228,'bet',{size:13,bold:true,fill:C.amb}); ['₹1','₹2','₹1'].forEach((b,i)=>T(s,X(i+1),228,b,{size:14,bold:true,fill:C.amb}));}
  if(k===0) T(s,320,232,'V(s) = chance of reaching ₹4 before ₹0, starting with ₹s',{size:12.5,fill:C.dim});
  if(k===1) T(s,320,232,'round 1: only bets that can reach ₹4 in one win are worth anything',{size:12.5,fill:C.dim});
  if(k===2) T(s,320,232,'round 2: the value spreads one step further from the goal',{size:12.5,fill:C.dim});
};

/* ---------- 8. Monte Carlo episodes ---------- */
VIZ.mc=function(k,n,host){
  const s=mkSvg(host,640,262);
  const col={'R, clean':C.mint,'R, move':C.blu,'H, clean':C.amb,'H, move':C.vio};
  const eps=[[['R, clean','+3','4.53',1],['H, move','−1','1.7',1],['R, clean','+3','3',0]],
             [['H, clean','+2','1.1',1],['R, move','−1','−1',1]],
             [['R, move','−1','3.23',1],['H, clean','+2','4.7',1],['R, clean','+3','3',1]]];
  eps.forEach((ep,e)=>{const y=14+e*66; T(s,14,y+18,'Ep '+(e+1),{anchor:'start',size:12.5,bold:true,fill:C.dim});
    ep.forEach((st,i)=>{const x=76+i*172, c=col[st[0]], showG=k>=1||e===0, fv=k>=2&&st[3], rep=k>=2&&!st[3];
      R(s,x,y,128,36,{fill:rep?C.bg:C.panel,stroke:rep?'#2b3b5e':c,w:fv?3:1.6,op:rep?0.7:1});
      T(s,x+46,y+18.5,st[0],{size:13,bold:true,fill:rep?'#5a6b8f':c}); T(s,x+106,y+18.5,st[1],{size:13.5,bold:true,fill:rep?'#5a6b8f':C.ink,mono:true});
      if(i<ep.length-1) T(s,x+150,y+18,'→',{size:15,fill:C.dim});
      else T(s,x+136,y+18,'→ end',{anchor:'start',size:11.5,fill:C.dim});
      if(showG) T(s,x+64,y+49,rep?'G = '+st[2]+'  (repeat, not counted)':'G = '+st[2],{size:12.5,mono:true,bold:!rep,fill:rep?C.pink:C.ink});});});
  if(k===0) T(s,320,236,'work backward: G = reward + 0.9 × (the next step’s G)',{size:12.5,fill:C.dim});
  if(k===1) T(s,320,236,'every step now has its return',{size:12.5,fill:C.dim});
  if(k>=2){const q=[['Q(R, clean) = 3.765',C.mint,1],['Q(R, move) = 1.115',C.blu,0],['Q(H, clean) = 2.9',C.amb,1],['Q(H, move) = 1.7',C.vio,0]];
    q.forEach((a,i)=>{const x=16+i*158, best=k>=3&&a[2]; if(best) R(s,x-6,214,152,26,{fill:'#133a22',stroke:C.grn,w:2});
      T(s,x,227.5,a[0],{anchor:'start',size:12.5,bold:true,fill:a[1],mono:true});});
    if(k>=3) T(s,320,252,'greedy = clean in both states:   π(clean) = 0.95,   π(move) = 0.05',{size:12.5,fill:C.grn});}
};

/* ---------- 9. Importance sampling ---------- */
VIZ.is=function(k,n,host){
  const s=mkSvg(host,640,252);
  const E=[['(I, A) → (F, B)','2 × 2',4,8,32],['(I, A) → (F, A)','2 × ⅓',0.667,3,2],['(I, B)','0 ÷ 0.5',0,4,0],['(I, A) → (F, B)','2 × 2',4,4,16]];
  T(s,60,12,'episode',{anchor:'start',size:11.5,fill:C.dim}); if(k>=1) T(s,236,12,'weight ρ',{anchor:'start',size:11.5,fill:C.dim});
  if(k>=2){T(s,470,12,'return G',{size:11.5,fill:C.dim}); T(s,570,12,'ρ × G',{size:11.5,fill:C.dim});}
  E.forEach((e,i)=>{const y=24+i*27; T(s,14,y+11,'Ep '+(i+1),{anchor:'start',size:12,fill:C.dim}); T(s,60,y+11,e[0],{anchor:'start',size:13,mono:true,fill:e[2]===0&&k>=1?'#5a6b8f':C.ink});
    if(k>=1){R(s,236,y+2,Math.max(e[2]*36,2),18,{fill:e[2]===0?C.pink:'#7a5a1c',stroke:e[2]===0?C.pink:C.amb,rx:3}); T(s,244+e[2]*36,y+11,(e[2]===0.667?'0.667':e[2])+'   ('+e[1]+')',{anchor:'start',size:12.5,bold:true,fill:e[2]===0?C.pink:C.amb});}
    if(k>=2){T(s,470,y+11,e[3],{size:13.5,bold:true,mono:true}); T(s,570,y+11,e[4],{size:13.5,bold:true,mono:true,fill:C.mint});}});
  if(k>=2){L(s,440,134,600,134,{stroke:C.line}); T(s,470,146,'Σρ = 8.667',{size:12,fill:C.amb,mono:true}); T(s,570,146,'Σ = 50',{size:12.5,bold:true,fill:C.mint,mono:true});}
  const X=v=>40+v*42, ay=200;
  R(s,X(3),ay-12,X(8)-X(3),24,{fill:'#10233c',stroke:'none',rx:4}); T(s,X(5.5),ay+32,'range of the returns actually seen (3 to 8)',{size:11.5,fill:C.dim});
  L(s,X(0),ay,X(13.5),ay,{stroke:C.line,w:2}); for(let v=0;v<=13;v++){L(s,X(v),ay-4,X(v),ay+4,{stroke:C.dim}); if(v%2===0) T(s,X(v),ay+14,v,{size:10.5,fill:C.dim});}
  [[3,0],[4,-6],[4,6],[8,0]].forEach(d=>Ci(s,X(d[0]),ay+d[1],4.5,{fill:C.ink,stroke:C.bg}));
  if(k>=3){L(s,X(12.5),ay-26,X(12.5),ay+8,{stroke:C.pink,w:3}); T(s,X(12.5),ay-36,'ordinary 12.5',{size:12.5,bold:true,fill:C.pink});}
  if(k>=4){L(s,X(5.77),ay-26,X(5.77),ay+8,{stroke:C.grn,w:3}); T(s,X(5.77),ay-36,'weighted 5.77',{size:12.5,bold:true,fill:C.grn});}
};

/* ---------- free-standing widgets ---------- */
window.pageViz=function(){
  /* UCB */
  (function(){const host=document.getElementById('v-ucb'); if(!host) return;
    const rd=readout(host); let ti=0,c=1.5; const Q=[2,0.5,1.5], arms=['A','B','C'];
    function draw(){const s=mkSvg(host,640,196); const t=ti?8:7, N=ti?[3,2,2]:[2,2,2];
      const bon=N.map(nn=>c*Math.sqrt(Math.log(t)/nn)), sc=Q.map((q,i)=>q+bon[i]), best=sc.indexOf(Math.max(...sc)), X=v=>70+v*104;
      for(let v=0;v<=5;v++){L(s,X(v),18,X(v),168,{stroke:'#16223c',dash:'3 5'}); T(s,X(v),182,v,{size:11,fill:C.dim});}
      arms.forEach((a,i)=>{const y=28+i*48; T(s,22,y+16,'ad '+a,{anchor:'start',size:13.5,bold:true}); T(s,22,y+33,'N = '+N[i],{anchor:'start',size:11,fill:C.dim});
        R(s,X(0),y,Q[i]*104,30,{fill:'#12595a',stroke:C.mint,rx:3}); R(s,X(Q[i]),y,Math.max(bon[i]*104,1),30,{fill:'#7a5a1c',stroke:C.amb,rx:3});
        if(i===best) R(s,X(0)-4,y-4,sc[i]*104+8,38,{fill:'none',stroke:C.grn,w:2.5,rx:6});
        T(s,X(sc[i])+10,y+15.5,fx(sc[i],4)+(i===best?'  ← chosen':''),{anchor:'start',size:13,bold:true,fill:i===best?C.grn:C.ink,mono:true});});
      rd.innerHTML='t = '+t+', ln t = '+fx(Math.log(t),4)+', c = '+fx(c,1)+' &nbsp;·&nbsp; bonus: A <b>'+fx(bon[0],4)+'</b>, B <b>'+fx(bon[1],4)+'</b>, C <b>'+fx(bon[2],4)+'</b> &nbsp;·&nbsp; chosen: <b>ad '+arms[best]+'</b>';}
    buttons(host,['t = 7 (each ad shown twice)','t = 8 (A shown a third time)'],i=>{ti=i;draw();},0);
    slider(host,'curiosity c',0,3,0.1,1.5,v=>{c=v;draw();}); draw();})();
  /* step-size weights */
  (function(){const host=document.getElementById('v-alpha'); if(!host) return;
    const rd=readout(host); let a=0.2; const names=['Q₁','R₁','R₂','R₃','R₄','R₅'];
    function draw(){const s=mkSvg(host,640,216); const w=[Math.pow(1-a,5)].concat([1,2,3,4,5].map(i=>a*Math.pow(1-a,5-i))), avg=[0,0.2,0.2,0.2,0.2,0.2], base=176, sc=150;
      L(s,50,base,610,base,{stroke:C.line}); [0.25,0.5,0.75,1].forEach(v=>{L(s,50,base-v*sc,610,base-v*sc,{stroke:'#16223c',dash:'3 5'}); T(s,42,base-v*sc,v,{anchor:'end',size:10.5,fill:C.dim});});
      names.forEach((nm,i)=>{const x=82+i*90; R(s,x,base-Math.max(w[i]*sc,1),30,Math.max(w[i]*sc,1),{fill:'#12595a',stroke:C.mint,rx:3});
        R(s,x+34,base-Math.max(avg[i]*sc,1),30,Math.max(avg[i]*sc,1),{fill:'#2a3550',stroke:C.dim,rx:3});
        T(s,x+8,base-w[i]*sc-10,fx(w[i],3),{size:11.5,bold:true,fill:C.mint,mono:true}); T(s,x+54,base-avg[i]*sc-10,avg[i],{size:11,fill:C.dim,mono:true});
        T(s,x+32,base+15,nm,{size:13.5,bold:true}); T(s,x+32,base+31,i===0?'initial guess':i===1?'oldest reward':i===5?'newest reward':'',{size:10.5,fill:C.dim});});
      rd.innerHTML='α = '+fx(a,2)+' &nbsp;·&nbsp; weight on Q₁ = (1 − α)⁵ = <b>'+fx(w[0],5)+'</b> &nbsp;·&nbsp; on R₁ = α(1 − α)⁴ = <b>'+fx(w[1],5)+'</b> &nbsp;·&nbsp; on R₅ = α = <b>'+fx(w[5],2)+'</b>';}
    slider(host,'step size α',0.05,0.9,0.05,0.2,v=>{a=v;draw();}); draw();})();
  /* TD targets */
  (function(){const host=document.getElementById('v-td'); if(!host) return;
    const rd=readout(host); let e=0.2;
    function draw(){const s=mkSvg(host,640,150); const p1=1-e+e/2, ex=p1*4+(1-p1)*1, es=2+0.5*(3+0.9*ex-2), X=v=>60+(v-2.6)*290, ay=92;
      L(s,X(2.6),ay,X(4.5),ay,{stroke:C.line,w:2}); for(let v=2.6;v<=4.51;v+=0.2){L(s,X(v),ay-4,X(v),ay+4,{stroke:C.dim}); T(s,X(v),ay+16,fx(v,1),{size:10.5,fill:C.dim});}
      T(s,320,ay+38,'new value of Q(s1, a1)',{size:11.5,fill:C.dim});
      [[2.95,'SARSA 2.95',C.blu,'used a2, the action taken'],[4.3,'Q-learning 4.3',C.amb,'used the best action']].forEach(m=>{L(s,X(m[0]),ay-30,X(m[0]),ay+6,{stroke:m[2],w:3}); T(s,X(m[0]),ay-52,m[1],{size:12.5,bold:true,fill:m[2]}); T(s,X(m[0]),ay-38,m[3],{size:10.5,fill:C.dim});});
      Ci(s,X(es),ay,8,{fill:C.mint,stroke:C.bg,w:2}); T(s,X(es),ay-16,'Expected SARSA '+fx(es,3),{size:12.5,bold:true,fill:C.mint,anchor:es>4.05?'end':'middle'});
      rd.innerHTML='ε = '+fx(e,2)+' &nbsp;·&nbsp; π(a1) = '+fx(p1,3)+', π(a2) = '+fx(1-p1,3)+' &nbsp;·&nbsp; expected next value = '+fx(ex,3)+' &nbsp;·&nbsp; target = '+fx(3+0.9*ex,3)+' &nbsp;·&nbsp; new Q = <b>'+fx(es,3)+'</b>';}
    slider(host,'exploration ε',0,1,0.05,0.2,v=>{e=v;draw();}); draw();})();
};
