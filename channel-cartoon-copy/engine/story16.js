// Video 16 cartoon: "copy any skill by watching it once". TOI look: painted set plates + flat-lit ball people.
// Timed to voice/CARTOON_final.mp3 (take 2 Whisper segments). One shot per row: [start, set, fn(u,d,t)].
import {THREE,mat,lin} from './engine.js';import {tp,plate,blob} from './toi.js';import {V} from './ball.js';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ez=x=>{x=cl(x);return x*x*(3-2*x);},lp=(a,b,u)=>a+(b-a)*u,PI=Math.PI;
const img=s=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=e;i.src=s;});
const SETS=['gym','bedroom','kitchen','chess','fair','stage','living'],FLOOR={gym:0x168079,bedroom:0x7a4c2a,kitchen:0x8c4a32,chess:0xa9a294,fair:0x5f5a33,stage:0x5e3b20,living:0x6e4226};
// speech windows (global s) for mouth flaps: [who, start, end]
const SAY=[['max',23.88,24.38],['max',83.06,83.38],['max',83.94,84.58],['sami',122.4,123.44],['gpa',125.2,126.0],['gpa',126.58,126.86]];
const talk=(k,t)=>{for(const[w,a,b]of SAY)if(w===k&&t>a&&t<b)return .35+.35*Math.abs(Math.sin((t-a)*17));return 0;};
let A,PR,PL,BL,S0;
export async function build(){const s=new THREE.Scene();
 A={sami:tp({hood:0xf28a1e,hood2:0xd06a0c,pants:0x5f6577,fid:.100}),
  coach:tp({kind:'cap',hair:0x6c3fb5,hood:0x7a4fd0,hood2:0x5d39ad,pants:0x7a4fd0,fid:.1012}),
  max:tp({kind:'cap',hair:0xe0332c,hood:0x2c4a8c,hood2:0x1f3770,pants:0x2b2f3a,fid:.1024}),
  mom:tp({kind:'mom',hair:0x6b3f22,hood:0x2f9a93,hood2:0x24807a,pants:0x43507e,fid:.1036}),
  gpa:tp({hair:0xe8e4da,hood:0x8a5a3a,hood2:0x6e4429,pants:0x4b4f5c,fid:.1048},1),
  cook:tp({kind:'mom',hair:0x2a2230,hood:0xf4f1ea,hood2:0xd9d4c8,pants:0x3d3f4a,apron:0xffffff,fid:.1060}),
  jug:tp({kind:'cap',hair:0x2fa876,hood:0xe9483b,hood2:0xb8352b,pants:0x2fa876,fid:.1072}),
  pian:tp({hair:0x3a2418,hood:0x24304f,hood2:0x18213a,pants:0x24304f,fid:.1084}),
  f1:tp({kind:'mom',hair:0xc98a3a,hood:0xef7fa8,hood2:0xc9607f,pants:0x5b6b8c,fid:.1090}),
  f2:tp({hair:0x1f1a24,hood:0x3f8fd0,hood2:0x2f6fa8,pants:0x2c3557,fid:.0990}),
  f3:tp({kind:'cap',hair:0xffc93c,hood:0x8a63d2,hood2:0x6a48b0,pants:0x3d3f4a,fid:.1096})};
 for(const k in A)s.add(A[k].root);
 BL={};for(const k in A){BL[k]=blob(0x000000);s.add(BL[k]);}
 PL={};for(const k of SETS){PL[k]=plate(await img(`assets/bg/${k}.jpg`));s.add(PL[k]);}
 const m=(c,o={})=>mat({c,...o}),add=(g,mm)=>{const q=new THREE.Mesh(g,mm);s.add(q);return q;},grp=()=>{const g=new THREE.Group();s.add(g);return g;};
 PR={};
 {const g=grp();const a=new THREE.Mesh(new THREE.CylinderGeometry(.028,.028,.07,16),m(0xc8ccd6));a.rotation.z=PI/2;g.add(a);const b=new THREE.Mesh(new THREE.TorusGeometry(.02,.006,8,16),m(0xe0332c));b.position.x=-.05;g.add(b);PR.whistle=g;}
 {const g=new THREE.PlaneGeometry(.78,.56,16,12);PR.sheet=add(g,m(0xf6f2ea));PR.sheet.userData.base=g.attributes.position.array.slice();}
 PR.square=add(new THREE.BoxGeometry(.30,.06,.30),m(0xf6f2ea));
 {const g=grp();const p=new THREE.Mesh(new THREE.CylinderGeometry(.13,.11,.03,24),m(0x2b2b33));g.add(p);const h=new THREE.Mesh(new THREE.BoxGeometry(.16,.02,.03),m(0x2b2b33));h.position.x=-.2;g.add(h);PR.pan=g;}
 PR.cakes=[];for(let i=0;i<14;i++){const c=add(new THREE.CylinderGeometry(.075,.075,.02,20),m(0xe8a33c,{c2:0xc9781f}));PR.cakes.push(c);}
 PR.stack=add(new THREE.CylinderGeometry(.09,.09,.30,24),m(0xe8a33c));
 {const g=grp();const t=new THREE.Mesh(new THREE.BoxGeometry(.9,.05,.6),m(0x9a6a3c));t.position.y=.55;g.add(t);for(const[x,z]of[[-.4,-.25],[.4,-.25],[-.4,.25],[.4,.25]]){const l=new THREE.Mesh(new THREE.BoxGeometry(.05,.55,.05),m(0x7a5230));l.position.set(x,.275,z);g.add(l);}
  const cv=document.createElement('canvas');cv.width=cv.height=256;const c2=cv.getContext('2d');for(let i=0;i<8;i++)for(let j=0;j<8;j++){c2.fillStyle=(i+j)%2?'#5d3a22':'#f1dfb8';c2.fillRect(i*32,j*32,32,32);}const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;
  const b=new THREE.Mesh(new THREE.BoxGeometry(.4,.025,.4),mat({map:tx,kind:1,emi:.2}));b.position.y=.59;g.add(b);
  for(let i=0;i<10;i++){const pc=new THREE.Mesh(new THREE.CylinderGeometry(.014,.02,.06,12),m(i<5?0xf7f2e6:0x23202a));pc.position.set(-.15+(i%5)*.075,.63,i<5?-.15:.15);g.add(pc);}PR.table=g;}
 {const g=grp();const c=new THREE.Mesh(new THREE.CylinderGeometry(.06,.03,.1,20),m(0xffc93c));c.position.y=.05;g.add(c);const b=new THREE.Mesh(new THREE.CylinderGeometry(.03,.04,.04,16),m(0xd4a020));g.add(b);PR.trophy=g;}
 PR.apples=[];for(let i=0;i<5;i++)PR.apples.push(add(new THREE.SphereGeometry(.045,16,12),m(0xe0332c)));
 {const g=grp();const b=new THREE.Mesh(new THREE.SphereGeometry(.06,16,12),m(0xf2b631));b.scale.set(1,1.35,1);g.add(b);const t=new THREE.Mesh(new THREE.ConeGeometry(.04,.09,8),m(0x2fa876));t.position.y=.1;g.add(t);PR.pine=g;}
 {const g=grp();const b=new THREE.Mesh(new THREE.BoxGeometry(1.0,.95,.42),m(0x6b3f22));b.position.y=.475;g.add(b);const k=new THREE.Mesh(new THREE.BoxGeometry(.92,.04,.18),m(0xfaf6ec));k.position.set(0,.64,.27);g.add(k);const s2=new THREE.Mesh(new THREE.BoxGeometry(1.0,.06,.24),m(0x5a3420));s2.position.set(0,.6,.25);g.add(s2);
  for(let i=0;i<9;i++){const bk=new THREE.Mesh(new THREE.BoxGeometry(.03,.02,.1),m(0x1f1a24));bk.position.set(-.4+i*.1,.665,.24);g.add(bk);}PR.piano=g;}
 {const g=grp();const p=new THREE.Mesh(new THREE.BoxGeometry(.5,.32,.04),m(0x8a5a3a));p.position.y=.55;g.add(p);PR.bench=g;}
 S0=s;return{s};}
