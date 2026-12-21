// paw landings from the rig (for footstep sounds), skipping moments when the dog is off screen or being teleported
import {dog,dogSpec,DURATION} from './tl.js'; import fs from 'node:fs'; const cuts=dogSpec.path.filter(p=>p[4]).map(p=>p[0]),o=[]; const prev=[0,0,0,0];
for(let i=0;i<DURATION*120;i++){const t=i/120,P=dog.pose(t);for(let l=0;l<4;l++){const y=P.J[13+l*5+3][1]-.022;if(prev[l]>.008&&y<=.008&&!cuts.some(c=>Math.abs(c-t)<.25))o.push([+t.toFixed(2),P.r.x<4.2?0:1]);prev[l]=y;}}
fs.writeFileSync('steps.json',JSON.stringify(o));console.log(o.length);
