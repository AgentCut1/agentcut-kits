// node render.mjs stills 0.5,3 dir [ss]  |  node render.mjs video out.mp4 [fps] [ss]
import {createRequire} from 'node:module';import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import {spawn} from 'node:child_process';import {fileURLToPath} from 'node:url';
const pp=createRequire(import.meta.url)('puppeteer-core'),ROOT=path.dirname(fileURLToPath(import.meta.url));
const [mode,a,b,ss]=process.argv.slice(2);
const srv=http.createServer((q,r)=>(process.env.LOG&&console.log('GET',q.url),fs.readFile(path.join(ROOT,q.url.split('?')[0]),(e,d)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':/^[^?]*\.js/.test(q.url)?'text/javascript':/woff2/.test(q.url)?'font/woff2':'text/html','cache-control':'no-store'});r.end(d);}))).listen(0,'127.0.0.1');
const _l=1;const br=await pp.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true,protocolTimeout:600000,args:['--enable-gpu','--ignore-gpu-blocklist']});
const pg=await br.newPage();pg.on('response',r=>r.status()>399&&console.log(r.status(),r.url()));pg.on('console',m=>console.log('[page]',m.text()));pg.on('pageerror',e=>console.log('[err]',e.message));
await pg.goto(`http://127.0.0.1:${srv.address().port}/${process.env.PAGE||'index.html'}?ss=${ss||2}&w=${process.env.W||1920}&mb=${process.env.MB||1}&shots=${process.env.SHOTS||'./shots.js'}`,{timeout:600000});await pg.waitForFunction('window.ready',{timeout:600000});
const shot=async t=>Buffer.from(await pg.evaluate(t=>window.renderAt(t),t),'base64');
if(mode==='stills'){fs.mkdirSync(b,{recursive:true});for(const t of a.split(',').map(Number)){const s=Date.now();fs.writeFileSync(`${b}/t_${t.toFixed(2)}.jpg`,await shot(t));console.log(t,Date.now()-s,'ms');}}
else{const fps=+(b||24),n=Math.round(await pg.evaluate('DURATION')*fps),ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',String(fps),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','15','-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-movflags','+faststart',a],{stdio:['pipe','inherit','inherit']});const s=Date.now(),i0=Math.round((+process.env.FROM||0)*fps),i1=Math.min(n,Math.round((+process.env.TO||1e9)*fps));
  for(let i=i0;i<i1;i++){const f=await shot(i/fps);if(!ff.stdin.write(f))await new Promise(r=>ff.stdin.once('drain',r));if(i%30===0)console.log(i,n,((Date.now()-s)/(i-i0+1)|0)+' ms/frame');}ff.stdin.end();await new Promise(r=>ff.on('close',r));}
await br.close();srv.close();
