/* Visuals for the ACI numericals crash course. Uses helpers from ../_shared/crash/crash.js */

/* ---------- 1. Genetic algorithm ---------- */
VIZ.ga=function(k,n,host){
  const s=mkSvg(host,640,214); arrows(s);
  const fit=c=>{const n1=(c.match(/1/g)||[]).length;return 4*n1-(4-n1)+(c.slice(0,2)==='11'?3:0)-(n1===4?10:0);};
  function chrom(x,y,label,bits,o){o=o||{};
    T(s,x,y+13,label,{anchor:'start',size:13.5,bold:true,fill:o.dim?'#4b5d82':(o.col||C.ink)});
    for(let i=0;i<4;i++){const cc=(o.cols&&o.cols[i])||o.col||C.line, hot=o.hot===i;
      R(s,x+40+i*28,y,25,26,{fill:hot?'#4a1420':(o.dim?C.bg:C.panel),stroke:hot?C.pink:(o.dim?'#1b2742':cc),w:hot?2.5:1.8,rx:5});
      T(s,x+52.5+i*28,y+13.5,bits[i],{size:15,bold:true,fill:o.dim?'#4b5d82':C.ink,mono:true});}
    if(o.cut) L(s,x+40+o.cut*28-1.5,y-5,x+40+o.cut*28-1.5,y+31,{stroke:C.pink,w:2.5,dash:'4 3'});
    if(o.fit){const f=fit(bits); R(s,x+164,y+5,Math.max(2,f*9),16,{fill:o.dim?'#1b2742':(o.col||C.mint),stroke:'none',rx:3});
      T(s,x+170+Math.max(2,f*9),y+13.5,f,{anchor:'start',size:14,bold:true,fill:o.dim?'#4b5d82':C.ink});}
    if(o.tag) T(s,x+(o.tagx||330),y+13.5,o.tag,{anchor:'start',size:12.5,fill:o.col||C.dim});}
  const pop=[['A','1100'],['B','1010'],['C','0111'],['D','1001']];
  if(k<=2){
    T(s,20,14,k===0?'initial population':k===1?'fitness of each chromosome':'elitist selection: the top two become parents',{anchor:'start',fill:C.dim,size:12.5});
    pop.forEach((p,i)=>{const sel=(k===2&&(p[0]==='C'||p[0]==='A'));
      chrom(20,30+i*44,p[0],p[1],{fit:k>=1,col:sel?C.amb:(k===2?null:null),dim:k===2&&!sel,tag:sel?(p[0]==='C'?'Parent 1':'Parent 2'):'',tagx:330});});
    if(k===0){T(s,420,70,'f = 4·N₁ − N₀ + 3·S − 10·P',{anchor:'start',size:14,bold:true,fill:C.amb,mono:true}); T(s,420,96,'S = 1 if it starts 11',{anchor:'start',size:12,fill:C.dim}); T(s,420,114,'P = 1 if it is 1111',{anchor:'start',size:12,fill:C.dim});}
  } else if(k===3){
    T(s,20,14,'crossover: cut after bit 2, swap the tails',{anchor:'start',fill:C.dim,size:12.5});
    chrom(20,36,'P1','0111',{cols:[C.amb,C.amb,C.amb,C.amb],cut:2}); chrom(20,96,'P2','1100',{cols:[C.blu,C.blu,C.blu,C.blu],cut:2});
    L(s,200,50,318,50,{stroke:C.dim,arrow:true}); L(s,200,110,318,110,{stroke:C.dim,arrow:true});
    L(s,200,58,318,102,{stroke:C.dim,dash:'3 3'}); L(s,200,102,318,58,{stroke:C.dim,dash:'3 3'});
    chrom(330,36,'O1','0100',{cols:[C.amb,C.amb,C.blu,C.blu],fit:true,col:C.mint}); chrom(330,96,'O2','1111',{cols:[C.blu,C.blu,C.amb,C.amb],fit:true,col:C.mint});
    T(s,20,170,'O1 = head of P1 + tail of P2        O2 = head of P2 + tail of P1',{anchor:'start',size:12.5,fill:C.dim});
    T(s,20,192,'amber cells came from parent 1, blue cells from parent 2',{anchor:'start',size:12,fill:C.dim});
  } else if(k===4){
    T(s,20,14,'mutation: the weaker child, 0100, gets its best single flip',{anchor:'start',fill:C.dim,size:12.5});
    chrom(20,36,'O1','0100',{fit:true,col:C.dim}); L(s,110,70,110,96,{stroke:C.pink,w:2,arrow:'p'}); T(s,122,84,'flip bit 1',{anchor:'start',size:12,fill:C.pink});
    chrom(20,102,'O1′','1100',{fit:true,col:C.grn,hot:0});
    [['1100',9],['0000',-4],['0110',6],['0101',6]].forEach((m,i)=>{T(s,390,40+i*24,'flip bit '+(i+1)+':  '+m[0]+'  →  '+m[1],{anchor:'start',size:13,mono:true,fill:i===0?C.grn:C.dim,bold:i===0});});
    T(s,390,146,'budget check: 1100 has two 1s  ✓',{anchor:'start',size:12,fill:C.dim});
  } else {
    T(s,20,14,'new generation: B and D replaced by the two children',{anchor:'start',fill:C.dim,size:12.5});
    [['A','1100',null,''],['C','0111',C.amb,'★ best, fitness 11'],['O1′','1100',C.grn,'replaces B'],['O2','1111',C.grn,'replaces D']].forEach((p,i)=>{
      chrom(20,30+i*44,p[0],p[1],{fit:true,col:p[2]||C.mint,tag:p[3],tagx:330});});
  }
};

