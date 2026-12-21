export const VS=`#version 300 es
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0,1);}`;
export const GB=`#version 300 es
precision highp float; precision highp int;
uniform vec2 R; uniform vec4 J[33],HJ[18],P[12],LS[9],D; uniform float Q[12];
uniform vec3 hF,hU,hS,hP,eC[2],eA[2],eT[2],cP,cA,hhF; uniform float fov,blink,food,roll,dam1,dam2,frost,harn,glass,tongue,humOn,leashOn,nightW,pbt;
layout(location=0) out vec4 o0; layout(location=1) out vec4 o1;
const vec3 SUN=normalize(vec3(.42,1.02,.66)); bool SH=false;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float sm(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*h*k/6.;}
float bn(vec3 p,vec4 a,vec4 b){vec3 q=p-a.xyz,d=b.xyz-a.xyz;float h=clamp(dot(q,d)/max(dot(d,d),1e-6),0.,1.);return length(q-d*h)-mix(a.w,b.w,h);}
float bx(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float cy(vec3 p,float r,float h,float e){vec2 d=vec2(length(p.xz)-r,abs(p.y)-h)+e;return length(max(d,0.))+min(max(d.x,d.y),0.)-e;}
vec3 hl(vec3 p){p-=hP;return vec3(dot(p,hF),dot(p,hU),dot(p,hS));}
float torso(vec3 p){float d=sm(bn(p,J[0],J[1]),bn(p,J[1],J[2]),.05);d=sm(d,bn(p,J[2],J[3]),.05);return sm(d,bn(p,J[4],J[0]+vec4(0,.018,0,-.03)),.06);}
float neck(vec3 p){return sm(bn(p,J[5],J[6]),bn(p,J[6],J[7]),.03);}
float head(vec3 q){ q.z=abs(q.z);
  float d=length((q-vec3(-.004,.012,0))/vec3(.086,.078,.080))*.08-.08;
  d=sm(d,length(q-vec3(.026,-.022,.030))-.046,.04);                         // cheeks
  d=sm(d,bn(q,vec4(.055,-.018,0,.049),vec4(.150,-.026,0,.034)),.045);      // muzzle
  d=sm(d,bn(q,vec4(.045,-.044,0,.032),vec4(.128,-.050,0,.022)),.024);      // jaw
  return sm(d,length(q-vec3(.052,.040,.034))-.024,.03);}                      // brow
float leg(vec3 p,int i){int k=13+i*5;float d=sm(bn(p,J[k],J[k+1]),bn(p,J[k+1],J[k+2]),.025);d=sm(d,bn(p,J[k+2],J[k+3]),.012);
  vec3 q=p;q.z=J[k+3].z+(q.z-J[k+3].z)*.86;return sm(d,bn(q,J[k+3],J[k+4]),.012);}
float tail(vec3 p){float d=1e3;for(int i=8;i<12;i++)d=sm(d,bn(p,J[i],J[i+1]),.008);return d;}
float earD(vec3 p,int i){vec3 q=p-eC[i];vec3 w=cross(eA[i],eT[i]);vec3 l=vec3(dot(q,eA[i]),dot(q,w),dot(q,eT[i]));
  l.z-=.010*cos(l.x*18.);float wd=mix(.036,.047,smoothstep(-.06,.03,l.x));return (length(l/vec3(.070,wd,.013))-1.)*.013*.9;}
float fur(vec3 p){float t=torso(p),d=sm(t,neck(p),.05);
  d=min(d,min(sm(t,leg(p,0),.04),sm(t,leg(p,1),.04)));d=min(d,sm(t,sm(leg(p,2),leg(p,3),.03),.045));
  d=sm(d,head(hl(p)),.03);return min(d,sm(t,tail(p),.03));}

vec2 U(vec2 a,vec2 b){return a.x<b.x?a:b;}
vec3 dl(vec3 p){p-=D.xyz;float c=cos(D.w),s=sin(D.w);return vec3(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}
vec3 pl(vec3 p,int i){p=(p-P[i].xyz)/P[i].w;float c=cos(Q[i]),s=sin(Q[i]);return vec3(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}
vec2 dog(vec3 w){ vec3 p=dl(w); float bd=length(p-vec3(.04,.33,.05))-.66; if(bd>.12) return vec2(bd,20.);
  vec2 r=vec2(fur(p),20.);vec3 q=hl(p),m=vec3(q.xy,abs(q.z));
  r=U(r,vec2(min(earD(p,0),earD(p,1)),21.));
  r=U(r,vec2((length((q-vec3(.181,-.011,0))/vec3(.015,.0155,.021))-1.)*.015,22.));
  r=U(r,vec2(length(m-vec3(.066,.020,.0435))-.0200,23.));
  if(tongue>.01){vec3 t=q-vec3(.135,-.066,0);float a=.9;t.xy=mat2(cos(a),-sin(a),sin(a),cos(a))*t.xy;r=U(r,vec2((length((t-vec3(.030*tongue,0,0))/vec3(.048*tongue+.004,.008,.017))-1.)*.0075,26.));}
  if(glass>.01){float g=length(vec2(length((m-vec3(.094,.018,.046)).yz)-.031,m.x-.094-.10*max(0.,.02-m.z)))-.0042;g=min(g,bn(m,vec4(.099,.022,0,.0035),vec4(.096,.022,.016,.0035)));g=min(g,bn(m,vec4(.092,.026,.077,.0035),vec4(.00,.034,.086,.0035)));r=U(r,vec2(g/max(glass,.2)+(1.-glass)*.02,27.));}
  vec3 n=normalize(J[7].xyz-J[5].xyz),c=p-mix(J[5].xyz,J[6].xyz,.80);float y=dot(c,n);
  r=U(r,vec2(length(vec2(length(c-n*y)-.079,max(abs(y)-.011,0.)))-.0075,24.));
  vec3 fr=normalize(vec3(1.,-.3,0.)-n*dot(vec3(1.,-.3,0.),n));r=U(r,vec2(length((c-fr*.094+vec3(0,.017,0))/vec3(.75,1,1))-.018*smoothstep(-.80,-.55,hF.y)-.0005,25.));
  if(harn>.01){vec3 ax=normalize(J[2].xyz-J[0].xyz);float t=torso(p)-.013*harn,x1=dot(p-J[2].xyz,ax);float b=max(t,abs(x1+.055)-.020);vec3 a2=normalize(ax+vec3(0.,-.75,0.));float x2=dot(p-J[5].xyz,a2);b=min(b,max(min(t,neck(p)-.012*harn),abs(x2+.005)-.018));b=min(b,max(t-.004,max(abs(p.z)-.018,abs(x1+.02)-.055)));r=U(r,vec2(b*.8,28.));}
  return r;}
vec2 person(vec3 p){ float bd=length((p-vec3(HJ[0].x,.9,HJ[0].z))/vec3(1.,1.55,1.))-.72; if(bd>.15)return vec2(bd*.7,31.);
  float sh=sm(bn(p,HJ[0]+vec4(0,.06,0,.02),HJ[1]),bn(p,HJ[1],HJ[1]+vec4(0,.10,0,-.03)),.05);
  for(int i=0;i<2;i++){int k=4+i*3;sh=sm(sh,sm(bn(p,HJ[k],HJ[k+1]),bn(p,HJ[k+1],HJ[k+2]+vec4(0,0,0,.004)),.02),.035);}
  vec2 r=vec2(sh,30.);
  float pa=bn(p,HJ[0],HJ[0]+vec4(0,-.04,0,0.));for(int i=0;i<2;i++){int k=10+i*3;pa=sm(pa,sm(bn(p,HJ[k],HJ[k+1]),bn(p,HJ[k+1],HJ[k+2]),.03),.03);}
  r=U(r,vec2(pa,31.));
  vec3 q=p-HJ[3].xyz,s=normalize(cross(hhF,vec3(0,1,0)));vec3 l=vec3(dot(q,hhF),q.y,dot(q,s));
  float hd=length(l/vec3(.098,.118,.090))*.095-.095;hd=sm(hd,bn(p,HJ[2]-vec4(0,.05,0,0),HJ[3]-vec4(0,.05,0,.055)),.03);hd=sm(hd,length(l-vec3(.104,-.008,0))-.014,.015);hd=min(hd,length(vec3(l.x+.005,l.y,abs(l.z)-.094))-.020);
  hd=min(hd,length(p-HJ[6].xyz)-HJ[6].w);hd=min(hd,length(p-HJ[9].xyz)-HJ[9].w);r=U(r,vec2(hd,32.));
  float hr=length((l-vec3(-.016,.030,0))/vec3(.112,.112,.104))*.105-.105;hr=max(hr,-(length((l-vec3(.115,-.030,0))/vec3(.110,.095,.10))-1.)*.09);hr=max(hr,-l.y-.052);r=U(r,vec2(hr,33.));
  float so=min(bn(p,HJ[12]-vec4(0,.035,0,0.),HJ[16]),bn(p,HJ[15]-vec4(0,.035,0,0.),HJ[17]));return U(r,vec2(max(so,-p.y+.004),34.));}
float bowlD(vec3 b){float rr=mix(.118,.094,clamp(b.y/.075,0.,1.));return max(cy(b-vec3(0,.0365,0),rr,.0365,.007),-(cy(b-vec3(0,.08,0),.078,.045,.004)))*.8;}
float shoeD(vec3 q){float d=bn(q*vec3(1,1,.92),vec4(-.07,.045,0,.040),vec4(.06,.034,0,.033));d=sm(d,bn(q,vec4(-.075,.075,0,.036),vec4(-.055,.085,0,.036)),.03);d=max(d,-(length((q-vec3(-.066,.125,0))/vec3(.036,.05,.024))-1.)*.024);return d;}
float fluff(vec3 q,float r){float g=1e3;for(int i=0;i<7;i++){float a=float(i)*2.4,rr=.09+.115*sqrt(float(i));vec3 c=vec3(cos(a)*rr*1.5,.03+.028*fract(float(i)*.618),sin(a)*rr*.75);g=min(g,length(q-c)-r*(.7+.5*fract(float(i)*.37)));}return g+.006*sin(q.x*70.)*sin(q.z*70.)*sin(q.y*70.);}
vec2 props(vec3 p){vec2 r=vec2(1e3,0.);vec3 q;float s;
#define PR(i,rad) s=P[i].w; if(s>.01){float b=length(p-P[i].xyz)-rad*s;if(b>.1)r=U(r,vec2(b,40.+float(i)));else{q=pl(p,i);
#define PE }}
  PR(0,.2) r=U(r,vec2(bowlD(q)*s,8.)); float g=1e3;if(food>.02){vec2 c=floor(q.xz/.021+.5);for(int a=-1;a<2;a++)for(int b=-1;b<2;b++){vec2 e=c+vec2(a,b);vec2 w=e*.021+(vec2(h1(e),h1(e+7.))-.5)*.008;if(length(w)<.069&&h1(e+11.)<food*1.2)g=min(g,length(q-vec3(w.x,.020+.030*food+.012*h1(e+3.)+.010*(1.-length(w)/.07),w.y))-.0125);}r=U(r,vec2(g*.9*s,9.));} PE
  PR(1,.2) r=U(r,vec2(bowlD(q)*s,8.5)); r=U(r,vec2(cy(q-vec3(0,.052,0),.076,.004,.001)*s,9.5)); PE
  PR(2,.22) {vec3 b=q;float d=max(cy(b-vec3(0,.035,0),.135,.035,.010),-cy(b-vec3(0,.085,0),.118,.065,.006));float a=atan(b.z,b.x),rr=length(b.xz);float m=abs(mod(a+rr*16.+3.14159,2.0944)-1.0472)*rr;m=max(m-.007,abs(rr-.066)-.050);m=max(m,abs(b.y-.035)-.030);m=min(m,max(rr-.020,abs(b.y-.036)-.034));d=min(d,m*.55);r=U(r,vec2(d*s,10.));
     float g2=1e3;if(food>.02){vec2 c=floor(q.xz/.021+.5);for(int u=-1;u<2;u++)for(int v=-1;v<2;v++){vec2 e=c+vec2(u,v);vec2 w=e*.021+(vec2(h1(e),h1(e+7.))-.5)*.008;if(length(w)<.11&&h1(e+11.)<food*.9)g2=min(g2,length(q-vec3(w.x,.026+.008*h1(e+3.),w.y))-.0115);}r=U(r,vec2(g2*.9*s,9.));}} PE
  PR(3,.6) {vec3 b=q;b.x*=.86;float rr=length(b.xz);float d=length(vec2(rr-.335,b.y-.075))-.075;r=U(r,vec2(d*.86*s,11.));r=U(r,vec2(cy(b-vec3(0,.045,0),.33,.035,.03)*.86*s,11.5));} PE
  PR(4,.2) r=U(r,vec2(shoeD(q)*.9*s,12.));r=U(r,vec2(bx(q-vec3(-.006,.010,0),vec3(.108,.011,.042),.010)*s,12.5)); PE
  PR(5,.2) r=U(r,vec2(shoeD(q)*.9*s,13.));r=U(r,vec2(bx(q-vec3(-.006,.010,0),vec3(.108,.011,.042),.010)*s,12.5)); PE
  PR(6,.25) {float d=sm(sm(length(q-vec3(0,.045,0))-.048,length(q-vec3(0,.095,0))-.038,.012),length(q-vec3(0,.135,0))-.029,.012);r=U(r,vec2(d*s,14.));if(pbt>.02){float t=length((q-vec3(0,.155,0))/vec3(1.,.8,1.))-.025*pbt;t=sm(t,length(q-vec3(.018,.140,.018))-.011*pbt,.012);r=U(r,vec2(t*.8*s,14.5));}} PE
  PR(7,.25) r=U(r,vec2(cy(q-vec3(0,.065,0),.052,.065,.010)*s,15.));r=U(r,vec2(cy(q-vec3(0,.145,0),.050,.016,.004)*s,15.5)); PE
  PR(8,.35) {float w=.04*sin(atan(q.z,q.x)*5.)+.02*sin(atan(q.z,q.x)*3.+1.);float d=(length(vec3(q.x,q.y*9.,q.z*1.25))-.15-w)*.11;r=U(r,vec2(max(d,-q.y)*s,16.));float k=1e3;for(int i=0;i<5;i++){float a=float(i)*2.4;k=min(k,length(q-vec3(cos(a)*.032*float(i),.016,sin(a)*.026*float(i)))-.013);}r=U(r,vec2(k*s,9.));} PE
  PR(9,.6) {vec3 c=q;c.x-=clamp(round(c.x/.3),-1.,1.)*.3;r=U(r,vec2(max(cy(c-vec3(0,.065,0),mix(.062,.045,clamp(c.y/.13,0.,1.)),.065,.006),-cy(c-vec3(0,.02,0),.05,.06,.0))*.9*s,17.));} PE
  PR(10,.4) {vec3 c=q;float d=bx(c-vec3(0,.075,0),vec3(.26,.070,.20),.045);d=max(d,-(length((c-vec3(.06,.15,.06))/vec3(.15,.05,.08))-1.)*.05);r=U(r,vec2(d*s,6.5));vec3 f=c-vec3(.06,.12,.06);r=U(r,vec2((length(f/vec3(.13,.055,.07))-1.)*.05+.005*sin(c.x*60.)*sin(c.z*60.),18.));} PE
  return r;}
vec2 house(vec3 p){
  vec2 r=vec2(bx(p-vec3(.325,-.075,-.05),vec3(3.80,.075,1.80),.0),1.);
  r=U(r,vec2(bx(p-vec3(.325,1.23,-1.80),vec3(3.80,1.25,.05),.0),2.));r=U(r,vec2(bx(p-vec3(-3.45,1.23,-.05),vec3(.05,1.25,1.80),.0),3.));
  if(!SH){r=U(r,vec2(bx(p-vec3(4.10,1.23,-.05),vec3(.05,1.25,1.80),.0),3.));r=U(r,vec2(bx(p-vec3(.325,2.53,0.0),vec3(3.98,.06,1.95),.01),4.2));
    vec3 g=p-vec3(.325,2.59,0.);float ro=max(dot(vec2(g.y,abs(g.z)),vec2(.80,.60))-1.17,-g.y);ro=max(ro,abs(g.x)-3.98);r=U(r,vec2(ro,5.5));r=U(r,vec2(bx(g-vec3(-2.3,1.05,-.2),vec3(.22,.65,.22),.01),5.8));}
  r=U(r,vec2(bx(p-vec3(-.10,1.23,-1.40),vec3(.05,1.25,.36),.0),3.));
  r=U(r,vec2(min(bx(p-vec3(.325,.06,-1.75),vec3(3.75,.06,.022),.006),min(bx(p-vec3(-3.40,.06,0),vec3(.022,.06,1.7),.006),bx(p-vec3(4.05,.06,0),vec3(.022,.06,1.7),.006))),4.));
  // kitchen
  if(p.x<.15){vec3 c=p-vec3(-2.45,0,-1.42);float cb=bx(c-vec3(0,.6,0),vec3(1.0,.75,.36),0.);if(cb<.1){r=U(r,vec2(bx(c-vec3(0,.43,0),vec3(.93,.43,.29),.006),7.));r=U(r,vec2(bx(c-vec3(0,.885,.01),vec3(.96,.022,.325),.008),7.5));
      r=U(r,vec2(min(bn(c,vec4(.35,.9,-.2,.013),vec4(.35,1.13,-.2,.013)),bn(c,vec4(.35,1.13,-.2,.013),vec4(.35,1.12,-.06,.013))),13.));}else r=U(r,vec2(cb,7.));
    vec3 f=p-vec3(-.82,.88,-1.42);r=U(r,vec2(bx(f,vec3(.36,.86,.32),.05),7.8));r=U(r,vec2(min(bx(f-vec3(-.28,-.18,.345),vec3(.012,.20,.012),.01),bx(f-vec3(-.28,.50,.345),vec3(.012,.12,.012),.01)),13.));
    vec3 w=p-vec3(-2.1,1.62,-1.74);float wf=max(bx(w,vec3(.50,.40,.035),.006),-bx(w,vec3(.44,.34,.2),.0));wf=min(wf,bx(w,vec3(.016,.38,.02),.003));r=U(r,vec2(wf,13.));r=U(r,vec2(bx(w,vec3(.45,.35,.012),.0),14.));
    vec3 l=p-vec3(-1.75,2.02,.0);r=U(r,vec2(min(cy(l-vec3(0,.28,0),.006,.25,.001),cy(l,mix(.20,.05,clamp(l.y/.16+.3,0.,1.)),.08,.005)*.7),7.9));
    vec3 k=p-vec3(-2.98,1.45,-1.68);r=U(r,vec2(bx(k,vec3(.26,.012,.09),.003),7.5));k.y-=.075;k.x-=clamp(round(k.x/.15),-1.,1.)*.15;r=U(r,vec2(cy(k,.045,.062,.008),5.8));}
  // living
  if(p.x>-.25){
  r=U(r,vec2(bx(p-vec3(1.95,.008,-.56),vec3(1.28,.009,.43),.006),5.));
  vec3 s=p-vec3(1.95,0,-1.22);float sb=bx(s-vec3(0,.42,0),vec3(1.1,.47,.5),.0);
  if(sb<.1){float d=bx(s-vec3(0,.21,.02),vec3(.98,.13,.42),.04);d=min(d,bx(s-vec3(0,.50,-.32),vec3(.98,.34,.13),.08));
    vec3 a=s;a.x=abs(a.x);d=min(d,bx(a-vec3(1.0,.33,.02),vec3(.11,.27,.44),.07));r=U(r,vec2(d,6.));
    if(dam1<.5||s.x>0.)if(dam2<.5||s.x<0.)r=U(r,vec2(bx(a-vec3(.445,.39,.06),vec3(.435,.075,.40),.045),6.5));
    if(dam1>.5)r=U(r,vec2(fluff((s-vec3(-.45,.33,.05))*.95,.085),18.));if(dam2>.5)r=U(r,vec2(fluff((s-vec3(.45,.33,.05))*.95,.085),18.));
    vec3 q=s-vec3(-.60,.60,-.08);if(dam1>.5)q.y+=.02;q.xy=mat2(.95,-.3,.3,.95)*q.xy;q.yz=mat2(.94,-.34,.34,.94)*q.yz;r=U(r,vec2(bx(q,vec3(.19,.19,.06),.055),7.2));
    vec3 l=a-vec3(.9,.04,.02);l.z=abs(l.z)-.34;r=U(r,vec2(cy(l,.025,.045,.004),4.5));} else r=U(r,vec2(sb,6.));
  if(dam1>.5)r=U(r,vec2(fluff(p-vec3(1.55,0,-.35),.05),18.));if(dam2>.5)r=U(r,vec2(fluff(p-vec3(2.5,0,-.25),.055),18.));
  vec3 t=p-vec3(3.62,0,-1.36);float tb=length(t-vec3(0,.6,0))-.75;
  if(tb<.1){r=U(r,vec2(cy(t-vec3(0,.17,0),mix(.12,.17,clamp(t.y/.34,0.,1.)),.17,.012)*.9,19.));float g=1e3;
    for(int i=0;i<8;i++){float a=float(i)*.785+.3,h=.62+.28*fract(float(i)*.618);vec3 q=t-vec3(0,.3,0);q.xz=mat2(cos(a),-sin(a),sin(a),cos(a))*q.xz;
      float y=clamp(q.y/h,0.,1.);vec3 e=q-vec3(.30*y*y,y*h,0);float w=.095*sin(3.1416*pow(y,.8))+.001;g=min(g,bx(e,vec3(.006,.006,w),.003));}
    r=U(r,vec2(g*.55,19.5));} else r=U(r,vec2(tb,19.5));
  r=U(r,vec2(bx(p-vec3(1.55,1.50,-1.74),vec3(.28,.21,.02),.006),35.));
  r=U(r,vec2(bx(p-vec3(2.42,1.58,-1.74),vec3(.17,.23,.02),.006),35.5));
  // runner that unrolls
  if(roll>.01){float L=4.75*roll,c=-.95;float e=c+L;r=U(r,vec2(bx(p-vec3(c+L*.5,.007,.72),vec3(L*.5,.008,.27),.005),36.));if(roll<.995){float rr=.02+.075*sqrt(1.-roll);r=U(r,vec2(max(length(p.xy-vec2(e,rr))-rr,abs(p.z-.72)-.27),36.5));}}
  // door in the right wall
  if(!SH){vec3 d=p-vec3(4.04,1.0,.55);r=U(r,vec2(bx(d,vec3(.02,1.0,.44),.004),37.));r=U(r,vec2(bx(d,vec3(.034,.94,.38),.004),37.5));r=U(r,vec2(length(d-vec3(-.06,-.02,-.30))-.028,25.));}
  r=U(r,vec2(bx(p-vec3(3.72,.008,.55),vec3(.22,.010,.36),.006),38.));}
  return r;}
vec2 street(vec3 p){
  vec2 r=vec2(p.y+.035,50.);r=U(r,vec2(bx(p-vec3(54.2,-.06,.35),vec3(50.,.06,.80),.012),51.));r=U(r,vec2(bx(p-vec3(54.2,-.06,1.22),vec3(50.,.05,.06),.01),52.));r=U(r,vec2(max(p.y+.10,1.28-p.z),53.));
  if(p.x<3.9)return r;
  vec3 f=p-vec3(0,.0,-2.35);f.x=mod(p.x,.22)-.11;float fb=bx(f-vec3(0,.36,0),vec3(.075,.36,.016),.006);fb=max(fb,(f.y+abs(f.x)*.7)-.74);fb=min(fb,bx(vec3(0,f.y,f.z)-vec3(0,.52,-.03),vec3(1.,.035,.015),.004));fb=min(fb,bx(vec3(0,f.y,f.z)-vec3(0,.18,-.03),vec3(1.,.035,.015),.004));r=U(r,vec2(max(fb*.85,4.6-p.x),54.));
  // poles, every 2.6 m: lamp post, hydrant, tree
  float n=clamp(round((p.x-6.6)/2.6),0.,30.);vec3 q=p-vec3(6.6+n*2.6,0,-.62);int k=int(mod(n,3.));
  if(k==0){r=U(r,vec2(min(cy(q-vec3(0,1.2,0),.045,1.25,.004),cy(q-vec3(0,.10,0),.085,.13,.012)),55.));r=U(r,vec2(length(q-vec3(0,2.5,0))-.15,55.5));}
  else if(k==1){float d=cy(q-vec3(0,.25,0),.095,.26,.015);d=min(d,length((q-vec3(0,.51,0))/vec3(1,.8,1))-.10);d=min(d,cy(q-vec3(0,.64,0),.03,.03,.005));d=min(d,cy(q-vec3(0,.03,0),.13,.03,.006));d=min(d,cy(q-vec3(0,.49,0),.118,.016,.006));vec3 a=vec3(abs(q.x),q.yz);d=min(d,cy(vec3(a.y-.34,a.x-.11,a.z),.045,.045,.006));d=min(d,cy(vec3(q.y-.34,q.z-.11,q.x),.06,.04,.006));r=U(r,vec2(d*.9,56.));}
  else {r=U(r,vec2(cy(q-vec3(0,.9,0),.11+.05*smoothstep(.4,0.,q.y),1.,.01)*.8,57.));float d=length(q-vec3(0,2.25,-.1))-.62;d=sm(d,length(q-vec3(.48,2.0,0))-.42,.1);d=sm(d,length(q-vec3(-.48,1.98,-.1))-.44,.1);r=U(r,vec2((d+.03*sin(q.x*13.)*sin(q.y*13.)*sin(q.z*13.))*.75,58.));}
  // hedges and houses behind the fence
  vec3 b=p-vec3(0,0,-5.6);float m=floor(p.x/5.2);b.x=p.x-(m+.5)*5.2;float hb=bx(b-vec3(0,1.1,0),vec3(1.75,1.15,1.),.01);r=U(r,vec2(max(hb,5.-p.x),59.+.02*mod(m,3.)));vec3 g=b-vec3(0,2.25,0);float ro=max(dot(vec2(g.y,abs(g.x)),vec2(.80,.60))-1.18,-g.y);ro=max(ro,abs(g.z)-1.15);r=U(r,vec2(max(ro,5.-p.x),60.));
  vec3 u=p-vec3(0,.35,-3.2);u.x=mod(p.x,1.5)-.75;float hd=length(u/vec3(.82,.72,.5))*.5-.5;r=U(r,vec2(max(hd,4.9-p.x),58.));
  return r;}
vec2 map(vec3 p){
  float hb=bx(p-vec3(.325,1.9,-.05),vec3(4.05,2.2,2.0),.0);vec2 r=hb>.2?vec2(hb,1.):house(p);
  r=U(r,street(p));r=U(r,dog(p));r=U(r,props(p));if(humOn>.5)r=U(r,person(p));
  if(leashOn>.01){float d=1e3;vec3 c=(LS[0].xyz+LS[8].xyz)*.5;float b=length(p-c)-length(LS[0].xyz-LS[8].xyz)*.5-.5;if(b>.1)d=b;else for(int i=0;i<8;i++)d=min(d,bn(p,LS[i],LS[i+1]));r=U(r,vec2(d,29.));}
  return r;}
vec3 nrm(vec3 p,float e){vec3 n=vec3(0);for(int i=0;i<4;i++){vec3 k=.5773*(2.*vec3(float(((i+3)>>1)&1),float((i>>1)&1),float(i&1))-1.);n+=k*map(p+k*e).x;}return normalize(n);}
float shade(vec3 p){float t=.015;SH=true;float o=1.;for(int i=0;i<48;i++){vec3 q=p+SUN*t;float d=map(q).x;if(d<.0012){o=0.;break;}t+=clamp(d,.006,.5);if(t>3.6)break;}SH=false;return o;}
float ln(float x,float per,float w){float f=fract(x/per);return min(f,1.-f)*per<w?1.:0.;}
vec3 gN;
vec3 furCol(vec3 p){
  vec3 tan_=vec3(.86,.53,.25),blk=vec3(.23,.19,.20),wht=vec3(.985,.95,.89),brn=vec3(.74,.40,.18);
  float dt=torso(p),dn=neck(p),dh=head(hl(p)),dl=1e3,dT=tail(p);int li=0;for(int i=0;i<4;i++){float d=leg(p,i);if(d<dl){dl=d;li=i;}}
  vec3 q=p;float m=min(min(dt,dn),min(dh,min(dl,dT)));
  if(dh<=m+1e-5||(dh<dn&&dh<dt+.02&&dh<dl)){vec3 h=hl(p);float z=abs(h.z),w=(ns(h.xy*60.)-.5)*.010;vec3 c=brn;
    float bl=.010+.055*smoothstep(.02,.10,h.x)-.006*smoothstep(.0,.07,h.y);
    if((h.x>-.01&&z<bl+w)||h.x>.088+w*1.2-h.y*.25||h.y<-.052+w)c=wht;
    float mk=2.1*pow(max(.140-h.x,0.),1.5),mf=-.0075*sin(3.1416*clamp(z/.031,0.,1.))*smoothstep(.130,.150,h.x);
    float my=-.041+mk+mf,sl=3.1*sqrt(max(.140-h.x,0.)),fw=sqrt(max(.12,1.-pow(dot(gN,hU),2.)));
    if(h.x>.082&&h.y<0.&&abs(h.y-my)/sqrt(1.+sl*sl)<.0021*fw)c=vec3(.16,.10,.11);
    if(z<.0016&&h.x>.15&&h.y<-.02&&h.y>my)c=vec3(.16,.10,.11);
    return c;}
  if(dT<=m+1e-5){float a=length(p-J[8].xyz);float e=length(p-J[12].xyz);return e<.062+.008*ns(p.xy*80.)?wht:(a<.18?blk:tan_);}
  if(dl<dt-.004){int k=13+li*5;float y=p.y-J[k+3].y,w=(ns(p.xz*70.+p.y*50.)-.5)*.03;
    vec3 c=length(p-J[k+3].xyz)<(li<2?.135:.105)+w?wht:tan_;
    vec3 t=p-J[k+4].xyz;if(t.x>.006&&t.y>-.018&&t.y<.04&&abs(abs(t.z)-.0085)<.0016)c=vec3(.2,.13,.13);return c;}
  vec3 nx=normalize(J[7].xyz-J[5].xyz),pf=p-J[5].xyz;pf-=nx*dot(pf,nx);float th=dot(pf,normalize(vec3(nx.y,-nx.x,0.)));
  if(dn<dt+.004)return th>.018+(ns(q.xy*40.)-.5)*.03?wht:tan_;
  vec3 sd=normalize(J[2].xyz-J[0].xyz),su=normalize(vec3(0,1,0)-sd*sd.y);float tt=dot(p-J[0].xyz,sd)/max(length(J[2].xyz-J[0].xyz),.1);
  float qx=mix(-.205,.15,tt),yy=dot(p-J[0].xyz-sd*dot(p-J[0].xyz,sd),su);vec2 qq=vec2(qx,yy+.39);float w=(ns(qq*22.+3.)-.5)*.05+(ns(qq*70.)-.5)*.014;
  if(yy>.018+w+.25*max(0.,qx-.10)+.10*max(0.,-qx-.22)&&qx<.215+w)return blk;
  if(yy<-.062+w*.7||dot(p-J[3].xyz,normalize(vec3(1.,-.45,0.)))>.035+w*.5)return wht;return tan_;}
vec4 col(vec3 p,float id,vec3 n){
  if(id<1.5){if(n.y<.5)return vec4(.78,.74,.68,0);if(p.x<-.10){vec2 c=floor(p.xz/.32);vec3 k=mod(c.x+c.y,2.)<.5?vec3(.93,.91,.86):vec3(.66,.76,.76);if(ln(p.x,.32,.003)+ln(p.z,.32,.003)>0.)k*=.7;return vec4(k,0);}if(p.x<.0)return vec4(.55,.38,.25,0);
    float zc=p.z/.15,r=floor(zc),x=p.x/1.15+h1(vec2(r,2.))*3.;vec3 c=mix(vec3(.80,.60,.40),vec3(.87,.68,.47),h1(vec2(r,floor(x))));float g=ns(vec2(p.x*3.,p.z*46.+r*9.));g=smoothstep(.46,.5,g)*smoothstep(.56,.5,g);c*=1.-.07*g;if(ln(p.z,.15,.0028)>0.||min(fract(x),1.-fract(x))*1.15<.0028)c*=.60;return vec4(c,0);}
  if(id<3.5){ if(p.x<-3.46||p.x>4.12||p.z<-1.82||n.y>.5||p.z>1.74){vec3 c=vec3(.96,.90,.80);if(p.z<1.74&&n.y<.5&&ln(p.y,.16,.004)>0.)c*=.80;return vec4(c,0);}
    float u=id<2.5?p.x:p.z;if(p.x<-.10){vec3 c=vec3(.98,.87,.60);if(id<2.5&&p.y>.88&&p.y<1.28&&p.x<-1.4){c=vec3(.97,.96,.92);if(ln(u,.10,.0025)+ln(p.y-.88,.10,.0025)>0.)c*=.80;}return vec4(c,0);}
    vec3 c=vec3(.96,.80,.68);if(p.y>.12&&p.y<.78){c=vec3(.50,.69,.68);if(ln(u,.16,.0035)>0.)c*=.82;}if(abs(p.y-.79)<.016)c=vec3(.97,.94,.88);if(abs(abs(p.y-.79)-.016)<.003)c*=.45;return vec4(c,0);}
  if(id<4.4)return vec4(.97,.94,.88,0);if(id<4.7)return vec4(.45,.29,.2,0);
  if(id<5.2){vec2 h=vec2(1.28,.43),a=h-abs(p.xz-vec2(1.95,-.56));float b=min(a.x,a.y);vec3 c=vec3(.90,.42,.36);if(b<.10)c=vec3(.97,.86,.70);if(b<.045)c=vec3(.90,.42,.36);if(b>.10){vec2 e=p.xz/.2;e.x+=.5*mod(floor(e.y),2.);if(length(fract(e)-.5)<.17)c=vec3(.97,.80,.62);}return vec4(c,0);}
  if(id<5.6){vec3 c=vec3(.80,.38,.32);if(abs(n.x)>.7)return vec4(.96,.90,.80,0);float v=p.y*1.25;if(ln(v,.22,.006)>0.||ln(p.x+.14*mod(floor(v/.22),2.),.28,.005)>0.)c*=.78;return vec4(c,0);}
  if(id<5.9)return vec4(p.y>3.?vec3(.72,.40,.34):vec3(.85,.50,.40),0);
  if(id<6.2)return vec4(.25,.45,.58,0);if(id<6.7)return vec4(.31,.53,.66,0);
  if(id<7.1){vec3 c=vec3(.55,.74,.70);float x=p.x+2.45;if(n.z>.5){vec2 g=vec2(mod(x+.93,.465)-.2325,p.y-.45);vec2 a=abs(g)-vec2(.19,.34);float e=max(a.x,a.y);if(abs(e)<.004)c*=.6;if(length(g-vec2(.14,.22))<.016)c=vec3(.3,.25,.22);if(p.y<.07)c=vec3(.36,.45,.45);}return vec4(c,0);}
  if(id<7.3)return vec4(.98,.76,.30,0);if(id<7.6)return vec4(.80,.57,.36,0);
  if(id<7.85){vec3 c=vec3(.93,.52,.44);if(n.z>.5&&abs(p.y-1.19)<.006)c*=.5;return vec4(c,0);}if(id<7.95)return vec4(.96,.62,.24,0);
  if(id<8.7){vec3 c=id<8.3?vec3(.93,.30,.27):vec3(.28,.55,.86);int i=id<8.3?0:1;vec3 b=pl(p,i);if(length(b.xz)>.085&&abs(b.y-.034)<.017){float a=atan(b.z,b.x)*9.;vec2 d=vec2(fract(a)-.5,(b.y-.034)/.017);if(length(d*vec2(1.3,1.))<.42)c=vec3(1,.95,.86);}return vec4(c,0);}
  if(id<9.2)return vec4(mix(vec3(.62,.36,.18),vec3(.76,.47,.25),step(.5,h1(floor(p.xz/.021+.5)))),0);if(id<9.7)return vec4(p.x*9.+p.z*14.>floor(p.x*9.+p.z*14.)+.86?vec3(.93,.98,1):vec3(.62,.85,.97),0);
  if(id<10.5)return vec4(.20,.68,.64,0);if(id<11.2)return vec4(.56,.50,.80,0);if(id<11.7)return vec4(.97,.92,.83,0);
  if(id<12.2){vec3 q=pl(p,4);return vec4(abs(q.x-.005)<.022&&q.y>.055&&abs(q.z)<.02?vec3(1):vec3(.90,.28,.30),0);}if(id<12.7)return vec4(.98,.97,.94,0);
  if(id<13.2&&P[5].w>.01&&length(p-P[5].xyz)<.25)return vec4(.30,.62,.42,0);if(id<13.5)return vec4(.98,.96,.91,0);
  if(id<14.2&&P[6].w>.01&&length(p-P[6].xyz)<.4){vec3 c=mix(vec3(.88,.24,.22),vec3(.62,.80,.93),frost*smoothstep(.30,.42,ns(p.xy*55.)+frost*.35));return vec4(c,0);}
  if(id<14.2){vec2 q=p.xy;vec3 c=mix(vec3(.78,.92,.98),vec3(.42,.73,.95),smoothstep(1.2,2.0,q.y));if(length((q-vec2(-2.3,1.72))*vec2(1,1.6))<.10||length((q-vec2(-2.2,1.70))*vec2(1,1.6))<.08)c=vec3(1);if(q.y<1.42+.05*sin(q.x*9.))c=vec3(.50,.74,.42);c=mix(c,vec3(.10,.13,.28),nightW);if(nightW>.5&&length(q-vec2(-1.85,1.80))<.055)c=vec3(1,.97,.82);return vec4(c,1);}
  if(id<14.7)return vec4(.82,.57,.28,0);if(id<15.2){vec3 q=pl(p,7);float a=atan(q.x,q.z);return vec4(abs(q.y-.062)<.036?(abs(q.y-.062)<.010&&abs(a)<.7?vec3(.55,.30,.12):vec3(1.,.86,.40)):vec3(.78,.53,.27),0);}if(id<15.7)return vec4(.88,.28,.25,0);
  if(id<16.5)return vec4(.74,.70,.36,0);if(id<17.5){vec3 q=pl(p,9);return vec4(abs(q.y-.07)<.016?vec3(1):vec3(.95,.45,.36),0);}if(id<18.5)return vec4(.99,.98,.96,0);
  if(id<19.2)return vec4(p.y>.27?vec3(.95,.92,.86):vec3(.95,.66,.38),0);if(id<19.7)return vec4(.33,.60,.36,0);
  vec3 d=dl(p);
  if(id<20.5)return vec4(furCol(d),0);if(id<21.5)return vec4(.55,.28,.14,0);
  if(id<22.5){vec3 q=hl(d)-vec3(.181,-.011,0);return length(q-vec3(.008,.010,.006))<.0062?vec4(.75,.72,.78,1):vec4(.13,.10,.12,0);}
  if(id<23.5){vec3 q=hl(d);q.z=abs(q.z);vec3 e=(q-vec3(.066,.020,.0435))/.0200;float l=1.-blink*1.95;
    if(e.y>l+.02){vec3 k=furCol(d);if(blink>.8&&abs(e.y+.25-.35*e.x*e.x)<.13)k=vec3(.12,.08,.09);return vec4(k,0);}if(e.y>l-.16&&blink>.1)return vec4(.1,.07,.08,1);
    vec3 h=hl(d);h=(h-vec3(.066,.020,h.z>0.?.0435:-.0435))/.0200;float sg=hl(d).z>0.?1.:0.;
    if(length(h-normalize(vec3(.72,.55,sg>0.?.45:-.15)))<.33)return vec4(1);if(length(h-normalize(vec3(.8,-.45,sg>0.?.35:-.7)))<.17)return vec4(.8,.7,.65,1);return vec4(.12,.075,.07,1);}
  if(id<24.5)return vec4(.16,.55,.72,0);if(id<25.5)return vec4(1,.80,.25,0);if(id<26.5)return vec4(.96,.50,.54,0);if(id<27.5)return vec4(.16,.14,.18,0);if(id<28.5)return vec4(.92,.26,.28,0);if(id<29.5)return vec4(.88,.30,.28,0);
  if(id<30.5)return vec4(.96,.72,.28,0);if(id<31.5)return vec4(.27,.36,.56,0);
  if(id<32.5){vec3 q=p-HJ[3].xyz,s=normalize(cross(hhF,vec3(0,1,0)));vec3 l=vec3(dot(q,hhF),q.y,abs(dot(q,s)));if(l.x>.03&&length((l-vec3(.083,.006,.036)).yz*vec2(.75,1.))<.0105)return vec4(.12,.08,.09,1);if(l.x>.04&&abs(l.y-.040)<.0035&&abs(l.z-.037)<.017)return vec4(.25,.15,.11,1);if(l.x>.04&&abs(l.y+.046-l.z*l.z*9.)<.0032&&l.z<.026)return vec4(.45,.18,.16,1);return vec4(.93,.69,.54,0);}
  if(id<33.5)return vec4(.28,.17,.13,0);if(id<34.5)return vec4(.97,.96,.94,0);
  if(id<35.2){vec2 q=p.xy-vec2(1.55,1.50);vec3 c=vec3(.45,.29,.2);if(abs(q.x)<.25&&abs(q.y)<.18){c=vec3(.99,.93,.82);q.y+=.0;float e=length((q-vec2(0,-.045))/vec2(.062,.048))-1.;e=min(e,length((vec2(abs(q.x),q.y)-vec2(.075,.015))/vec2(.024,.033))-1.);e=min(e,length((vec2(abs(q.x),q.y)-vec2(.030,.055))/vec2(.024,.036))-1.);if(e<0.)c=vec3(.93,.42,.33);}return vec4(c,0);}
  if(id<35.7){vec2 q=p.xy-vec2(2.42,1.58);vec3 c=vec3(.45,.29,.2);if(abs(q.x)<.14&&abs(q.y)<.20){c=vec3(.44,.66,.66);if(q.y<-.04+.05*sin(q.x*16.))c=vec3(.95,.66,.38);if(length(q-vec2(.04,.09))<.04)c=vec3(1,.9,.6);}return vec4(c,0);}
  if(id<36.7){float a=.27-abs(p.z-.72);vec3 c=vec3(.36,.55,.50);if(a<.075)c=vec3(.97,.88,.70);if(a<.035)c=vec3(.90,.52,.36);if(a>.075&&abs(abs(fract(p.x/.30)-.5)*.30-abs(p.z-.72)*.75)<.016)c=vec3(.97,.88,.70);return vec4(c,0);}
  if(id<37.7){vec3 c=vec3(.80,.36,.30);if(id>37.2){vec2 q=vec2(p.z-.55,p.y-1.);q.y=abs(q.y)-.47;vec2 a=abs(q)-vec2(.25,.34);if(abs(max(a.x,a.y))<.006)c*=.7;}else c=vec3(.97,.94,.88);return vec4(c,0);}if(id<38.5){vec2 q=abs(p.xz-vec2(3.72,.55))/vec2(.22,.36);float m=max(q.x,q.y);vec3 c=vec3(.74,.55,.30);if(m>.70&&m<.84)c=vec3(.45,.26,.14);else if(m<.70&&sin(p.z*90.)>.2)c*=.90;return vec4(c,0);}
  if(id<50.5){vec3 c=vec3(.52,.76,.42);if(ns(p.xz*vec2(5.,3.))>.62)c=vec3(.47,.70,.38);return vec4(c,0);}
  if(id<51.5){vec3 c=vec3(.84,.82,.79);if(ln(p.x,1.2,.006)>0.)c*=.72;return vec4(c,0);}if(id<52.5)return vec4(.72,.70,.68,0);if(id<53.5){vec3 c=vec3(.42,.43,.48);if(abs(p.z-2.9)<.05&&fract(p.x/1.6)<.55)c=vec3(.95,.88,.6);return vec4(c,0);}
  if(id<54.5)return vec4(.97,.96,.93,0);if(id<55.2)return vec4(.26,.40,.40,0);if(id<55.7)return vec4(mix(vec3(1,.95,.80),vec3(1,.90,.55),nightW),1);
  if(id<56.5)return vec4(.90,.30,.25,0);if(id<57.5)return vec4(.58,.40,.27,0);if(id<58.5){return vec4(ns(p.xy*9.+p.z*6.)>.6?vec3(.36,.63,.36):vec3(.42,.70,.40),0);}
  if(id<59.9){float m=floor(p.x/5.2);vec3 c=mod(m,3.)<.5?vec3(.95,.80,.66):mod(m,3.)<1.5?vec3(.66,.80,.86):vec3(.93,.90,.78);vec2 q=vec2(p.x-(m+.5)*5.2,p.y);if(n.z>.5){vec2 w=abs(vec2(abs(q.x)-1.,q.y-1.35))-vec2(.32,.38);float e=max(w.x,w.y);if(e<0.)c=vec3(.55,.78,.90);if(e>0.&&e<.05)c=vec3(.98,.96,.92);vec2 d2=abs(q-vec2(0,.85))-vec2(.32,.85);if(max(d2.x,d2.y)<0.)c=vec3(.75,.38,.32);}return vec4(c,0);}
  if(id<60.5){vec3 c=vec3(.62,.36,.34);if(n.z>.7)c=vec3(.97,.93,.86);return vec4(c,0);}
  return vec4(1,0,1,1);}
vec3 sky(vec3 d){float y=d.y;vec3 c=mix(vec3(.80,.93,.98),vec3(.40,.70,.94),smoothstep(.0,.6,y));vec2 q=vec2(atan(d.x,-d.z)*3.,y*5.);float e=1e3;for(int i=0;i<7;i++){vec2 o=vec2(-4.+float(i)*1.35,1.1+.8*sin(float(i)*2.3));for(int j=0;j<3;j++)e=min(e,length((q-o-vec2(float(j)*.32-.32,j==1?.10:0.))*vec2(1,1.25))-.24-.06*float(j==1));}if(e<0.)c=mix(vec3(1),vec3(.86,.93,.98),step(0.,e+.05)*0.);
  if(y<.10+.03*sin(q.x*2.)+.015*sin(q.x*5.3))c=vec3(.55,.78,.56);vec3 nn=mix(vec3(.13,.17,.36),vec3(.07,.09,.22),smoothstep(0.,.7,y));return mix(c,nn,nightW);}
void main(){
  vec2 u=(gl_FragCoord.xy*2.-R)/R.y;vec3 f=normalize(cA-cP),r=normalize(cross(f,vec3(0,1,0))),up=cross(r,f);
  vec3 d=normalize(f+(u.x*r+u.y*up)*tan(radians(fov)*.5));float t=.25;vec2 h=vec2(1,0);bool hit=false;
  for(int i=0;i<170;i++){h=map(cP+d*t);if(h.x<.00035*t){hit=true;break;}t+=h.x*.94;if(t>45.)break;}
  if(!hit&&t<40.&&h.x<.02)hit=true;
  if(!hit){o0=vec4(-d,60.);o1=vec4(sky(d),199.75);return;}
  vec3 p=cP+d*t;vec3 n=nrm(p,h.y>19.8&&h.y<29.?.0009:max(.0007,.0005*t));gN=n;
  if(h.y==20.){vec3 q=dl(p);float c=cos(D.w),s=sin(D.w);gN=vec3(c*n.x+s*n.z,n.y,-s*n.x+c*n.z);}
  vec4 c=col(p,h.y,n);float lit=1.;
  if(c.a<.5){float nl=dot(n,SUN);lit=smoothstep(.10,.14,nl);if(lit>0.)lit*=shade(p+n*.005);
    if(h.y<5.3&&p.x>.2&&p.x<4.&&n.y>.5){vec2 q=p.xz-vec2(2.7,.75);vec2 w=vec2((q.x+q.y*.3)/.62,q.y/.36);float m=max(abs(w.x),abs(w.y));if(m<1.&&min(abs(w.x),abs(w.y))>.045)lit+=lit*.8*(1.-nightW);}
  } else lit=-1.;
  if(h.y==20.){vec3 q=dl(p);if(head(hl(q))<min(neck(q),torso(q)))n=-d;}
  if(h.y>22.6&&h.y<23.4&&blink>.8)h.y=20.;
  o0=vec4(n,t);o1=vec4(c.rgb,floor(h.y*2.+.5)+(lit<0.?.75:lit*.25));}`;
