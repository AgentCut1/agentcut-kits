// Dog + owner rigs. Dog joints are in dog-local space (x forward, z left of frame); the shader gets position + heading.
export const V=(x,y,z)=>[x,y,z], add=(a,b)=>a.map((v,i)=>v+b[i]), sub=(a,b)=>a.map((v,i)=>v-b[i]), mul=(a,s)=>a.map(v=>v*s), dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
export const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], len=a=>Math.hypot(...a), norm=a=>mul(a,1/(len(a)||1));
export const mix=(a,b,k)=>a+(b-a)*k, mix3=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k)), clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
export const ease=k=>{k=clamp(k,0,1);return k*k*k*(k*(k*6-15)+10);}, rad=d=>d*Math.PI/180;
// keyframes [t,value]; ease between them
export const kf=(t,ks,f=ease)=>{ if(t<=ks[0][0])return ks[0][1]; let lo=0,hi=ks.length-1; if(t>=ks[hi][0])return ks[hi][1]; while(hi-lo>1){const m=(lo+hi)>>1;ks[m][0]<=t?lo=m:hi=m;} const a=ks[lo],b=ks[hi];return mix(a[1],b[1],f((t-a[0])/(b[0]-a[0])));};
// state track [t,name|object,dur]: from the previous state to this one during [t,t+dur]
export const seq=(t,ks,tab,def)=>{ const g=k=>typeof k[1]==='string'?tab[k[1]]:{...tab[def],...k[1]}; let o={...tab[def],...g(ks[0])}; for(let i=1;i<ks.length&&ks[i][0]<t;i++){const n={...tab[def],...g(ks[i])},k=ease((t-ks[i][0])/(ks[i][2]??.45));for(const q in n)o[q]=mix(o[q]??0,n[q],k);} return o; };