/* ---------- 2. Minimax and alpha-beta tree ---------- */
VIZ.ab=function(k,n,host){
  const s=mkSvg(host,640,250);
  const ORIG=[5,8,9,3,6,2,7,4,1,10,9,6], BEST=[9,6,10,1,8,5,9,3,6,2,7,4];
  const ALL=[0,1,2,3,4,5,6,7,8,9,10,11];
  const ST=[
   {L:ORIG,shown:ALL,pr:[],max:[8,9,6,7,10,9],min:[null,null,null],root:null,cap:'minimax: each MAX node takes the larger leaf'},
   {L:ORIG,shown:ALL,pr:[],max:[8,9,6,7,10,9],min:[8,6,9],root:9,hot:2,cap:'MIN nodes take the smaller child; the root takes the largest: 9'},
   {L:ORIG,shown:[0,1],pr:[],max:[8,null,null,null,null,null],min:[null,null,null],root:null,rt:'α = −∞',mt:['β = 8','',''],cap:'alpha-beta: leaves stay hidden until they are evaluated'},
   {L:ORIG,shown:[0,1,2],pr:[3],max:[8,'≥9',null,null,null,null],min:[8,null,null],root:null,rt:'α = 8',mt:['β = 8','',''],cap:'9 ≥ β = 8, so leaf 3 is never evaluated'},
   {L:ORIG,shown:[0,1,2,4,5],pr:[3,6,7],max:[8,'≥9',6,null,null,null],min:[8,'≤6',null],root:null,rt:'α = 8',mt:['','α = 8',''],cap:'Toe-touch is at most 6, and MAX already has 8: leaves 7 and 4 are skipped'},
   {L:ORIG,shown:[0,1,2,4,5,8,9,10,11],pr:[3,6,7],max:[8,'≥9',6,null,10,9],min:[8,'≤6',9],root:9,hot:2,rt:'α = 9',mt:['','','β = 9'],cap:'Escape needs all four of its leaves; root = 9'},
   {L:ORIG,shown:[0,1,2,4,5,8,9,10,11],pr:[3,6,7],max:[8,'≥9',6,null,10,9],min:[8,'≤6',9],root:9,hot:2,cap:'9 of 12 leaves evaluated; 3, 7 and 4 pruned'},
   {L:BEST,names:['Escape','Bonus-line','Toe-touch'],shown:[0,1,2,4,5,8,9],pr:[3,6,7,10,11],max:[9,'≥10',8,null,6,null],min:[9,'≤8','≤6'],root:9,hot:0,rt:'α = 9',cap:'best ordering: strongest plan first; only 7 of 12 leaves evaluated'},
   {L:BEST,names:['Escape','Bonus-line','Toe-touch'],shown:[0,1,2,4,5,8,9],pr:[3,6,7,10,11],max:[9,'≥10',8,null,6,null],min:[9,'≤8','≤6'],root:9,hot:0,cap:'best case O(b^(d/2)): the same time buys twice the depth'}];
  const st=ST[Math.min(k,ST.length-1)], names=st.names||['Bonus-line','Toe-touch','Escape'];
  const rx=320,ry=24,mx=[110,320,530],my=84,ax=[58,162,268,372,478,582],ay=144,ly=204;
  const prunedMax=i=>st.pr.includes(2*i)&&st.pr.includes(2*i+1);
  mx.forEach((x,i)=>L(s,rx,ry+13,x,my-15,{stroke:st.hot===i?C.grn:C.line,w:st.hot===i?3:1.5}));
  ax.forEach((x,i)=>L(s,mx[Math.floor(i/2)],my+15,x,ay-13,{stroke:prunedMax(i)?'#5a2330':C.line,dash:prunedMax(i)?'4 4':''}));
  ALL.forEach(j=>{const x=ax[Math.floor(j/2)]+(j%2?24:-24), p=st.pr.includes(j); L(s,ax[Math.floor(j/2)],ay+13,x,ly-13,{stroke:p?'#5a2330':C.line,dash:p?'4 4':''});});
  R(s,rx-17,ry-13,34,26,{fill:st.root!==null?'#10233c':C.panel,stroke:st.root!==null?C.grn:C.mint,w:2}); T(s,rx,ry+0.5,st.root===null?'':st.root,{size:15,bold:true});
  T(s,rx-26,ry,'MAX',{anchor:'end',size:11,fill:C.dim}); if(st.rt) T(s,rx+26,ry,st.rt,{anchor:'start',size:12.5,fill:C.amb,bold:true,mono:true});
  mx.forEach((x,i)=>{const v=st.min[i]; Ci(s,x,my,15,{fill:v!==null?'#10233c':C.panel,stroke:st.hot===i?C.grn:C.vio,w:2}); T(s,x,my+0.5,v===null?'':v,{size:String(v).length>2?11.5:14,bold:true});
    T(s,x-22,my-2,names[i],{anchor:'end',size:11.5,fill:C.dim}); if(st.mt&&st.mt[i]) T(s,x+22,my-2,st.mt[i],{anchor:'start',size:12,fill:C.amb,bold:true,mono:true});});
  T(s,20,my+22,'MIN',{anchor:'start',size:11,fill:C.dim}); T(s,20,ay+24,'MAX',{anchor:'start',size:11,fill:C.dim});
  ax.forEach((x,i)=>{const v=st.max[i], pm=prunedMax(i); R(s,x-17,ay-13,34,26,{fill:v!==null?'#10233c':(pm?C.bg:C.panel),stroke:pm?'#5a2330':C.mint,w:1.8});
    T(s,x,ay+0.5,v===null?(pm?'✕':''):v,{size:String(v).length>2?11.5:14,bold:true,fill:pm?C.pink:C.ink});});
  ALL.forEach(j=>{const x=ax[Math.floor(j/2)]+(j%2?24:-24), sh=st.shown.includes(j), p=st.pr.includes(j);
    R(s,x-15,ly-13,30,26,{fill:sh?'#16203f':C.bg,stroke:p?C.pink:(sh?C.blu:'#1b2742'),w:p?2:1.5,rx:13});
    T(s,x,ly+0.5,sh||p?st.L[j]:'?',{size:13.5,bold:sh,fill:p?C.pink:(sh?C.ink:'#4b5d82')});
    if(p) L(s,x-13,ly-11,x+13,ly+11,{stroke:C.pink,w:2});});
  T(s,320,240,st.cap,{size:12.5,fill:C.dim});
};

