"""draws tex/coin_h.png + coin_t.png"""
import os
from playwright.sync_api import sync_playwright
T = os.path.dirname(os.path.abspath(__file__))+'/tex/'
JS = """(t)=>{const c=document.createElement('canvas');c.width=c.height=1024;const g=c.getContext('2d');g.translate(512,512);
const h=t=='HEADS';let r=g.createRadialGradient(-120,-160,40,0,0,512);r.addColorStop(0,h?'#ffe27a':'#ff9aa8');r.addColorStop(1,h?'#e09a1c':'#b3173c');g.fillStyle=r;g.beginPath();g.arc(0,0,510,0,7);g.fill();
const ink=h?'#6b3a06':'#3d0414',hi=h?'#fff3b8':'#ffd9de';g.strokeStyle=ink;g.lineWidth=16;g.beginPath();g.arc(0,0,455,0,7);g.stroke();for(let i=0;i<48;i++){const a=i/48*6.2832;g.fillStyle=ink;g.beginPath();g.arc(Math.cos(a)*483,Math.sin(a)*483,8,0,7);g.fill()}
g.save();g.translate(0,-120);if(h){for(const[o,f]of[[10,ink],[0,hi]]){g.fillStyle=f;g.save();g.translate(o,o);g.beginPath();g.moveTo(-210,120);g.lineTo(-240,-130);g.lineTo(-110,-10);g.lineTo(0,-200);g.lineTo(110,-10);g.lineTo(240,-130);g.lineTo(210,120);g.closePath();g.fill();g.restore()}}
else{for(const[o,f]of[[10,ink],[0,hi]]){g.save();g.translate(o,o-25);g.strokeStyle=g.fillStyle=f;g.beginPath();g.ellipse(0,-20,175,150,0,0,7);g.fill();g.fillRect(-95,80,190,95);if(f==hi){g.fillStyle=ink;g.beginPath();g.ellipse(-72,-10,52,58,0,0,7);g.ellipse(72,-10,52,58,0,0,7);g.fill();g.beginPath();g.moveTo(0,45);g.lineTo(-22,88);g.lineTo(22,88);g.fill();for(const x of[-48,0,48])g.fillRect(x-6,118,12,57)}g.restore()}}
g.restore();g.font='900 225px "Arial Black"';g.textAlign='center';for(const[o,f]of[[11,ink],[0,hi]]){g.fillStyle=f;g.fillText(t,o,275+o)}return c.toDataURL()}"""
import base64
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page()
    for n, t in (('h', 'HEADS'), ('t', 'TAILS')): open(T+f'coin_{n}.png', 'wb').write(base64.b64decode(pg.evaluate(JS, t).split(',')[1]))