const hideAll=()=>{for(const k in A){A[k].root.visible=false;BL[k].visible=false;}for(const k in PL)PL[k].visible=false;for(const k in PR){const v=PR[k];(Array.isArray(v)?v:[v]).forEach(q=>q.visible=false);}};
// place an actor: pose + blob. o.face may get a mouth flap.
let Tg=0;
function P(k,o={}){const c=A[k];c.root.visible=true;const f={...(o.face||{})};const tk=talk(k,Tg);if(tk)f.open=tk;c.pose({breath:Tg*2.6,...o,face:f});if(o.noblob)return c;const b=BL[k];b.visible=true;b.position.set(o.x??0,.003,o.z??0);b.scale.setScalar((o.s??1)*(1-.5*cl((o.y??0)/1.2)));return c;}
function W(k,t,o={}){const c=A[k];c.root.visible=true;c.walk(t,{...o,hip:.30+.018*Math.abs(Math.sin(t*(o.rate??8)))});const f={...(o.face||{})};c.toi(f);const b=BL[k];b.visible=true;b.position.set(o.x??0,.003,o.z??0);return c;}
// backflip at u in 0..1 around a centre h above the feet. yaw .. facing.
function flip(k,u,o={}){const h=.6,yaw=o.yaw??PI/2,th=u<.18?0:u>.86?-2*PI:-2*PI*ez((u-.18)/.68),air=u<.18||u>.86?0:Math.sin(PI*(u-.18)/.68)*(o.jump??.55);
 const sq=u<.18?1-.25*Math.sin(PI*u/.18):u>.86?1-.22*Math.sin(PI*(u-.86)/.14):1,tuck=u>.25&&u<.8?Math.sin(PI*(u-.25)/.55):0;
 const y0=h+air,dx=h*Math.sin(th)*Math.sin(yaw),dz=h*Math.sin(th)*Math.cos(yaw);
 const x=(o.x??0)-dx,z=(o.z??0)-dz,y=y0-h*Math.cos(th);
 P(k,{x,z,y,yaw,pitch:th,s:o.s,sq,hip:.30-.06*tuck-(1-sq)*.3,FL:[.088,.2*tuck,.17*tuck],FR:[-.088,.2*tuck,.17*tuck],L:tuck?[.16,.38,.18]:u<.18?[.2,.4,-.2]:[.28,1.0,0],R:tuck?[-.16,.38,.18]:u<.18?[-.2,.4,-.2]:[-.28,1.0,0],face:o.face,noblob:1});
 const b=BL[k];b.visible=true;b.position.set(o.x??0,.003,o.z??0);b.scale.setScalar(1-.6*cl(air/.8));}