/* ---------- 3. Sliding-tile A* ---------- */
VIZ.tile=function(k,n,host){
  const s=mkSvg(host,640,226);
  function row(x,y,str,sz,hot){for(let i=0;i<7;i++){const c=str[i];
    R(s,x+i*(sz+2),y,sz,sz,{fill:c==='B'?'#05080f':c==='W'?'#e8eefc':C.bg,stroke:c==='_'?C.amb:(hot?C.mint:C.line),w:c==='_'?2:1.4,rx:4,dash:''});
    if(c!=='_') T(s,x+i*(sz+2)+sz/2,y+sz/2+0.5,c,{size:sz*0.52,bold:true,fill:c==='B'?'#dce9ff':'#06121f'});}}
  const path=[['WBWBBW_',0,5,5],['WBWBB_W',1,5,6],['WB_BBWW',3,3,6],['_BWBBWW',4,2,6]];
  const kids=[[['WBWBB_W',1,5,6],['WBWB_WB',1,6,7],['WBW_BWB',2,6,8]],
    [['WBWB_BW',2,5,7],['WBWBBW_',2,5,7],['WBW_BBW',2,5,7],['WB_BBWW',3,3,6]],
    [['W_BBBWW',4,3,7],['WBB_BWW',4,3,7],['_BWBBWW',4,2,6],['WBBB_WW',4,3,7],['WBWBB_W',5,5,10]]];
  const plen=k<=2?1:k===3?2:k===4?3:4, kid=k===2?0:k===3?1:k===4?2:-1;
  T(s,16,14,'path chosen so far',{anchor:'start',size:12.5,fill:C.dim});
  path.slice(0,plen).forEach((p,i)=>{const y=26+i*46; row(16,y,p[0],28,i===plen-1);
    T(s,236,y+14,'g='+p[1]+'  h='+p[2]+'  f='+p[3],{anchor:'start',size:13,mono:true,bold:true,fill:i===plen-1?C.mint:C.dim});
    if(i>0) T(s,8,y-9,'↓',{size:13,fill:C.dim,anchor:'start'});});
  if(kid>=0){T(s,400,14,'children of the node being expanded',{anchor:'start',size:12.5,fill:C.dim});
    kids[kid].forEach((c,i)=>{const y=26+i*36, best=c[3]===6; row(400,y,c[0],20,best);
      T(s,560,y+10,'f = '+c[3],{anchor:'start',size:13,mono:true,bold:best,fill:best?C.mint:C.dim});});}
  else if(k<=1){T(s,400,14,'goal',{anchor:'start',size:12.5,fill:C.dim}); row(400,26,'BBB_WWW',28,false);
    if(k===1){T(s,400,84,'wrong pairs in the start state:',{anchor:'start',size:12.5,fill:C.amb}); T(s,400,106,'1st B: 1 W on its left',{anchor:'start',size:12.5}); T(s,400,126,'2nd B: 2 W on its left',{anchor:'start',size:12.5}); T(s,400,146,'3rd B: 2 W on its left',{anchor:'start',size:12.5}); T(s,400,170,'h = 1 + 2 + 2 = 5',{anchor:'start',size:14,bold:true,fill:C.mint,mono:true});}
    else {T(s,400,84,'140 states, branching factor 3 to 6',{anchor:'start',size:12.5,fill:C.dim});}}
  else {T(s,400,60,'depth 3 reached with f = 6',{anchor:'start',size:13.5,bold:true,fill:C.mint}); T(s,400,84,'f never dropped below the start value 5,',{anchor:'start',size:12.5,fill:C.dim}); T(s,400,102,'and never jumped: the sign of a',{anchor:'start',size:12.5,fill:C.dim}); T(s,400,120,'consistent heuristic.',{anchor:'start',size:12.5,fill:C.dim});}
};

