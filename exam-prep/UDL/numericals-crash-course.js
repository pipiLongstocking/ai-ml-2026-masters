/* Visuals for the UDL numericals crash course. Uses helpers from ../_shared/crash/crash.js */
function rng(seed){let s=seed;return ()=>{s=(s*1664525+1013904223)%4294967296;return s/4294967296;};}

window.pageViz=function(){
  /* ---------- 1. PCA: variance along a direction ---------- */
  (function(){
    const host=document.getElementById('v-pca'); if(!host) return;
    const r=rng(7), pts=[];
    for(let i=0;i<90;i++){const u=Math.sqrt(-2*Math.log(r()+1e-9)),a=2*Math.PI*r();
      const p=u*Math.cos(a)*Math.sqrt(6), q=u*Math.sin(a)*Math.sqrt(2);
      pts.push([(p-q)/Math.SQRT2,(p+q)/Math.SQRT2]);}
    const rd=readout(host);
    function draw(th){
      const s=mkSvg(host,640,300); arrows(s);
      const cx=190,cy=150,sc=26, t=th*Math.PI/180, c=Math.cos(t), sn=Math.sin(t);
      L(s,20,cy,360,cy,{stroke:C.line}); L(s,cx,14,cx,286,{stroke:C.line});
      T(s,352,cy+14,'x₁',{fill:C.dim,size:12}); T(s,cx+14,20,'x₂',{fill:C.dim,size:12});
      pts.forEach(p=>Ci(s,cx+p[0]*sc,cy-p[1]*sc,2.2,{fill:C.blu,stroke:'none'}));
      el('ellipse',{cx:cx,cy:cy,rx:Math.sqrt(6)*sc*1.6,ry:Math.sqrt(2)*sc*1.6,fill:'none',stroke:C.dim,'stroke-dasharray':'4 4',transform:'rotate(-45 '+cx+' '+cy+')'},s);
      L(s,cx-c*130,cy+sn*130,cx+c*130,cy-sn*130,{stroke:C.mint,w:3,arrow:'m'});
      const v=4+2*Math.sin(2*t);
      T(s,500,26,'spread along the arrow',{fill:C.dim,size:13});
      R(s,470,44,60,216,{fill:C.bg});
      const h=216*v/6.4; R(s,470,260-h,60,h,{fill:(Math.abs(v-6)<0.02||Math.abs(v-2)<0.02)?C.amb:C.mint,stroke:'none',rx:4});
      [[6,'6 = biggest (PC1)'],[2,'2 = smallest (PC2)']].forEach(m=>{const y=260-216*m[0]/6.4;L(s,462,y,538,y,{stroke:C.amb,dash:'3 3'});T(s,545,y,m[1],{anchor:'start',fill:C.amb,size:11.5});});
      T(s,500,278,fx(v,2),{bold:true,size:17,fill:C.ink});
      rd.innerHTML='direction = [cos '+th+'°, sin '+th+'°] = ['+fx(c,3)+', '+fx(sn,3)+']\nvariance along it = w·Σ·w = 4 + 2·sin(2×'+th+'°) = <b>'+fx(v,3)+'</b>'+
        (th===45?'\n→ this is the maximum. Direction [0.707, 0.707] is PC1 and 6 is its eigenvalue.':th===135?'\n→ this is the minimum. Direction [−0.707, 0.707] is PC2 and 2 is its eigenvalue.':'');
    }
    slider(host,'arrow angle (degrees)',0,180,5,20,draw); draw(20);
  })();

  /* ---------- 2. Laplace: total distance is smallest at the median ---------- */
  (function(){
    const host=document.getElementById('v-lap'); if(!host) return;
    const X=[2,3,5,8,10]; const rd=readout(host);
    const px=v=>50+v*45, S=m=>X.reduce((a,x)=>a+Math.abs(x-m),0), py=v=>292-(v-10)*5.2;
    function draw(m){
      const s=mkSvg(host,640,300);
      L(s,px(0),96,px(12),96,{stroke:C.dim}); for(let v=0;v<=12;v++){L(s,px(v),92,px(v),100,{stroke:C.dim});T(s,px(v),111,v,{fill:C.dim,size:11});}
      X.forEach((x,i)=>{const y=14+i*15; if(Math.abs(x-m)>0.01){R(s,Math.min(px(x),px(m)),y-6,Math.abs(px(x)-px(m)),12,{fill:C.pink,stroke:'none',rx:3});
        T(s,(px(x)+px(m))/2,y+0.5,fx(Math.abs(x-m),1).replace('.0',''),{size:11,fill:'#1a0508',bold:true});}
        L(s,px(x),y,px(x),96,{stroke:C.line,dash:'2 3',w:1}); Ci(s,px(x),96,6,{fill:C.blu,stroke:C.bg});});
      L(s,px(m),8,px(m),290,{stroke:C.mint,w:2}); T(s,px(m)+(m>10?-8:8),132,'μ = '+m,{fill:C.mint,bold:true,size:13,anchor:m>10?'end':'start'});
      let d='';for(let v=0;v<=12;v+=0.5){d+=(v?'L':'M')+px(v)+','+py(S(v))+' ';}
      el('path',{d:d,fill:'none',stroke:C.amb,'stroke-width':2.5},s);
      L(s,px(0),py(13),px(12),py(13),{stroke:C.grn,dash:'4 4',w:1}); T(s,px(12)+4,py(13),'13',{anchor:'start',fill:C.grn,size:12});
      T(s,px(0)-6,py(28),'28',{anchor:'end',fill:C.dim,size:11}); T(s,px(0)+6,150,'total distance  Σ|xᵢ − μ|',{anchor:'start',fill:C.amb,size:12});
      Ci(s,px(m),py(S(m)),6,{fill:C.amb,stroke:C.bg});
      const parts=X.map(x=>fx(Math.abs(x-m),1).replace('.0','')).join(' + ');
      rd.innerHTML='Σ|xᵢ − μ| = '+parts+' = <b>'+fx(S(m),1).replace('.0','')+'</b>'+(m===5?'   ← the smallest it can be. μ = 5 is the median.\nb̂ = 13 / 5 = <b>2.6</b>':'   (the smallest possible is 13, at μ = 5)');
    }
    slider(host,'μ (where the peak sits)',0,12,0.5,3,draw); draw(3);
  })();

  /* ---------- 3. Linear autoencoder: projection onto a line ---------- */
  (function(){
    const host=document.getElementById('v-lae'); if(!host) return;
    const P=[[0.5,-1.5],[-1.5,0.5],[1.5,-0.5],[-0.5,1.5]]; const rd=readout(host);
    function draw(th){
      const s=mkSvg(host,640,310); const cx=200,cy=155,sc=68,t=th*Math.PI/180,c=Math.cos(t),sn=Math.sin(t);
      for(let g=-2;g<=2;g++){L(s,cx+g*sc,20,cx+g*sc,290,{stroke:'#16223a',w:1});L(s,cx-2.5*sc+30,cy+g*sc,cx+2.5*sc-30,cy+g*sc,{stroke:'#16223a',w:1});}
      L(s,40,cy,360,cy,{stroke:C.line}); L(s,cx,16,cx,294,{stroke:C.line});
      L(s,cx-c*170,cy+sn*170,cx+c*170,cy-sn*170,{stroke:C.mint,w:2.5});
      let err=0,kept=0;
      P.forEach(p=>{const h=p[0]*c+p[1]*sn, qx=h*c, qy=h*sn; err+=(p[0]-qx)**2+(p[1]-qy)**2; kept+=h*h;
        L(s,cx+p[0]*sc,cy-p[1]*sc,cx+qx*sc,cy-qy*sc,{stroke:C.pink,dash:'4 3',w:2});
        Ci(s,cx+qx*sc,cy-qy*sc,4.5,{fill:C.mint,stroke:C.bg}); Ci(s,cx+p[0]*sc,cy-p[1]*sc,6.5,{fill:C.blu,stroke:C.bg});});
      err/=4; kept/=4;
      T(s,510,34,'per sample',{fill:C.dim,size:12});
      [['kept (variance on the line)',kept,C.mint,70],['lost (reconstruction error)',err,C.pink,150]].forEach(b=>{
        T(s,400,b[3],b[0],{anchor:'start',fill:b[2],size:12.5}); R(s,400,b[3]+12,220,22,{fill:C.bg});
        R(s,400,b[3]+12,220*b[1]/2.5,22,{fill:b[2],stroke:'none',rx:4}); T(s,400+220*b[1]/2.5+8,b[3]+24,fx(b[1],3),{anchor:'start',size:13,bold:true});});
      T(s,400,232,'kept + lost = 2.5 always',{anchor:'start',fill:C.dim,size:12});
      T(s,400,256,'W = ['+fx(c,3)+', '+fx(sn,3)+']',{anchor:'start',size:14,bold:true,mono:true});
      rd.innerHTML='line direction '+th+'°   W = ['+fx(c,4)+', '+fx(sn,4)+']   lost = <b>'+fx(err,3)+'</b>'+
        (th===135?'\n← the minimum. W = [−0.7071, 0.7071], the same line as [0.7071, −0.7071]. Lost = 0.5 = the small eigenvalue.':th===45?'\n← the worst possible line: it points across the cloud. Lost = 2.0 = the big eigenvalue.':'');
    }
    slider(host,'line angle (degrees)',0,180,5,60,draw); draw(60);
  })();

  /* ---------- 5. WaveNet taps ---------- */
  (function(){
    const host=document.getElementById('v-wav'); if(!host) return;
    const x=[1,2,3,4,5,6], w0=0.5, w1=1.0; let d=2, t=3; const rd=readout(host);
    const X=i=>120+(i+1)*62;  // i from -1..6
    function draw(){
      const s=mkSvg(host,640,250); arrows(s);
      T(s,46,60,'input x',{fill:C.dim,size:13}); T(s,46,190,'output y',{fill:C.dim,size:13});
      for(let i=-1;i<=6;i++){const ghost=i<1, v=ghost?0:x[i-1];
        const a=(i===t), b=(i===t-d);
        R(s,X(i)-24,38,48,44,{fill:a?'#0e3a3a':b?'#3a2c10':C.panel,stroke:a?C.mint:b?C.amb:(ghost?'#1b2742':C.line),w:a||b?2.5:1.5});
        T(s,X(i),60,v,{size:17,bold:true,fill:ghost?C.dim:C.ink}); T(s,X(i),24,'t='+i,{size:11,fill:ghost?'#4b5d82':C.dim});
        if(i>=1){const y=w0*x[i-1]+w1*((i-d)>=1?x[i-d-1]:0), on=i<=t;
          R(s,X(i)-24,168,48,44,{fill:i===t?'#16203f':C.panel,stroke:i===t?C.vio:C.line,w:i===t?2.5:1.5});
          T(s,X(i),190,on?y:'?',{size:16,bold:true,fill:on?(i===t?C.vio:C.ink):C.dim});}}
      L(s,X(t),84,X(t),164,{stroke:C.mint,w:2.5,arrow:'m'}); T(s,X(t)+8,126,'× '+w0,{anchor:'start',fill:C.mint,size:12.5});
      L(s,X(t-d),84,X(t)-10,164,{stroke:C.amb,w:2.5,arrow:'a'}); T(s,(X(t-d)+X(t))/2-14,116,'× '+w1.toFixed(1),{anchor:'end',fill:C.amb,size:12.5});
      T(s,320,236,'the two inputs are d = '+d+' step'+(d>1?'s':'')+' apart',{fill:C.dim,size:12.5});
      const past=(t-d)>=1?x[t-d-1]:0, y=w0*x[t-1]+w1*past;
      rd.innerHTML='y('+t+') = '+w0+'·x('+t+') + '+w1+'·x('+(t-d)+') = '+w0+'('+x[t-1]+') + '+w1+'('+past+') = <b>'+y+'</b>'+((t-d)<1?'   ← x('+(t-d)+') is before the start, so it is 0':'');
    }
    slider(host,'time step t',1,6,1,3,v=>{t=v;draw();});
    buttons(host,['dilation d = 2','dilation d = 1'],i=>{d=i===0?2:1;draw();},0); draw();
  })();
};

