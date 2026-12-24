// Video 16 flat 2D inserts over the cartoon, TOI style: white cards, thick navy outline, pop in. Units 1920x1080, t = cartoon seconds.
const F=new FontFace('Baloo','url(assets/baloo2.woff2)',{weight:'400 800'});await F.load();document.fonts.add(F);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),pop=x=>x<=0?0:x>=1.2?1:1-Math.exp(-8*x)*Math.cos(13*x),NV='#1d1a4a',PU='#6a4fc0',GD='#ffc93c';
// time cards [start,end,text]
const CARDS=[[6.0,8.4,'TUESDAY'],[25.1,27.4,'THAT NIGHT'],[36.3,38.6,'FRIDAY'],[42.5,44.4,'2 WEEKS LATER'],[60.0,62.2,'1 MONTH LATER'],[90.4,92.6,'ALL AFTERNOON'],[101.0,103.0,'NEXT MORNING'],[114.5,116.0,'THAT EVENING']];
export function overlay(g,t,W,H){const k=W/1920;g.save();g.setTransform(k,0,0,k,0,0);g.textBaseline='middle';g.textAlign='center';g.lineJoin='round';
 const f=(s,w=800)=>g.font=`${w} ${s}px Baloo`,in_=(a,b)=>t>=a&&t<b,sc=(a,b)=>{const u=t-a,o=b-t;return pop(u/.35)*cl(o/.18);},
  at=(x,y,s,fn,r=0)=>{if(s<=.01)return;g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);fn();g.restore();},
  card=(w,h,fill='#fff',r=26)=>{g.fillStyle=NV;g.beginPath();g.roundRect(-w/2+8,-h/2+10,w,h,r);g.fill();g.fillStyle=fill;g.beginPath();g.roundRect(-w/2,-h/2,w,h,r);g.fill();g.lineWidth=9;g.strokeStyle=NV;g.stroke();},
  text=(s,x,y,size,c=NV)=>{f(size);g.fillStyle=c;g.fillText(s,x,y);};
 for(const[a,b,s]of CARDS)if(in_(a,b)){f(78);const w=g.measureText(s).width+110;at(960,130,sc(a,b),()=>{card(w,128);text(s,0,6,78);},-.02);}
 // eye "click": something clicks behind your eyes
 if(in_(13.4,15.4)){const s=sc(13.4,15.4),u=t-13.4;at(1480,330,s,()=>{card(300,300,'#fff',150);g.fillStyle=PU;g.beginPath();g.ellipse(0,0,95,60,0,0,7);g.fill();g.fillStyle=NV;g.beginPath();g.arc(0,0,34,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(12,-12,11,0,7);g.fill();
  for(let i=0;i<2;i++){const r=cl((u-.25-i*.2)/.5);if(r>0&&r<1){g.globalAlpha=1-r;g.lineWidth=12;g.strokeStyle=GD;g.beginPath();g.arc(0,0,150+120*r,0,7);g.stroke();g.globalAlpha=1;}}
  if(u>.25)at(0,-200,pop((u-.25)/.3),()=>{card(220,92,GD,46);text('CLICK',0,4,58);});});}
 // "in socks"
 if(in_(17.6,19.4))at(1440,860,sc(17.6,19.4),()=>{card(330,110,'#fff');text('IN SOCKS',0,5,62);},.04);
 // 40 pancakes
 if(in_(39.5,41.0)){const n=Math.min(40,Math.floor((t-39.5)/.8*40));at(1500,300,sc(39.5,41.0),()=>{card(300,200,GD,100);text(String(n),0,8,140);});}
 if(in_(41.2,42.4))at(1450,250,sc(41.2,42.4),()=>{card(360,110,'#fff');text('0 ON FLOOR',0,5,58);});
 // chess poster
 if(in_(42.6,45.0)){const s=sc(42.6,45.0);at(1500,450,s,()=>{card(430,520,'#fffaf0',18);g.fillStyle=GD;g.beginPath();g.moveTo(-90,-130);g.lineTo(-90,-200);g.lineTo(-45,-160);g.lineTo(0,-215);g.lineTo(45,-160);g.lineTo(90,-200);g.lineTo(90,-130);g.closePath();g.fill();g.lineWidth=8;g.strokeStyle=NV;g.stroke();
  text('CHESS CLUB',0,-60,62);text('CHAMPION',0,30,46,PU);text('MAX',0,130,110,'#e0332c');},.05);}
 // 9 moves + chess clock
 if(in_(50.6,52.6)){const s=sc(50.6,52.6),u=t-50.6;at(1480,300,s,()=>{card(360,240,'#fff',30);g.lineWidth=10;g.strokeStyle=NV;g.beginPath();g.arc(-80,-10,62,0,7);g.stroke();g.beginPath();g.moveTo(-80,-10);g.lineTo(-80+50*Math.sin(u*9),-10-50*Math.cos(u*9));g.stroke();text(String(Math.min(9,1+Math.floor(u*6))),70,-20,120);text('MOVES',70,70,42,PU);});}
 // score tally YOU v MAX
 const SC=[[52.9,'1 - 0'],[54.4,'2 - 0'],[55.6,'3 - 0'],[57.6,'3 - 1']];if(in_(52.9,59.0)){let cur=SC[0][1];for(const[a,s]of SC)if(t>=a)cur=s;at(960,960,sc(52.9,59.0),()=>{card(460,120,'#fff');f(40);g.fillStyle=PU;g.fillText('YOU',-160,4);g.fillStyle='#e0332c';g.fillText('MAX',160,4);text(cur,0,6,84);});}
 // sign-up list
 if(in_(62.6,64.4)){const u=t-62.6;at(1480,440,sc(62.6,64.4),()=>{card(400,430,'#fffaf0',18);const L=['JUGGLING','PIANO','PIE','SACK RACE'];L.forEach((s,i)=>{f(44);g.textAlign='left';g.fillStyle=NV;g.fillText(s,-120,-130+i*85);g.textAlign='center';if(u>.25+i*.25){g.lineWidth=12;g.strokeStyle='#2fa876';g.beginPath();g.moveTo(-170,-135+i*85);g.lineTo(-152,-115+i*85);g.lineTo(-125,-155+i*85);g.stroke();}});},-.04);}
 // music notes
 if(in_(71.7,79.8)){const fast=t>76.3&&t<77.2?2.5:t>77.2?.6:1;for(let i=0;i<5;i++){const ph=((t-71.7)*.45*fast+i/5)%1;g.globalAlpha=Math.sin(Math.PI*ph);at(1250+i*90+40*Math.sin(ph*6+i),760-520*ph,1,()=>{g.fillStyle=i%2?PU:NV;g.beginPath();g.ellipse(0,0,26,19,-.4,0,7);g.fill();g.fillRect(19,-88,9,88);g.fillRect(19,-88,40,12);});g.globalAlpha=1;}}
 // copy vs teach
 if(in_(86.7,90.2)){const u=t-86.7;at(1460,420,sc(86.7,90.2),()=>{card(430,300,'#fff');f(56);g.textAlign='left';g.fillStyle=NV;g.fillText('COPY',-170,-60);g.fillText('TEACH',-170,70);g.textAlign='center';g.lineWidth=14;g.strokeStyle='#2fa876';g.beginPath();g.moveTo(110,-65);g.lineTo(135,-40);g.lineTo(175,-95);g.stroke();if(u>1.2){text('?',150,70,110,'#e0332c');}});}
 // fast clock (afternoon)
 if(in_(90.5,93.4)){const u=t-90.5;at(1600,300,sc(90.5,93.4),()=>{card(220,220,'#fff',110);g.lineWidth=12;g.strokeStyle=NV;g.beginPath();g.moveTo(0,0);g.lineTo(60*Math.sin(u*14),-60*Math.cos(u*14));g.stroke();g.beginPath();g.moveTo(0,0);g.lineTo(40*Math.sin(u*1.2),-40*Math.cos(u*1.2));g.stroke();});}
 // try counter
 const TR=[[103.4,1],[104.9,1],[106.5,2],[107.4,3],[107.75,4],[108.1,5],[108.4,6],[108.8,7]];if(in_(103.4,111.5)){let n=1;for(const[a,v]of TR)if(t>=a)n=v;const gold=n===7;at(1600,170,sc(103.4,111.5),()=>{card(330,130,gold?GD:'#fff');text(`TRY ${n}`,0,6,76);},gold?.05:0);}
 g.restore();}