/* ---------- 4. Warehouse grid ---------- */
VIZ.grid=function(k,n,host){
  const s=mkSvg(host,640,250); arrows(s);
  const G=[['It','E','#','SP'],['SP','It','E','SP'],['S','E','It','DV'],['It','SP','SP','E']], rows='ABCD';
  const col={It:['#14365c',C.blu],E:['#143d2a',C.grn],SP:['#4f2a12',C.amb],'#':['#000','#333'],S:['#10233c',C.mint],DV:['#2a1d4f',C.vio]};
  const x0=58,y0=30,cs=50, cx=c=>x0+c*cs+cs/2, cy=r=>y0+r*cs+cs/2;
  for(let c=0;c<4;c++) T(s,cx(c),18,c+1,{size:12,fill:C.dim}); for(let r=0;r<4;r++) T(s,40,cy(r),rows[r],{size:12,fill:C.dim});
  for(let r=0;r<4;r++)for(let c=0;c<4;c++){const t=G[r][c]; R(s,x0+c*cs+2,y0+r*cs+2,cs-4,cs-4,{fill:col[t][0],stroke:col[t][1],w:1.5});
    T(s,cx(c),cy(r)-(t==='S'?8:0),t,{size:13,bold:true,fill:col[t][1]});}
  Ci(s,cx(0),cy(2)+8,7,{fill:C.mint,stroke:C.bg});
  const ar=(r1,c1,r2,c2,colr,mk)=>L(s,cx(c1)+(c2-c1)*12,cy(r1)+(r2-r1)*12+(r1===2&&c1===0&&r2===2?8:0),cx(c2)-(c2-c1)*16,cy(r2)-(r2-r1)*16+(r1===2&&c1===0&&r2===2?8:0),{stroke:colr,w:2.5,arrow:mk});
  const X=300; const line=(y,str,o)=>T(s,X,y,str,Object.assign({anchor:'start',size:12.8,mono:true},o||{}));
  if(k===0){line(40,'cost of entering a cell',{fill:C.dim,mono:false}); line(66,'SP  spill        +12',{fill:C.amb}); line(88,'It  item          −8',{fill:C.blu}); line(110,'E   energy pack   +1',{fill:C.grn}); line(132,'any other cell    +1',{fill:C.dim}); line(166,'#   blocked, cannot enter',{fill:C.dim}); line(200,'robot starts at C1, dock DV is C4',{fill:C.mint,mono:false});}
  if(k===1){L(s,cx(0)+12,cy(2)+8,cx(3)-18,cy(2)+8,{stroke:C.mint,dash:'5 4',w:2,arrow:'m'}); R(s,x0+2,y0+cs+2,cs-4,cs-4,{fill:'none',stroke:C.pink,w:3});
    line(40,'start node C1',{fill:C.dim,mono:false}); line(68,'Manhattan to DV   3'); line(90,'items remaining   4'); line(112,'adjacent spills   1  (B1)',{fill:C.pink}); line(144,'h = 3 + 4 + 1 = 8',{bold:true,fill:C.mint}); line(168,'g = 0     f = 8',{bold:true,fill:C.mint});}
  if(k===2){ar(2,0,1,0,C.amb,'a'); ar(2,0,3,0,C.grn,'g'); ar(2,0,2,1,C.blu,true);
    line(40,'level 1: three children',{fill:C.dim,mono:false}); line(70,'Up    B1   g 12   h 8   f 20',{fill:C.amb}); line(96,'Down  D1   g −8   h 8   f 0',{fill:C.grn,bold:true}); line(122,'Right C2   g 1    h 7   f 8',{fill:C.blu}); line(160,'lowest f: D1 (collect the item)',{fill:C.dim,mono:false});}
  if(k===3){ar(2,0,2,1,C.mint,'m'); ar(2,1,2,2,C.mint,'m'); R(s,x0+2*cs+2,y0+2*cs+2,cs-4,cs-4,{fill:'none',stroke:C.mint,w:3});
    line(40,'level 2: nine more nodes',{fill:C.dim,mono:false}); line(70,'lowest f in the whole tree:'); line(96,'C1 → C2 → C3',{bold:true,fill:C.mint}); line(120,'g = 1 − 8 = −7'); line(142,'h = 1 + 3 + 1 = 5'); line(164,'f = −2',{bold:true,fill:C.mint});}
  if(k>=4){L(s,cx(0)+12,cy(2)+14,cx(0)+12,cy(3)-12,{stroke:C.grn,w:2.5,arrow:'g'}); L(s,cx(0)-12,cy(3)-12,cx(0)-12,cy(2)+14,{stroke:C.grn,w:2.5,arrow:'g'}); L(s,cx(0)-16,cy(1)-16,cx(0)+16,cy(1)+16,{stroke:C.pink,w:3}); L(s,cx(0)+16,cy(1)-16,cx(0)-16,cy(1)+16,{stroke:C.pink,w:3});
    line(40,'IDA*, limit f ≤ 8',{fill:C.dim,mono:false}); line(70,'1  expand C1      f 8'); line(92,'   B1 refused     f 20 > 8',{fill:C.pink}); line(114,'2  expand D1      f 0',{fill:C.grn}); line(136,'3  expand C1 again f 0',{fill:C.grn}); line(170,'CLOSED = {C1, D1, C1′}',{bold:true,fill:C.mint});}
};