/* ---------- 4. RealNVP coupling layer (driven by the stepper) ---------- */
VIZ.nvp=function(k,n,host){
  const s=mkSvg(host,640,200); arrows(s);
  const box=(x,y,w,txt,on,col)=>{R(s,x,y,w,34,{fill:on?'#10233c':C.panel,stroke:on?(col||C.mint):C.line,w:on?2.2:1.5});T(s,x+w/2,y+17,txt,{size:13.5,bold:on,fill:on?C.ink:C.dim,mono:true});};
  box(14,18,70,'x₁ = 2',true,C.blu); box(14,128,70,'x₂ = 1',true,C.blu);
  L(s,84,35,330,35,{stroke:k>=1?C.mint:C.dim,w:2,arrow:k>=1?'m':true}); T(s,200,22,'copy',{fill:C.dim,size:11.5});
  box(336,18,96,k>=1?'z₁ = 2':'z₁ = ?',k>=1);
  L(s,49,52,49,70,{stroke:C.dim}); L(s,49,70,196,70,{stroke:C.dim}); L(s,120,70,120,84,{stroke:C.amb,arrow:'a'}); L(s,196,70,196,84,{stroke:C.amb,arrow:'a'});
  R(s,96,86,56,26,{fill:C.panel,stroke:C.amb}); T(s,124,99,k>=0?'s = 1.0':'s',{size:11.5,fill:C.amb,mono:true});
  R(s,170,86,56,26,{fill:C.panel,stroke:C.amb}); T(s,198,99,'t = 2.0',{size:11.5,fill:C.amb,mono:true});
  L(s,84,145,104,145,{stroke:C.dim,arrow:true}); box(106,128,84,'× e^s',k>=1,C.amb); L(s,190,145,208,145,{stroke:C.dim,arrow:true});
  box(210,128,60,'+ t',k>=1,C.amb); L(s,270,145,330,145,{stroke:k>=1?C.mint:C.dim,w:2,arrow:k>=1?'m':true});
  L(s,124,112,140,128,{stroke:C.amb,dash:'3 3'}); L(s,198,112,236,128,{stroke:C.amb,dash:'3 3'});
  box(336,128,96,k>=1?'z₂ = 4.718':'z₂ = ?',k>=1);
  const rows=[[2,'bell height at z:','p_Z = 3.155 × 10⁻⁷',C.vio],[3,'stretch factor:','|det J| = e^s = 2.718',C.amb],[4,'likelihood:','p_X = 8.577 × 10⁻⁷',C.grn]];
  rows.forEach((r,i)=>{const on=k>=r[0], y=30+i*56; R(s,456,y-18,172,46,{fill:on?'#10233c':C.bg,stroke:on?r[3]:'#1b2742',w:on?2:1,cls:(k===r[0]?'pop':'')});
    T(s,466,y-4,r[1],{anchor:'start',size:11.5,fill:on?r[3]:'#4b5d82'}); T(s,466,y+14,on?r[2]:'…',{anchor:'start',size:12.5,bold:true,fill:on?C.ink:'#4b5d82',mono:true});});
  if(k>=4){T(s,542,196,'p_X = p_Z × |det J|',{size:11.5,fill:C.dim});}
};