const POST={ // body postures
 stand:{px:-.205,ph:.395,pz:0,cx:.15,ch:.375,cz:0,bz:0,nx:.075,ny:.070,fx:.175,fz:.057,hx:-.215,hz:.061,fox:-.022,foy:.070,hox:-.052,hoy:.112,st:1,fpy:0,hpy:0,tw:0},
 sit:{px:-.125,ph:.128,pz:0,cx:.075,ch:.335,cz:0,bz:0,nx:.045,ny:.095,fx:.135,fz:.057,hx:.0,hz:.125,fox:-.016,foy:.070,hox:-.095,hoy:.006,st:0,fpy:0,hpy:.5,tw:0},
 lie:{px:-.20,ph:.112,pz:0,cx:.12,ch:.155,cz:0,bz:0,nx:.060,ny:.085,fx:.31,fz:.075,hx:-.06,hz:.145,fox:-.066,foy:.010,hox:-.092,hoy:.006,st:0,fpy:-.35,hpy:.5,tw:0},
 splay:{px:-.15,ph:.118,pz:0,cx:.17,ch:.125,cz:0,bz:0,nx:.078,ny:.075,fx:.41,fz:.27,hx:-.43,hz:.25,fox:-.055,foy:.022,hox:.070,hoy:.045,st:0,fpy:.2,hpy:.3,tw:0},
 curl:{px:-.135,ph:.112,pz:.02,cx:.10,ch:.115,cz:.02,bz:-.075,nx:.065,ny:.030,fx:.20,fz:.03,hx:.0,hz:.14,fox:-.065,foy:.012,hox:-.09,hoy:.008,st:0,fpy:-.3,hpy:.25,tw:1},
 bow:{px:-.205,ph:.385,pz:0,cx:.15,ch:.19,cz:0,bz:0,nx:.080,ny:.070,fx:.33,fz:.075,hx:-.215,hz:.065,fox:-.066,foy:.012,hox:-.052,hoy:.112,st:.2,fpy:-.35,hpy:0,tw:0},
};
const HEAD={ // neck angle, head pitch/yaw/roll, chest drop, neck length, head override
 fwd:{na:47,pit:-12,yaw:0,rol:0,drop:0,nl:.195,hw:0,hx:0,hy:0,hz:0}, eat:{na:-45,pit:-62,drop:.05,nl:.225}, up:{na:60,pit:-10}, high:{na:66,pit:16},
 sniff:{na:-60,pit:-46,drop:.095,nl:.215}, rest:{na:-28,pit:-6,nl:.20}, chew:{na:-12,pit:-42,nl:.20}, low:{na:8,pit:-22,nl:.20}, pole:{na:4,pit:-16,nl:.215}, pull:{na:20,pit:6,nl:.215,drop:.035},
 curl:{na:-10,pit:-8,yaw:150,rol:-6,hw:1,hx:.115,hy:.088,hz:.215}, lift:{na:40,pit:0,yaw:35},
};
export class Dog{
  constructor(S){ this.S=S; const N=Math.ceil(S.dur*120)+240; this.N=N; this.ph=new Float32Array(N); this.wg=new Float32Array(N); this.sp=new Float32Array(N);
    let last=-9; for(let i=1;i<N;i++){ const t=i/120,a=this.root(t-1/120),b=this.root(t); let d=Math.hypot(b.x-a.x,b.z-a.z); const j=d>.12; if(j)d=0; const turn=j?0:Math.abs(b.h-a.h)*.22, v=(d+turn)*120; this.sp[i]=v;
      if(v>.12)last=t; const stride=clamp(.40+.16*v,.42,.95); let r=v/stride; if(t-last<.9)r=Math.max(r,1.25*clamp((.9-(t-last))/.15,0,1)); this.ph[i]=this.ph[i-1]+r/120;
      this.wg[i]=this.wg[i-1]+kf(t,S.wagF)/120*2*Math.PI; } 
    // smoothed speed
    let s=0; this.sv=new Float32Array(N); for(let i=0;i<N;i++){s+=(this.sp[i]-s)*.05;this.sv[i]=s;}
    // when the gait changes rhythm a foot target can jump: carry the jump as an offset that fades in ~0.1 s (a quick step instead of a pop)
    this.fx=LEGS.map(L=>{const o=new Float32Array(N*2);let p=null,x=0,z=0;for(let i=0;i<N;i++){const t=i/120,g=this.foot0(L,t,L.f?.175:-.215,L.z*(L.f?.057:.061)),r=this.root(t),c=Math.cos(r.h),s=Math.sin(r.h),w=[r.x+c*g.p[0]-s*g.p[1],r.z+s*g.p[0]+c*g.p[1]];if(p){const dx=p[0]-w[0],dz=p[1]-w[1],m=Math.hypot(dx,dz);if(this.sp[i]===0&&m>.3&&S.path.some(q=>q[4]&&Math.abs(q[0]-t)<.02)){x=z=0;}else if(m>.06){x+=dx;z+=dz;}}p=w;o[i*2]=x;o[i*2+1]=z;x*=.83;z*=.83;}return o;}); }
  at(a,t){ const u=clamp(t*120,0,this.N-1.001),i=Math.floor(u); return mix(a[i],a[i+1],u-i); }
  root(t){ const S=this.S,P=S.path; let i=0; while(i<P.length-1&&P[i+1][0]<=t)i++; const a=P[i],b=P[i+1]; let x=a[1],z=a[2],h=a[3]; 
    if(b&&!b[4]){ const d=b[0]-a[0],q=Math.min(.35,d*.4),k=(t-a[0])/d, vm=1/(d-q); // trapezoid speed
      const s=t-a[0]; const e=s<q?vm*s*s/(2*q):s<d-q?vm*(s-q/2):1-vm*(d-s)*(d-s)/(2*q); x=mix(a[1],b[1],e);z=mix(a[2],b[2],e);h=mix(a[3],b[3],ease(Math.min(1,k*1.6))); }
    return {x,z,h:rad(h),y:kf(t,S.y)}; }
  inv(p){ let lo=0,hi=this.N-1; while(lo<hi){const m=(lo+hi)>>1;this.ph[m]<p?lo=m+1:hi=m;} return lo/120; }
  seg(t){ let a=0,b=this.S.dur; for(const p of this.S.path)if(p[4]){if(p[0]<=t)a=p[0];else{b=p[0]-1e-3;break;}} return [a,b]; }
  foot(L,t,nx,nz){ const g=this.foot0(L,t,nx,nz),o=this.fx[LEGS.indexOf(L)],u=clamp(t*120,0,this.N-2),i=Math.floor(u),x=mix(o[i*2],o[i*2+2],u-i),z=mix(o[i*2+1],o[i*2+3],u-i),h=this.root(t).h,c=Math.cos(h),s=Math.sin(h); g.p=[g.p[0]+c*x+s*z,g.p[1]-s*x+c*z]; g.y=Math.max(g.y,Math.min(.05,Math.hypot(x,z)*.3)); return g; }
  foot0(L,t,nx,nz){ const p=this.at(this.ph,t),v=this.at(this.sv,t),duty=mix(.63,.50,clamp((v-.8)/1,0,1)),off=mix(L.off,L.tr,clamp((v-.9)/.3,0,1)); const n=Math.floor(p-off),f=p-off-n,[a0,b0]=this.seg(t);
    const pl=m=>{const q=this.root(clamp(this.inv(m+off+duty/2),a0,b0)),c=Math.cos(q.h),s=Math.sin(q.h);return [q.x+c*nx-s*nz,q.z+s*nx+c*nz];};
    const A=pl(n),B=pl(n+1),st=clamp(Math.hypot(B[0]-A[0],B[1]-A[1])/.45,0,1.25),r=this.root(t),loc=(x,z)=>{const dx=x-r.x,dz=z-r.z,c=Math.cos(r.h),s=Math.sin(r.h);return [c*dx+s*dz,-s*dx+c*dz];};
    if(f<duty)return {p:loc(...A),y:0,s:f/duty,sw:-1,st:Math.min(1,st)}; const u=(f-duty)/(1-duty),e=u*u*(3-2*u); return {p:loc(mix(A[0],B[0],e),mix(A[1],B[1],e)),y:st*(L.f?.062:.05)*Math.sin(Math.PI*Math.pow(u,.8)),s:1,sw:u,st:Math.min(1,st)}; }
  base(t){ const S=this.S,p=this.at(this.ph,t),v=this.at(this.sv,t),go=clamp(v/.45,0,1),w=2*Math.PI*p,q=seq(t,S.posture,POST,'stand'),h=seq(t,S.head,HEAD,'fwd');
    const e=S.extra(t),run=clamp((v-1)/1.2,0,1); h.na+=(e.na||0);h.pit+=(e.pit||0);h.yaw+=(e.yaw||0);h.rol+=(e.rol||0);
    const bob=go*(.009+.012*run)*Math.cos(2*w+.6),sway=go*.010*Math.sin(w+.3),br=(1-go)*.0035*Math.sin(t*(e.br||4.2)), yaw=rad(h.yaw);
    const C=V(q.cx+(e.lean||0),q.ch-h.drop+bob+br,q.cz+sway), N0=add(C,V(q.nx,q.ny,0)), na=rad(h.na)+go*rad(3.2)*Math.sin(2*w);
    let H=add(N0,V(Math.cos(na)*h.nl*Math.cos(yaw*.35),Math.sin(na)*h.nl,Math.cos(na)*h.nl*Math.sin(yaw*.6)+Math.sin(yaw)*.03)); H=mix3(H,V(h.hx,h.hy+br,h.hz),h.hw);
    return {q,h,e,p,v,go,w,run,bob,sway,br,C,N0,H,yaw}; }
  pose(t){ const b=this.base(t),{q,h,e,go,w,bob,sway,br,C,N0,H,yaw,run}=b,S=this.S,J=[],R=(p,r)=>J.push([...p,r]),wp=this.at(this.wg,t),wa=kf(t,S.wagA);
    const hs=go*.011*Math.sin(w+2)+Math.sin(wp-.4)*wa*.016*(.3+.7*q.st),P=V(q.px+(e.lean||0)*.7,q.ph+go*(.008+.014*run)*Math.cos(2*w+2.6-run*1.4),q.pz+hs),air=kf(t,S.air);
    const B=add(mix3(P,C,.5),V(0,-.004+br-air*.018,q.bz)),F=add(C,V(q.nx*1.1,q.ny*.45,0)),Wi=add(C,V(-.01,.062,0));
    const pit=rad(h.pit)+go*rad(2.5)*Math.sin(2*w+.9),rol=rad(h.rol)+go*rad(2)*Math.sin(w);
    const f=[Math.cos(pit)*Math.cos(yaw),Math.sin(pit),Math.cos(pit)*Math.sin(yaw)],s0=[-Math.sin(yaw),0,Math.cos(yaw)],u0=cross(s0,f),s=add(mul(s0,Math.cos(rol)),mul(u0,Math.sin(rol))),u=sub(mul(u0,Math.cos(rol)),mul(s0,Math.sin(rol)));
    const Nm=add(mix3(N0,H,.5),V(.012*(1-h.hw),.012,.02*h.hw));
    R(P,.098);R(B,.092+air*.052);R(C,.122);R(F,.082);R(Wi,.07);R(N0,.088);R(Nm,.072);R(H,.06);
    let c=add(P,V(-.075,.055*q.st+.015,0)); R(c,.030); const ta=kf(t,S.tail);
    for(let i=0;i<4;i++){ const a=rad(mix(ta-i*13,172,1-mix(.35,1,q.st))),y=wa*(.55+i*.3)*Math.sin(wp-i*.55)+q.tw*(.9+i*.62); const D=V(Math.cos(a)*Math.cos(y),Math.sin(a),Math.abs(Math.cos(a))*Math.sin(y)); c=add(c,mul(D,.066)); c[1]=Math.max(c[1],.022); R(c,[.027,.024,.021,.013][i]); }
    for(const L of LEGS){ const nx=L.f?.175:-.215,nz=L.z*(L.f?.057:.061),g=this.foot(L,t,nx,nz),px=L.f?q.fx:q.hx,pz=L.z*(L.f?q.fz:q.hz),k=q.st;
      const paw=V(mix(px,g.p[0],k),.022+g.y*k,mix(pz+(q.tw?q.tw*.09:0),g.p[1],k)), st=g.st*k;
      const o=L.f?V(q.fox,q.foy,0):V(q.hox,q.hoy,0); let off;
      if(L.f)off=g.sw<0?mix3(o,V(.022,.074,0),ease((g.s-.45)/.55)*st):mix3(o,add(mul(V(.056,.045,0),Math.sin(Math.PI*Math.min(1,g.sw*1.05+.18))),mul(V(-.03,.066,0),g.sw)),st);
      else off=g.sw<0?mix3(o,V(-.014,.126,0),ease((g.s-.5)/.5)*st):mix3(o,mix3(V(-.005,.122,0),V(-.064,.104,0),g.sw),st);
      const cu=g.sw<0?0:st*Math.sin(Math.PI*Math.min(1,g.sw*1.15))*(L.f?.9:.6),tip=V(Math.cos(cu)*.036,-Math.sin(cu)*.03,0);let up=add(paw,off);const rel=clamp((paw[0]-nx)/.16,-1,1)*k;
      const Sx=L.f?add(C,V(.018+rel*.02,-.022,L.z*.062)):add(P,V(-.002+rel*.012,-.03*k,L.z*.066)),l1=L.f?.156:.169,l2=L.f?.154:.164;
      const D=sub(up,Sx),dl=len(D),mx=(l1+l2)*.992;if(dl>mx){const a=add(Sx,mul(D,mx/dl)),q=sub(a,up);q[1]=Math.max(q[1],0);paw[0]+=q[0];paw[1]+=q[1];paw[2]+=q[2];up=add(up,q);}
      const M=ik(Sx,up,l1,l2,L.f?V(-1,q.fpy,.0):V(1,q.hpy,L.z*(1-k)*.6)); M[1]=Math.max(M[1],L.f?.032:.04);
      R(Sx,L.f?.062:.070);R(M,L.f?.037:.042);R(up,L.f?.0265:.0245);R(paw,L.f?.0255:.0245);R(add(paw,tip),.0235); }
    // ears on springs, driven by the head's world acceleration
    const W=tt=>{const r=this.root(tt),a=this.base(tt).H,c=Math.cos(r.h),s=Math.sin(r.h);return [r.x+c*a[0]-s*a[2],r.y+a[1],r.z+s*a[0]+c*a[2]];},r=this.root(t);
    let E=[0,0,0],v=[0,0,0]; const dt=1/90,hh=.03,[a0]=this.seg(t),st=Math.max(a0+hh,t-.7); let m0=null,m1=null;
    for(let tt=st;tt<t;tt+=dt){const x=W(tt);if(m1&&m0)for(let i=0;i<3;i++){const A=clamp((x[i]+m0[i]-2*m1[i])/(dt*dt),-14,14);v[i]+=(-170*E[i]-11*v[i]-A*7)*dt;E[i]+=v[i]*dt;}m0=m1;m1=x;}
    const ch=Math.cos(r.h),sh=Math.sin(r.h),e2=[ch*E[0]+sh*E[2],E[1],-sh*E[0]+ch*E[2]],perk=e.perk||0;
    const ears=[1,-1].map(Z=>{const bs=add(H,add(add(mul(f,-.012),mul(u,.044+perk*.012)),mul(s,Z*.066))),a=norm(add(add(V(0,-1,0),mul(s,Z*(.30+perk*.5))),add(mul(u,-.45+perk*.6),e2.map(x=>clamp(x,-.5,.5)))));
      const th=norm(sub(mul(s,Z),mul(a,dot(s,a)*Z)));return {c:add(bs,mul(a,.056)),a,th};});
    const bl=Math.max(kf(t,S.eyes),[...Array(60).keys()].reduce((m,i)=>Math.max(m,1-Math.min(1,Math.abs(t-(i*2.7+1.1*Math.sin(i*7.3)+1.6))/.085)),0)*(1-kf(t,S.eyes)));
    const col=add(mix3(N0,Nm,.8),V(-.02,.07,0)),toW=p=>[r.x+ch*p[0]-sh*p[2],r.y+p[1],r.z+sh*p[0]+ch*p[2]];
    return {J,f,u,s,H,ears,blink:bl,r,tongue:kf(t,S.tongue),toW,ringC:toW(col),ringH:toW(add(C,V(-.03,.145,0))),nose:toW(add(H,mul(f,.185))),chest:toW(C),headW:toW(H)}; }
}
const LEGS=[{off:.25,tr:.5,f:1,z:1},{off:.75,tr:0,f:1,z:-1},{off:0,tr:0,f:0,z:1},{off:.5,tr:.5,f:0,z:-1}];
function ik(S,T,l1,l2,pole){ const d=sub(T,S),D=clamp(len(d),.02,(l1+l2)*.995),n=norm(d),a=clamp((l1*l1-l2*l2+D*D)/(2*D),-l1,l1),h=Math.sqrt(Math.max(0,l1*l1-a*a)),q=norm(sub(pole,mul(n,dot(pole,n))));return add(S,add(mul(n,a),mul(q,h))); }