const UP={L:[.28,1.02,.05],R:[-.28,1.02,.05]},HOLD={L:[.14,.62,.26],R:[-.14,.62,.26]},SHRUG={L:[.30,.74,.12],R:[-.30,.74,.12]},CROUCH={hip:.22,lean:[.3,0],L:[.22,.36,-.2],R:[-.22,.36,-.2]};
// cameras: wide, medium, close, extreme on a subject at (x,z)
const W_=(x=0,z=0,p=0)=>[x+p*.3,.8,z+3.5-p*.3,x,.64,z,30],M_=(x=0,z=0,p=0)=>[x+.12,.92,z+2.05-p*.2,x,.78,z,28],C_=(x=0,z=0,p=0)=>[x+.06,1.0,z+1.55-p*.15,x,.96,z,26],X_=(x=0,z=0,p=0)=>[x,1.02,z+1.12-p*.12,x,1.0,z,24];
const D=127.6;export const DURATION=D;
// ---- shots ----
const SH=[
 [0,'gym',(u,d)=>{P('sami',{x:0,face:{lid:.52,lookX:0,smirk:.35}});return{c:C_(0,0,u/d),z:1.5};}],
 [2.6,'gym',(u,d)=>{P('sami',{x:0,face:{lid:.6,lookX:.5,smirk:.1},...SHRUG,head:[0,0,.12*ez(u/.5)]});return{c:M_(0,0,u/d),z:1.25,ox:.05};}],
 [5.9,'gym',(u,d)=>{P('coach',{x:.55,z:-.3,yaw:-.4,s:1.18,face:{lid:.4,lookX:-.5}});P('sami',{x:-.45,yaw:.35,face:{lid:.5,lookX:.5}});return{c:W_(0,0,u/d)};}],
 [8.9,'gym',(u,d)=>{const f=cl((u-.3)/1.4);if(f<=0||f>=1)P('coach',{x:0,z:-.2,yaw:PI/2,s:1.18,face:{lid:.35,smirk:.5},...(f>=1?UP:{})});else flip('coach',f,{x:0,z:-.2,s:1.18,face:{lid:.3,smirk:.6}});P('sami',{x:-.9,z:.3,yaw:.6,face:{lid:.45,lookX:.6}});return{c:W_(0,0,u/d),z:1.05};}],
 [11.8,'gym',(u,d)=>{P('coach',{x:0,s:1.18,...UP,face:{lid:.3,smirk:.7}});return{c:M_(0,0,u/d),z:1.3};}],
 [12.4,'gym',(u,d)=>{P('sami',{x:0,yaw:.25,face:{lid:.45,lookX:.7}});return{c:C_(0,0,u/d),z:1.5,ox:-.1};}],
 [13.3,'gym',(u,d)=>{P('sami',{x:0,face:{lid:lp(.45,.15,ez(u/.4)),lookX:0,wide:u>.3&&u<.9?.5:0}});return{c:X_(0,0,u/d),z:1.8};}],
 [15.5,'gym',(u,d)=>{P('sami',{x:0,yaw:PI/2,...CROUCH,face:{lid:.5}});return{c:W_(0,0,u/d),z:1.1};}],
 [16.7,'gym',(u,d)=>{const f=cl(u/1.5);if(f>=1)P('sami',{x:0,yaw:PI/2,...UP,face:{lid:.5,smirk:.2}});else flip('sami',f,{x:0,face:{lid:.5}});return{c:W_(0,0,u/d*.5),z:1.1};}],
 [18.6,'gym',(u,d)=>{P('sami',{x:0,face:{lid:.55,smirk:.15}});return{c:[.05,.35,1.6,0,.25,0,28],z:1.4,oy:-.12};}],
 [19.45,'gym',(u,d)=>{const c=P('coach',{x:0,s:1.18,face:{lid:0,wide:1,open:.6,lookX:-.3}});const w=PR.whistle;w.visible=true;const fall=cl(u/.45);w.position.set(.05,lp(1.04*1.18,.02,fall*fall),.32);w.rotation.z=u*6;return{c:C_(0,0,u/d),z:1.5};}],
 [21.2,'gym',(u,d)=>{W('max',u,{x:lp(1.6,.6,ez(u/1.6)),yaw:-PI/2,face:{lid:.45,smirk:.6}});P('sami',{x:-.5,yaw:.4,face:{lid:.5,lookX:.6}});return{c:W_(0,0,u/d)};}],
 [23.7,'gym',(u,d)=>{P('max',{x:0,lean:[-.12,0],L:[.25,.5,.15],R:[-.2,.62,.2],face:{lid:.55,smirk:.7,browA:-.2}});return{c:C_(0,0,u/d),z:1.5,ox:.1};}],
 // that night: bedroom, mom vs fitted sheet
 [25.0,'bedroom',(u,d)=>{P('mom',{x:.35,yaw:-.2,...HOLD,face:{lid:.3,lookY:.4,browA:.4}});sheet(u,.35,0,1,-.2);P('sami',{x:-.75,yaw:.5,face:{lid:.5,lookX:.6}});return{c:W_(0,0,u/d),z:1.02};}],
 [27.6,'bedroom',(u,d)=>{P('mom',{x:0,...HOLD,head:[0,.2*Math.sin(u*3),0],face:{lid:.1,wide:.5,browA:.8,open:.2}});sheet(u*2.2,0,0,1.6,0);return{c:M_(0,0,u/d),z:1.3};}],
 [31.1,'bedroom',(u,d)=>{P('sami',{x:0,...HOLD,face:{lid:.5,smirk:.25}});const q=PR.square;q.visible=true;q.position.set(0,.64,.3);q.scale.set(1,1,1);return{c:M_(0,0,u/d),z:1.3,ox:.05};}],
 [32.4,'bedroom',(u,d)=>{const q=PR.square;q.visible=true;q.position.set(0,.64,.3);q.rotation.y=u*.4;P('sami',{x:0,...HOLD,face:{lid:.5}});return{c:[0,.82,1.0,0,.64,.3,26],z:1.6,oy:.1};}],
 [33.6,'bedroom',(u,d)=>{const sit=ez(u/1.2);P('mom',{x:.3,yaw:-.25,hip:.30-.2*sit,FL:[.1,0,.36*sit],FR:[-.1,0,.36*sit],L:[.2,.45,.12],R:[-.2,.45,.12],face:{lid:.6,lookX:-.3}});P('sami',{x:-.45,yaw:.3,...HOLD,face:{lid:.5}});const q=PR.square;q.visible=true;q.position.set(-.42,.64,.3);return{c:W_(0,0,u/d),z:1.05};}],
 // friday: kitchen, pancakes
 [36.2,'kitchen',(u,d)=>{P('cook',{x:.35,yaw:-.2,L:[.22,.62,.3],R:[-.2,.42,.05],face:{lid:.4,smirk:.3}});pan(.42,.32,u,1);P('sami',{x:-.7,yaw:.45,face:{lid:.5,lookX:.6,lookY:.3}});return{c:W_(0,0,u/d),z:1.05};}],
 [39.4,'kitchen',(u,d)=>{P('sami',{x:0,L:[.22,.62,.3],R:[-.22,.62,.3],face:{lid:.5,lookY:-.6,smirk:.2}});pan(.08,.32,u,6);pan2(-.08,.32);return{c:M_(0,0,u/d),z:1.3};}],
 [41.0,'kitchen',(u,d)=>{P('sami',{x:0,face:{lid:.55,smirk:.3}});const s=PR.stack;s.visible=true;s.position.set(.28,.15,.25);return{c:[.1,.4,1.8,0,.35,0,30],z:1.2,oy:-.1};}],
 // chess club
 [42.4,'chess',(u,d)=>{P('max',{x:.2,yaw:-.2,L:[.2,.7,.15],R:[-.24,.45,.05],face:{lid:.5,smirk:.5}});const tr=PR.trophy;tr.visible=true;tr.position.set(.36,.70,.18);P('sami',{x:-.7,yaw:.4,face:{lid:.5,lookX:.6}});return{c:W_(0,0,u/d),z:1.02};}],
 [45.0,'chess',(u,d)=>{P('max',{x:0,L:[.2,.7,.15],face:{lid:.55,smirk:.7,lookX:-.2}});const tr=PR.trophy;tr.visible=true;tr.position.set(.16,.70,.18);return{c:C_(0,0,u/d),z:1.5,ox:-.1};}],
 [46.8,'chess',(u,d)=>{table(0,-.1);P('max',{x:.62,z:-.1,yaw:-PI/2,L:[.2,.6,.25],face:{lid:.3,lookX:-.6,lookY:.5}});P('f2',{x:-.62,z:-.1,yaw:PI/2,face:{lid:.2,lookX:.6,lookY:.5,browA:.5}});P('sami',{x:.05,z:-.75,face:{lid:.5,lookY:.6}});return{c:[.0,1.55,2.1,0,.6,-.2,30],z:1.15};}],
 [48.7,'chess',(u,d)=>{P('sami',{x:0,face:{lid:.35,lookY:.4}});return{c:X_(0,0,u/d),z:1.8};}],
 [49.8,'chess',(u,d)=>{table(0,-.1);P('max',{x:.62,z:-.1,yaw:-PI/2,face:{lid:.1,wide:.6,lookX:-.6,lookY:.5,open:u>1.6?.3:0}});P('sami',{x:-.62,z:-.1,yaw:PI/2,L:[.25,.62,.3],face:{lid:.55,lookX:.6,lookY:.4}});return{c:[0,1.75,2.7,0,.55,-.1,30],z:1.05};}],
 [52.8,'chess',(u,d)=>{P('max',{x:0,lean:[.1,0],face:{lid:.2,browA:.8,lookX:-.4}});return{c:C_(0,0,u/d),z:1.5};}],
 [55.5,'chess',(u,d)=>{P('sami',{x:0,face:{lid:.55,smirk:.1,lookX:.3}});return{c:C_(0,0,u/d),z:1.5,ox:.1};}],
 [57.0,'chess',(u,d)=>{table(0,-.1);P('max',{x:.62,z:-.1,yaw:-PI/2,...(u>.6?UP:{}),face:{lid:.3,smirk:.6}});P('sami',{x:-.62,z:-.1,yaw:PI/2,face:{lid:.6,lookX:.6,smirk:.1}});return{c:[0,1.75,2.7,0,.55,-.1,30],z:1.05};}],
 [58.9,'chess',(u,d)=>{P('max',{x:0,face:{lid:lp(.3,.65,ez(u/.6)),smirk:-.2,lookX:-.5,browA:.3}});return{c:X_(0,0,u/d),z:1.8,ox:-.1};}],
 // the fair
 [59.9,'fair',(u,d)=>{fairCrowd(u);P('max',{x:.2,z:.2,face:{lid:.4,smirk:.4}});return{c:W_(0,0,u/d),z:1.0};}],
 [62.5,'fair',(u,d)=>{P('max',{x:.1,...UP,face:{lid:.3,smirk:.6}});return{c:M_(0,0,u/d),z:1.3,ox:.1};}],
 [64.4,'fair',(u,d)=>{P('max',{x:.45,yaw:-.3,face:{lid:.25,lookX:-.7,browA:.5}});W('sami',u,{x:lp(-1.5,-.4,ez(u/.8)),yaw:PI/2,face:{lid:.55}});return{c:W_(0,0,u/d),z:1.05};}],
 [65.5,'fair',(u,d)=>{fairCrowd(u);P('jug',{x:.1,L:[.25,.66,.25],R:[-.25,.66,.25],face:{lid:.3,lookY:.7}});juggle(.1,.25,u,3,1.15);P('sami',{x:-.8,yaw:.5,face:{lid:.5,lookX:.6,lookY:.5}});return{c:W_(0,0,u/d),z:1.02};}],
 [67.7,'fair',(u,d)=>{P('sami',{x:0,face:{lid:.4,lookX:.4,lookY:.5}});return{c:X_(0,0,u/d),z:1.8,ox:-.1};}],
 [68.7,'fair',(u,d)=>{P('sami',{x:0,L:[.25,.66,.25],R:[-.25,.66,.25],face:{lid:.5,lookY:.6}});juggle(0,.25,u,5,1.35);return{c:M_(0,0,u/d),z:1.3};}],
 [70.1,'fair',(u,d)=>{P('sami',{x:0,L:[.25,.66,.25],R:[-.25,.66,.25],face:{lid:.55,lookY:.6,smirk:.2}});juggle(0,.25,u+1,5,1.35,1);return{c:[0,.95,2.4,0,.95,0,30],z:1.3,oy:.08};}],
 // piano stage
 [71.6,'stage',(u,d)=>{piano(0,-.1);P('pian',{x:0,z:.35,yaw:PI,...keys(u,1),face:{lid:.3}});P('sami',{x:-.9,z:.6,yaw:.9,face:{lid:.5,lookX:.6}});return{c:W_(0,.3,u/d),z:1.02};}],
 [73.7,'stage',(u,d)=>{P('sami',{x:0,face:{lid:.35,lookX:-.3,lookY:-.4}});return{c:C_(0,0,u/d),z:1.5};}],
 [75.1,'stage',(u,d)=>{piano(0,-.1);P('sami',{x:0,z:.35,yaw:PI-.8,...keys(u,u>1.2?2.4:1),face:{lid:.5}});return{c:[1.7,1.0,.55,0,.8,.15,30],z:1.3,ox:.12};}],
 [77.2,'stage',(u,d)=>{piano(0,-.1);P('sami',{x:0,z:.35,yaw:PI+.8,...keys(u,.45),head:[0,0,.1*Math.sin(u*2)],face:{lid:.9,smirk:.3}});return{c:[-1.7,1.05,.6,0,.8,.15,30],z:1.3,ox:-.12};}],
 [79.8,'fair',(u,d)=>{fairCrowd(0,1);return{c:W_(0,0,u/d),z:1.0};}],
 [81.6,'fair',(u,d)=>{W('max',u,{x:lp(1.3,.45,ez(u/1.3)),yaw:-PI/2,face:{lid:.55,smirk:-.2}});P('sami',{x:-.45,yaw:.3,face:{lid:.5,lookX:.6}});return{c:W_(0,0,u/d),z:1.1};}],
 [82.9,'fair',(u,d)=>{P('max',{x:0,face:{lid:.55,lookX:-.4,smirk:-.25,browA:.2}});return{c:C_(0,0,u/d),z:1.5,ox:.1};}],
 [84.6,'fair',(u,d)=>{P('sami',{x:0,L:[.08,.86,.25],face:{lid:.45,lookX:-.3,lookY:.6}});return{c:C_(0,0,u/d),z:1.5,ox:-.1};}],
 [86.5,'fair',(u,d)=>{P('sami',{x:0,face:{lid:.6,lookX:-.5,smirk:-.15}});return{c:M_(0,0,u/d),z:1.25};}],
 // afternoon: Sami watches Max try
 [90.3,'living',(u,d)=>{P('sami',{x:-.7,yaw:.5,face:{lid:.45,lookX:.6}});P('max',{x:.35,yaw:-.2,L:[.25,.66,.25],R:[-.25,.66,.25],face:{lid:.2,lookY:.6,browA:.6}});juggle(.35,.25,u*.7,3,1.0,0,1);return{c:W_(0,0,u/d),z:1.02};}],
 [93.6,'living',(u,d)=>{P('max',{x:0,L:[.25,.62,.25],R:[-.25,.62,.25],face:{lid:.1,wide:.4,lookY:-.6,browA:.7}});drop(0,.25,u);return{c:M_(0,0,u/d),z:1.25};}],
 [95.1,'chess',(u,d)=>{table(0,-.1);P('max',{x:.62,z:-.1,yaw:-PI/2,lean:[.15,0],face:{lid:.35,browA:.9,lookY:.6}});P('sami',{x:-.62,z:-.1,yaw:PI/2,face:{lid:.55,lookX:.6}});return{c:[0,1.75,2.7,0,.55,-.1,30],z:1.05};}],
 [96.6,'living',(u,d)=>{const g=ez(u/.8);P('max',{x:0,y:lp(-.25,0,g),hip:lp(.2,.3,g),...(u>.8?{L:[.25,.66,.25],R:[-.25,.66,.25]}:CROUCH),face:{lid:.25,browA:.9,smirk:-.1}});return{c:M_(0,0,u/d),z:1.25};}],
 [98.3,'living',(u,d)=>{P('sami',{x:0,face:{lid:.35,smirk:.2,lookX:.4}});return{c:X_(0,0,u/d),z:1.8};}],
 // next morning: the 7 tries
 [100.9,'gym',(u,d)=>{P('max',{x:.4,yaw:-.3,face:{lid:.3,browA:.6}});P('sami',{x:-.45,yaw:.3,face:{lid:.5,lookX:.6}});P('coach',{x:1.3,z:-.6,yaw:-.6,s:1.18,face:{lid:.4,lookX:-.6}});return{c:W_(0,0,u/d),z:1.02};}],
 [103.3,'gym',(u,d)=>{P('max',{x:0,yaw:PI/2,...CROUCH,face:{lid:.2,browA:.8}});return{c:M_(0,0,u/d),z:1.25};}],
 [104.9,'gym',(u,d)=>{const f=cl(u/.7);P('max',{x:lp(-.2,.25,f),yaw:PI/2,pitch:PI/2*ez(f),y:.05*Math.sin(PI*f),face:{lid:0,wide:1,open:.5}});return{c:W_(0,0,u/d),z:1.1};}],
 [106.4,'gym',(u,d)=>{const g=ez(u/.7);P('max',{x:.2,yaw:PI/2,pitch:PI/2*(1-g),face:{lid:.4,browA:.8}});return{c:W_(0,0,u/d),z:1.1};}],
 [107.4,'gym',(u,d)=>{const f=cl(u/1.1);if(f>=1)P('max',{x:0,yaw:PI/2,pitch:-PI/2,y:.15,face:{lid:.3}});else flip('max',f*.8,{x:0,face:{lid:.2,browA:.8}});return{c:W_(0,0,u/d),z:1.1};}],
 [108.7,'gym',(u,d)=>{const f=cl(u/2.0);if(f>=1)P('max',{x:0,yaw:PI/2,...UP,face:{lid:.1,wide:.6,smirk:.8,open:.3}});else flip('max',f,{x:0,face:{lid:.2,browA:.8}});return{c:W_(0,0,u/d*.5),z:1.1};}],
 [110.9,'gym',(u,d)=>{P('max',{x:0,...UP,face:{lid:.1,wide:.6,smirk:.8,open:.4}});return{c:C_(0,0,u/d),z:1.5};}],
 [111.5,'gym',(u,d)=>{P('coach',{x:0,s:1.18,face:{lid:0,wide:1,open:.6,lookX:.3}});const w=PR.whistle;w.visible=true;const fall=cl(u/.45);w.position.set(.05,lp(1.04*1.18,.02,fall*fall),.32);w.rotation.z=u*6;return{c:C_(0,0,u/d),z:1.5,ox:.1};}],
 [113.1,'gym',(u,d)=>{P('max',{x:.38,yaw:-.25,...UP,face:{lid:.2,smirk:.8}});P('sami',{x:-.38,yaw:.25,face:{lid:.5,smirk:.3,lookX:.6}});return{c:M_(0,0,u/d),z:1.2};}],
 // that evening: grandpa and the fitted sheet
 [114.4,'kitchen',(u,d)=>{W('sami',u,{x:lp(-1.4,-.6,ez(u/1.4)),yaw:PI/2,face:{lid:.5}});P('gpa',{x:.45,yaw:-.3,...HOLD,face:{lid:.55,lookX:-.3}});sheet(u,.45,0,1,-.3);return{c:W_(0,0,u/d),z:1.02};}],
 [116.2,'kitchen',(u,d)=>{P('gpa',{x:0,...HOLD,face:{lid:.55,lookX:.2}});sheet(u*1.3,0,0,.6,0);return{c:M_(0,0,u/d),z:1.25};}],
 [117.5,'kitchen',(u,d)=>{const f=ez(u/1.4);P('gpa',{x:0,...HOLD,face:{lid:.6,lookX:.5}});if(f<1)sheet(u*1.5,0,0,1-f*.8,0,1-f*.6);const q=PR.square;q.visible=f>.85;q.position.set(0,.64,.3);return{c:M_(0,0,u/d),z:1.25,ox:-.05};}],
 [119.3,'kitchen',(u,d)=>{const q=PR.square;q.visible=true;q.position.set(0,.64,.3);P('gpa',{x:0,...HOLD,face:{lid:.6,lookX:.6}});return{c:[0,.82,1.0,0,.64,.3,26],z:1.6,oy:.1};}],
 [120.7,'kitchen',(u,d)=>{const q=PR.square;q.visible=true;q.position.set(0,.64,.3);P('gpa',{x:0,...HOLD,face:{lid:.6,lookX:.1,lookY:-.2}});return{c:C_(0,0,u/d),z:1.5};}],
 [122.3,'kitchen',(u,d)=>{P('sami',{x:0,yaw:.3,face:{lid:.25,lookX:.6,browA:-.3}});return{c:C_(0,0,u/d),z:1.5,ox:-.1};}],
 [124.0,'kitchen',(u,d)=>{const s=ez(u/.35)*(1-ez((u-.7)/.3));P('gpa',{x:0,L:lp3([.14,.62,.26],[.32,.78,.14],s),R:lp3([-.14,.62,.26],[-.32,.78,.14],s),head:[0,0,.08*s],face:{lid:.6}});const q=PR.square;q.visible=true;q.position.set(0,.66-.0*s,.3);return{c:M_(0,0,u/d),z:1.25};}],
 [125.1,'kitchen',(u,d)=>{P('gpa',{x:0,face:{lid:.6,lookX:.15,smirk:u>2?.3:0}});return{c:C_(0,0,u/d*.6),z:1.5};}],
];
const lp3=(a,b,u)=>a.map((v,i)=>lp(v,b[i],u));
// props in motion
function sheet(t,x,z,amp=1,yaw=0,sc=1){const m=PR.sheet;m.visible=true;const p=m.geometry.attributes.position,b=m.userData.base;for(let i=0;i<p.count;i++){const X=b[i*3],Y=b[i*3+1];p.setXYZ(i,X*sc,Y*sc,amp*(.06*Math.sin(X*9+t*7)+.05*Math.sin(Y*11-t*5)+.04*Math.sin((X+Y)*14+t*9)));}p.needsUpdate=true;m.geometry.computeVertexNormals();m.position.set(x,.55,z+.34);m.rotation.set(-.25,yaw,0);}
function pan(x,z,t,n){const g=PR.pan;g.visible=true;g.position.set(x,.62,z+.06);for(let i=0;i<n;i++){const c=PR.cakes[i],ph=(t*1.4+i/n)%1;c.visible=true;c.position.set(x+.03*Math.sin(i*2.1),.64+.45*Math.sin(PI*ph),z+.06+.02*Math.cos(i));c.rotation.set(2*PI*ph,0,.2*i);}}
function pan2(x,z){const g=PR.pan;}
function table(x,z){const g=PR.table;g.visible=true;g.position.set(x,0,z);}
function piano(x,z){const g=PR.piano;g.visible=true;g.position.set(x,0,z);const b=PR.bench;b.visible=true;b.position.set(x,-.25,z+.5);}
const keys=(u,r)=>({hip:.22,y:.08,L:[.16,.63+.03*Math.abs(Math.sin(u*9*r)),.30],R:[-.16,.63+.03*Math.abs(Math.sin(u*9*r+1.3)),.30]});
function juggle(x,z,t,n,h,pine=0,bad=0){for(let i=0;i<5;i++){const a=PR.apples[i];a.visible=i<n&&!(pine&&i===n-1);}
 for(let i=0;i<n;i++){const ph=(t*1.3+i/n)%1,s=(Math.floor(t*1.3+i/n)%2)?1:-1;const o=pine&&i===n-1?PR.pine:PR.apples[i];o.visible=true;let y=.66+h*.5*Math.sin(PI*ph),xx=x+s*.25*Math.cos(PI*ph);if(bad){y-=(ph>.6?(ph-.6)*1.2:0);}o.position.set(xx,y,z+.25);}}