/* ---------- 6. Autoencoder network (driven by the stepper) ---------- */
VIZ.ae=function(k,n,host){
  const s=mkSvg(host,640,210); arrows(s);
  const N={x1:[80,55],x2:[80,155],h:[300,105],o1:[520,55],o2:[520,155]};
  const edge=(a,b,lab,on,col,lx,ly)=>{L(s,N[a][0]+26,N[a][1],N[b][0]-26,N[b][1],{stroke:on?col:C.line,w:on?3:1.5});
    T(s,lx,ly,lab,{size:12.5,fill:on?col:C.dim,bold:on,mono:true});};
  edge('x1','h',k>=6?'w₁: 0 → 0.0236':'w₁ = 0',k>=6,C.grn,204,46);
  edge('x2','h','w₂ = 1',false,C.dim,186,150);
  edge('h','o1',k>=5?'w₃: 1 → 1.0472':'w₃ = 1',k>=5,C.grn,396,46);
  edge('h','o2','w₄ = 0',false,C.dim,410,150);
  const node=(id,l1,l2,on,col)=>{Ci(s,N[id][0],N[id][1],26,{fill:on?'#10233c':C.panel,stroke:on?col:C.line,w:on?2.5:1.5});
    T(s,N[id][0],N[id][1]-(l2?7:0),l1,{size:12,fill:on?C.ink:C.dim,bold:true}); if(l2) T(s,N[id][0],N[id][1]+9,l2,{size:11.5,fill:col,mono:true});};
  node('x1','x₁','1',true,C.blu); node('x2','x₂','0',true,C.blu);
  node('h','h',k>=1?'0.5':'?',k>=1,C.mint); node('o1','o₁',k>=2?'0.6225':'?',k>=2,C.mint); node('o2','o₂',k>=2?'0.5':'?',k>=2,C.mint);
  T(s,598,55,'target 1',{size:11,fill:C.dim}); T(s,598,155,'target 0',{size:11,fill:C.dim});
  if(k>=4){T(s,520,18,'δ₁ = −0.3775',{size:12,fill:C.pink,mono:true,bold:true}); T(s,520,194,'δ₂ = +0.5',{size:12,fill:C.pink,mono:true,bold:true});}
  if(k>=6){T(s,300,148,'δ_h = −0.0944',{size:12,fill:C.pink,mono:true,bold:true}); L(s,490,70,330,98,{stroke:C.pink,dash:'4 3',arrow:'p'});}
  if(k>=3){R(s,236,172,128,30,{fill:'#10233c',stroke:C.amb}); T(s,300,187,'loss = 1.1672',{size:13,fill:C.amb,bold:true,mono:true});}
};