export const CP=`#version 300 es
precision highp float;uniform sampler2D A,B;uniform vec2 R;uniform float SS,night,ghost;out vec4 o;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
vec4 a(ivec2 p){return texelFetch(A,clamp(p,ivec2(0),ivec2(R*SS)-1),0);}
float I(ivec2 p){return floor(texelFetch(B,clamp(p,ivec2(0),ivec2(R*SS)-1),0).a);}
void main(){vec3 s=vec3(0);float gc=0.;int K=int(SS);
  for(int y=0;y<K;y++)for(int x=0;x<K;x++){ivec2 p=ivec2(gl_FragCoord.xy)*K+ivec2(x,y);vec4 c=a(p),b=texelFetch(B,p,0);float id=floor(b.a),l=fract(b.a);if(id>=40.&&id<58.)gc+=1.;
    vec3 k=b.rgb;if(l<.7){float L=l*4.;vec3 sh=k*vec3(.66,.62,.76);k=L<=1.?mix(sh,k,L):mix(k,min(vec3(1),k*vec3(1.16,1.12,.98)+.05),(L-1.)/.8);}
    if(id!=199.&&l<.7)k=mix(k,k*vec3(.40,.46,.78)+vec3(.0,.01,.05),night);
    float w=SS*clamp(2.3/c.w+.62,.95,2.1)*(.82+.36*ns(vec2(p)/SS/26.));float e=0.;
    for(int i=0;i<4;i++){float q=float(i)*.7854;ivec2 v=ivec2(round(vec2(cos(q),sin(q))*w));vec4 m=a(p+v),n=a(p-v);
      float dd=abs(m.w+n.w-2.*c.w)/c.w;bool fur=id>=40.&&id<41.&&I(p+v)==id&&I(p-v)==id;float tk=mix(1.,2.4,smoothstep(4.,12.,c.w));e=max(e,fur?smoothstep(.014,.026,dd):smoothstep(.010*tk,.020*tk,dd));
      if(I(p+v)!=id||I(p-v)!=id)e=max(e,1.);
      float nn=min(dot(m.xyz,n.xyz),min(dot(c.xyz,m.xyz),dot(c.xyz,n.xyz)));e=max(e,(id>=40.&&id<41.)?smoothstep(.10,-.15,nn):smoothstep(.62,.45,nn));}
    if(id==199.)e*=.0;s+=mix(k,vec3(.10,.07,.10),e*.94);}
  s/=float(K*K);if(ghost>0.){gc/=float(K*K);o=vec4(mix(vec3(.02,.50,.10),vec3(.55,1.,.38),smoothstep(.05,.95,dot(s,vec3(.35,.5,.15))))*gc,gc);return;}vec2 g=gl_FragCoord.xy;s*=.985+.03*ns(g/2.2);vec2 v=g/R-.5;s*=1.-.28*dot(v,v);o=vec4(s,1);}`;
