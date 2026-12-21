// self-check: no NaN, planted feet must not slide, legs must not over-stretch, nothing may jump between frames (except cuts)
import {dog,dogSpec,state,DURATION} from './tl.js'; const d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
const cuts=dogSpec.path.filter(p=>p[4]).map(p=>p[0]);let ext=[0],jump=[],prev,nan=0,sl=[];
for(let i=0;i<DURATION*60;i++){const t=i/60,S=state(t),P=S.P;if([...P.J.flat(),...S.cam.pos,...S.cam.at,...S.pr.flat(),...S.u.ls.flat(),...(S.own?S.own.J.flat():[])].some(Number.isNaN))nan=nan||t;
 const W=P.J.map(q=>P.toW(q));for(let l=0;l<4;l++){const k=13+l*5,e=d(P.J[k],P.J[k+2])/(l<2?.310:.333);if(e>ext[0])ext=[e,t];}
 if(prev&&!cuts.some(c=>Math.abs(c-t)<.02)){W.forEach((q,j)=>{const m=d(q,prev[j]);if(m>.07)jump.push([+(m*1000).toFixed(0),j,+t.toFixed(2)]);});for(let l=0;l<4;l++){const k=13+l*5+3;if(W[k][1]<.0225&&prev[k][1]<.0225){const m=Math.hypot(W[k][0]-prev[k][0],W[k][2]-prev[k][2]);if(m>.004)sl.push([+(m*1000).toFixed(0),l,+t.toFixed(2)]);}}}
 prev=W;}
const grp=a=>{const o={};a.forEach(x=>{const k=Math.floor(x[2]*2)/2;if(!o[k]||o[k][0]<x[0])o[k]=x;});return Object.values(o).map(x=>x.join('/')).join('  ');};
console.log({nan,ext});console.log('jumps mm/joint/t:',grp(jump));console.log('slides mm/leg/t:',grp(sl));