/* ---------- 8. Transposed convolution stamps (driven by the stepper) ---------- */
VIZ.tconv=function(k,n,host){
  const s=mkSvg(host,640,230);
  const I=[[25,60],[10,30]], F=[[1,0,-1],[1,0,-1],[1,0,-1]], pos=[[0,0],[0,2],[2,0],[2,2]], pix=[25,60,10,30];
  const O=[...Array(5)].map(()=>Array(5).fill(0));
  for(let q=0;q<k&&q<4;q++){for(let i=0;i<3;i++)for(let j=0;j<3;j++)O[pos[q][0]+i][pos[q][1]+j]+=pix[q]*F[i][j];}
  T(s,70,22,'input',{fill:C.dim,size:12.5});
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){const idx=i*2+j,on=(k>=1&&idx===k-1);
    R(s,26+j*46,36+i*46,42,42,{fill:on?'#3a2c10':C.panel,stroke:on?C.amb:C.line,w:on?2.5:1.5}); T(s,47+j*46,57+i*46,I[i][j],{size:15,bold:true,fill:on?C.amb:C.ink});}
  T(s,70,150,'kernel',{fill:C.dim,size:12.5});
  for(let i=0;i<3;i++)for(let j=0;j<3;j++){R(s,32+j*26,160+i*20,24,18,{fill:C.panel,rx:3,w:1});T(s,44+j*26,169+i*20,F[i][j],{size:11,fill:C.dim});}
  T(s,400,14,k===0?'output: 5 × 5, all zeros to begin':'output after stamp '+Math.min(k,4)+' of 4',{fill:C.dim,size:12.5});
  const x0=250,y0=26,cw=60,ch=38;
  for(let i=0;i<5;i++)for(let j=0;j<5;j++){
    const q=k-1, inStamp=(k>=1&&k<=4&&i>=pos[q][0]&&i<pos[q][0]+3&&j>=pos[q][1]&&j<pos[q][1]+3);
    R(s,x0+j*cw,y0+i*ch,cw-4,ch-4,{fill:inStamp?'#3a2c10':C.panel,stroke:inStamp?C.amb:C.line,w:inStamp?2:1.2,cls:inStamp?'pop':''});
    T(s,x0+j*cw+(cw-4)/2,y0+i*ch+(ch-4)/2,O[i][j],{size:15,bold:O[i][j]!==0,fill:O[i][j]===0?'#4b5d82':(inStamp?C.amb:C.ink)});}
};