/* ---------- 5. Uniform-cost search ---------- */
VIZ.ucs=function(k,n,host){
  const s=mkSvg(host,640,246); arrows(s);
  const P={A:[70,112],B:[210,52],C:[210,172],D:[380,52],E:[380,172],F:[540,96]};
  const E=[['A','B',3],['A','C',1],['B','D',3],['B','E',1],['C','E',2],['D','F',1],['E','F',3]];
  const ST=[{c:[],o:{A:0}},{c:['A'],o:{C:1,B:3}},{c:['A','C'],o:{B:3,E:3}},{c:['A','C','B'],o:{E:3,D:6}},{c:['A','C','B','E'],o:{D:6,F:6}},{c:['A','C','B','E','D','F'],o:{},path:['AC','CE','EF']}];
  const G0={A:0,C:1,B:3,E:3,D:6,F:6};
  const st=ST[Math.min(k,ST.length-1)];
  E.forEach(e=>{const a=P[e[0]],b=P[e[1]],dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy),on=st.path&&st.path.includes(e[0]+e[1]);
    L(s,a[0]+dx/d*22,a[1]+dy/d*22,b[0]-dx/d*26,b[1]-dy/d*26,{stroke:on?C.grn:C.dim,w:on?3.5:1.6,arrow:on?'g':true});
    T(s,(a[0]+b[0])/2-dy/d*12,(a[1]+b[1])/2+dx/d*12,e[2],{size:13,fill:on?C.grn:C.ink,bold:true});});
  Object.keys(P).forEach(nm=>{const p=P[nm],cl=st.c.includes(nm),op=nm in st.o;
    Ci(s,p[0],p[1],20,{fill:cl?'#0e3a3a':(op?'#3a2c10':C.panel),stroke:cl?C.mint:(op?C.amb:C.line),w:cl||op?2.5:1.5});
    T(s,p[0],p[1]+0.5,nm,{size:15,bold:true,fill:cl||op?C.ink:C.dim});
    if(cl) T(s,p[0],p[1]+(p[1]>100?34:-32),'g = '+G0[nm],{size:12,fill:C.mint,mono:true});
    else if(op) T(s,p[0],p[1]+(p[1]>100?34:-32),'g = '+st.o[nm],{size:12,fill:C.amb,mono:true,bold:true});});
  T(s,20,236,'teal = expanded (CLOSED)     amber = waiting (OPEN)',{anchor:'start',size:12,fill:C.dim});
  if(st.path) T(s,620,236,'cheapest path A → C → E → F = 6',{anchor:'end',size:12.5,fill:C.grn,bold:true});
};