// owner: simple walking person
export function human(t,H){ // H: {x,z,h,v (speed), dist, mode fields}
  const st=H.v>.05?1.25:0,ph=H.dist/1.25,go=clamp(H.v/.8,0,1),w=2*Math.PI*ph,J=[],c=Math.cos(H.h),s=Math.sin(H.h),W=(p,r)=>J.push([H.x+c*p[0]-s*p[2],p[1],H.z+s*p[0]+c*p[2],r]);
  const lean=H.lean||0,bob=go*.022*Math.cos(2*w),P=V(0,.90+bob,0),C=V(.02+lean*.28,1.27+bob,0),N=V(.03+lean*.33,1.46+bob,0),hd=V(.055+lean*.36+(H.nod||0)*.04,1.615+bob-(H.nod||0)*.03,0);
  W(P,.125);W(C,.135);W(N,.05);W(hd,.100);
  for(const z of[1,-1]){ const sh=add(C,V(0,.12,z*.165)); const leash=z===H.leashSide; let hand=leash&&H.hand?H.hand:(()=>{const a=-z*Math.sin(w)*.55*go;return add(sh,V(Math.sin(a)*.5+.06,-.5*Math.cos(a),z*.05));})();
    if(H.shock)hand=mix3(hand,add(hd,V(.03,.02,z*.125)),H.shock); if(H.watch&&!leash)hand=mix3(hand,V(.30,1.22,z*.02),H.watch);
    const e=ik(sh,hand,.27,.26,V(-1,-.5,z*.6)); W(sh,.062);W(e,.045);W(hand,.038); }
  const toes=[]; for(const z of[1,-1]){ const o=z>0?0:.5,f=((ph-o)%1+1)%1,d=.6,hp=V(0,.86+bob,z*.085); let x,y,tl;
    if(f<d){x=mix(.36,-.36,f/d);y=0;tl=f/d>.7?(f/d-.7)/.3*.5:0;}else{const u=(f-d)/(1-d);x=mix(-.36,.36,u*u*(3-2*u));y=.10*Math.sin(Math.PI*u);tl=.5*(1-u);}
    x*=go;y*=go;tl*=go; const an=V(x+.0-tl*.02,.085+y+tl*.08,z*.085),k=ik(hp,an,.40,.40,V(1,0,0)); W(hp,.085);W(k,.062);W(an,.048);toes.push(V(x+.13,.04+y-tl*.02,z*.10)); }
  toes.forEach(p=>W(p,.042)); return J; }