function drop(x,z,t){for(let i=0;i<3;i++){const a=PR.apples[i];a.visible=true;const f=cl(t/.6);a.position.set(x+(i-1)*.18,lp(1.2+i*.1,.05,f*f),z+.25);}}
const CROWD=[['f1',-1.6,-2.4],['f2',-.7,-2.9],['f3',.9,-2.7],['gpa',1.8,-2.3],['mom',-2.4,-2.0]];
function fairCrowd(t,quiet=0){for(const[k,x,z]of CROWD)P(k,{x,z,yaw:-x*.2,face:quiet?{lid:0,wide:.9,open:.25}:{lid:.4,smirk:.4,lookX:-x*.2}});}
export const CUTS=SH.slice(1).map(s=>s[0]);
export function frame(_,t,asp){Tg=t;hideAll();let i=SH.length-1;while(i>0&&SH[i][0]>t)i--;const[t0,set,fn]=SH[i],d=(SH[i+1]?.[0]??D)-t0;
 for(const k in BL)BL[k].material.uniforms.col.value=lin(FLOOR[set]);
 const r=fn(t-t0,d,t),cam=new THREE.PerspectiveCamera(r.c[6],asp,.05,60);cam.position.set(r.c[0],r.c[1],r.c[2]);cam.lookAt(r.c[3],r.c[4],r.c[5]);cam.updateMatrixWorld(true);
 const z=r.z??1,ox=cl(r.ox??0,-(z-1)/2,(z-1)/2),oy=cl(r.oy??0,-(z-1)/2,(z-1)/2);PL[set].visible=true;PL[set].fit(cam,7,z,ox,oy);
 const warm=set==='kitchen'&&t>114;
 return{cam,scene:S0,L:{key:{dir:[-.45,-.75,-.5],at:[0,.6,0],c:warm?[.62,.52,.40]:[.55,.52,.46],ext:2.6},amb:warm?[.70,.62,.58]:[.66,.66,.72],pts:[],rim:{dir:[.4,-.2,1],c:[.10,.10,.14]},lw:5,focus:3,ap:0,bars:0,sky:[.8,.9,1],flash:0}};}
