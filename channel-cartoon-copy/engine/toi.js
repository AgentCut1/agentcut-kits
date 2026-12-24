// TOI-style cast: ball people with a half-lidded deadpan face, flat light, painted set plates behind.
import {THREE,mat} from './engine.js';import {V,cvs,person} from './ball.js';
export const NAVY='#1d1a4a';
// face on the ball. f: lid (0 open .. 1 shut), lookX lookY, brow (raise), browA (angry tilt), smirk (-1..1), open (mouth), wide (surprise), stache
export function drawToi(T,f={}){const{g,w,h}=T.userData,k=w/2048;g.setTransform(1,0,0,1,0,0);g.fillStyle='#ffffff';g.fillRect(0,0,w,h);g.setTransform(k,0,0,k,512*k,512*k);
 const F={lid:.48,lookX:0,lookY:0,brow:0,browA:0,smirk:.25,open:0,wide:0,...f};g.lineCap=g.lineJoin='round';const lid=Math.max(0,F.lid-F.wide*.6);
 for(const s of[-1,1]){const x=s*128,y=-10,rx=100+F.wide*8,ry=66+F.wide*24;
  g.save();g.beginPath();g.ellipse(x,y,rx,ry,0,0,7);g.clip();g.fillStyle='#ffffff';g.fillRect(x-rx,y-ry,rx*2,ry*2);
  const px=x+F.lookX*34,py=y+F.lookY*22+10*lid;g.fillStyle='#6a4fc0';g.beginPath();g.ellipse(px,py,50,56,0,0,7);g.fill();g.fillStyle=NAVY;g.beginPath();g.ellipse(px,py,26,30,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(px+12,py-14,9,0,7);g.fill();
  // heavy upper lid
  const ly=y-ry+ry*2*lid;g.fillStyle='#ffffff';g.fillRect(x-rx-4,y-ry-4,rx*2+8,ly-(y-ry)+4);g.strokeStyle=NAVY;g.lineWidth=34;g.beginPath();g.moveTo(x-rx,ly+(s*F.browA*6));g.lineTo(x+rx,ly-(s*F.browA*6));g.stroke();g.restore();
  g.strokeStyle=NAVY;g.lineWidth=20;g.beginPath();g.ellipse(x,y,rx,ry,0,lid<.12?0:.15,lid<.12?7:Math.PI-.15);g.stroke();
}
 const my=165;g.strokeStyle=NAVY;g.lineWidth=16;
 if(F.open>.08){const mw=34+30*F.wide,mh=18+70*F.open;g.fillStyle='#3a1f3a';g.beginPath();g.ellipse(F.smirk*20,my+mh*.3,mw,mh*.6,0,0,7);g.fill();g.stroke();}
 else{g.beginPath();g.moveTo(-40+F.smirk*18,my+F.smirk*6);g.quadraticCurveTo(10+F.smirk*20,my+F.smirk*20,52+F.smirk*10,my-F.smirk*22);g.stroke();}
 if(F.stache){g.strokeStyle=NAVY;g.lineWidth=22;g.fillStyle='#ece8df';for(const k of[0,1])for(const s of[-1,1]){g.beginPath();g.ellipse(s*52,my-30,72,34,s*.2,0,7);k?g.fill():g.stroke();}}
 T.needsUpdate=true;}
// cast: one TOI-styled ball person
export function tp(o,stache=0){const c=person(o);c.head.scale.setScalar(1.42);c.head.position.y=.385;c.head.traverse(o=>{if(o.material?.uniforms?.map?.value===c.T)o.material.uniforms.emi.value=.37;if(o.geometry?.type==='CylinderGeometry'){o.scale.x*=1.5;o.scale.z*=1.9;o.position.z+=.03;}});
 c.toi=f=>drawToi(c.T,{...(stache?{stache:1}:{}),...f});const p=c.pose;c.pose=(o={})=>{const{face,...r}=o;p({hip:.30,...r});if(face!==null)c.toi(face??{});};c.pose({});return c;}
export function cast(){return{sami:tp({hood:0xf28a1e,hood2:0xd06a0c,pants:0x5f6577,fid:.100}),
 coach:tp({kind:'cap',hair:0x6c3fb5,hood:0x7a4fd0,hood2:0x5d39ad,pants:0x7a4fd0,fid:.1012}),
 max:tp({kind:'cap',hair:0xe0332c,hood:0x2c4a8c,hood2:0x1f3770,pants:0x2b2f3a,fid:.1024}),
 mom:tp({kind:'mom',hair:0x6b3f22,hood:0x2f9a93,hood2:0x24807a,pants:0x43507e,fid:.1036}),
 gpa:tp({hair:0xe8e4da,hood:0x8a5a3a,hood2:0x6e4429,pants:0x4b4f5c,fid:.1048},1)};}
// painted plate behind the action: fills the camera view at distance d
export function plate(img){const t=new THREE.Texture(img);t.colorSpace=THREE.SRGBColorSpace;t.needsUpdate=true;const m=mat({map:t,kind:1,emi:.386,id:.9});const q=new THREE.Mesh(new THREE.PlaneGeometry(1,1),m);q.userData.noShadow=1;
 q.fit=(cam,d,z=1,ox=0,oy=0)=>{const h=2*d*Math.tan(cam.fov*Math.PI/360)*1.04*z;q.scale.set(h*16/9,h,1);q.quaternion.copy(cam.quaternion);q.position.copy(cam.position).add(cam.getWorldDirection(V()).multiplyScalar(d)).add(V(-ox*h*16/9,-oy*h,0).applyQuaternion(cam.quaternion));};return q;}
// soft toon contact shadow
export function blob(c=0x000000,a=.25){const m=mat({c,id:.95});const q=new THREE.Mesh(new THREE.CircleGeometry(.22,32),m);q.rotation.x=-Math.PI/2;q.position.y=.002;return q;}
