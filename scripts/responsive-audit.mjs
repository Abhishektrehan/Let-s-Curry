// Local browser audit. Requires Node 22+, Chrome and the project .venv.
import { spawn } from 'node:child_process';
import { mkdtemp, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join, dirname, basename, resolve } from 'node:path';

const chrome = process.env.CHROME_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const python = process.env.PROJECT_PYTHON || './.venv/Scripts/python.exe';
const profile = await mkdtemp(join(tmpdir(), 'lets-curry-audit-'));
const server = spawn(python, ['-B', '-m', 'flask', '--app', 'app', 'run', '--port', '8765'], { windowsHide: true, stdio: 'ignore' });
const browser = spawn(chrome, ['--headless', '--disable-gpu', '--no-first-run',
  '--remote-debugging-port=9327', '--user-data-dir=' + profile, 'about:blank'], { windowsHide: true, stdio: 'ignore' });
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
async function waitFor(url) {
  for (let i=0;i<60;i++) {
    try { const r=await fetch(url); if(r.ok) return r; } catch {}
    await delay(250);
  }
  throw Error('Could not reach ' + url);
}
let socket;
try {
  const sitemap = await (await waitFor('http://127.0.0.1:8765/sitemap.xml')).text();
  const paths = [...sitemap.matchAll(/<loc>(.*?)<\/loc>/g)].map(m => new URL(m[1]).pathname);
  const tabs = await (await waitFor('http://127.0.0.1:9327/json/list')).json();
  socket = new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);
  await new Promise((resolve,reject)=>{socket.onopen=resolve;socket.onerror=reject});
  let id=0;
  const pending=new Map();
  socket.onmessage=e=>{const m=JSON.parse(e.data);if(m.id && pending.has(m.id)){const p=pending.get(m.id);pending.delete(m.id);m.error?p.reject(m.error):p.resolve(m.result)}};
  const call=(method,params={})=>new Promise((resolve,reject)=>{const n=++id;pending.set(n,{resolve,reject});socket.send(JSON.stringify({id:n,method,params}))});
  const evaluate=async expression=>(await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true})).result.value;
  await call('Page.enable');
  const issues=[];
  for(const width of [360,390,768,1024,1366,1920]) {
    await call('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});
    for(const path of paths) {
      await call('Page.navigate',{url:'http://127.0.0.1:8765'+path});
      for(let i=0;i<40;i++){
        try {if(await evaluate('location.pathname === '+JSON.stringify(path)+' && document.readyState !== "loading"')) break;} catch {}
        await delay(100);
      }
      const result=await evaluate(`(() => {
        const root=document.documentElement;
        const overflow=[...document.querySelectorAll('body *')].filter(e=>{
          const r=e.getBoundingClientRect(),s=getComputedStyle(e);
          return r.width && (r.right>innerWidth+2 || r.left< -2) && s.position!=='absolute' && !e.closest('.ticker');
        }).slice(0,5).map(e=>e.tagName+'.'+String(e.className).slice(0,45));
        const unlabeled=[...document.querySelectorAll('input:not([type=hidden]),select,textarea,button')].filter(e=>!e.labels?.length&&!e.getAttribute('aria-label')&&!e.textContent.trim()).map(e=>e.tagName);
        const brokenImages=[...document.images].filter(e=>e.complete&&e.naturalWidth===0).map(e=>e.src);
        return {scroll:root.scrollWidth,overflow,unlabeled,brokenImages,h1:document.querySelectorAll('h1').length,
          missingAlt:document.querySelectorAll('img:not([alt])').length,
          title:document.title,description:document.querySelector('meta[name=description]')?.content,
          canonical:document.querySelector('link[rel=canonical]')?.href};
      })()`);
      if(!result || result.scroll>width+2 || result.overflow.length || result.unlabeled.length || result.brokenImages.length || result.h1!==1 || result.missingAlt || !result.title || !result.description || !result.canonical)
        issues.push({width,path,result});
      if(width<=768) {
        const menu=await evaluate(`(() => {const b=document.querySelector('.menu-toggle'),n=document.querySelector('#main-menu');b.click();const open=b.getAttribute('aria-expanded')==='true'&&n.classList.contains('open');document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape'}));return open&&b.getAttribute('aria-expanded')==='false'&&!n.classList.contains('open')})()`);
        if(!menu) issues.push({width,path,menu:false});
      }
    }
  }
  console.log(JSON.stringify({pages:paths.length,viewportChecks:paths.length*6,issues},null,2));
} finally {
  socket?.close();
  browser.kill();
  server.kill();
  await delay(1000);
  if(dirname(resolve(profile))===resolve(tmpdir()) && basename(profile).startsWith('lets-curry-audit-'))
    await rm(profile,{recursive:true,force:true,maxRetries:5,retryDelay:300});
}
