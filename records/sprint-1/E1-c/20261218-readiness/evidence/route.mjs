// Run from an isolated Node project with the console dependencies. No account required.
import { execFileSync } from 'node:child_process';
import { createServer } from 'node:http';
import { mkdtempSync, writeFileSync, readFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import assert from 'node:assert/strict';
const modules = process.env.M5LIB;
const vite = await import(modules ? pathToFileURL(join(modules, 'vite/dist/node/index.js')) : 'vite');
const { chromium } = await import(modules ? pathToFileURL(join(modules, 'playwright/index.mjs')) : 'playwright');
const repo = resolve(process.argv[2] || '.');
const root = mkdtempSync(join(dirname(fileURLToPath(import.meta.url)), 'route-'));
const read = path => execFileSync('git', ['show', 'c049f1fa7b187125f7f9f1f9151f46c0272ac376:' + path], {cwd: repo});
const write = (name, content) => writeFileSync(join(root, name), content);
const web = 'app/deliverable/webconsole/src/';
for (const file of ['router/guard.ts', 'api/request.ts', 'api/client.ts', 'api/console/noauth.ts', 'store/setup.ts']) {
  write(file.split('/').pop(), read(web+'apps/console/src/'+file));
}
write('hooks.ts', read(web+'packages/effects/hooks/src/use-app-config.ts'));
write('index.html','<div id="app"></div><script type="module" src="/entry.js"></script>');
write('entry.js', `
import {createPinia,setActivePinia} from 'pinia';
import {createRouter,createWebHistory} from 'vue-router';
import {createRouterGuard} from './guard.ts';
setActivePinia(createPinia());
const router = createRouter({history:createWebHistory(), routes: [
  {name:'Login',path:'/auth/login',component:{}},
  {name:'SystemSetup',path:'/auth/setup',component:{}}
]});
createRouterGuard(router);
router.push('/auth/login').then(()=>document.body.dataset.done=router.currentRoute.value.name);
`);
// Keep SConnect's request and route logic. Stub the platform shell and authentication.
write('shell.js', `
import axios from 'axios';
export const LOGIN_PATH='/auth/login', preferences={transition:{progress:false}};
export const resetAllStores=()=>{}, useAccessStore=()=>({}), useUserStore=()=>({}), useAuthStore=()=>({});
export const coreRouteNames=['Login','SystemSetup'], accessRoutes=[];
export const getLoginRedirect=()=>{}, takeLoginCallback=()=>{}, getTokenClaims=()=>{};
export const generateAccess=()=>{}, startProgress=()=>{}, stopProgress=()=>{}, message={}, Modal={};
export class RequestClient {
  constructor(options){this.instance=axios.create(options)}
  addRequestInterceptor(x){this.instance.interceptors.request.use(x.fulfilled,x.rejected)}
  addResponseInterceptor(x){this.instance.interceptors.response.use(x.fulfilled,x.rejected)}
  get(url,config){return this.request(url,{...config,method:'GET'})}
}
`);
const aliases = new Map([['@vben/hooks','hooks.ts'],['#/store/setup','setup.ts'],['#/api/request','request.ts'],
 ['#/api/console/noauth','noauth.ts'],...['@vben/constants','@vben/preferences','@vben/stores','@vben/utils',
 '#/router/routes','#/store','#/utils/auth','./access','antdv-next','@vben/request','../utils/auth'].map(x=>[x,'shell.js'])]);
let state, hits;
const core=createServer((req,res)=>{
  if(req.url!='/api/noauth/setup/state'){res.writeHead(404);res.end();return;}
  hits++;
  res.writeHead(200,{'Content-Type':'application/json'});res.end(JSON.stringify({status:state}));
});
await new Promise(r=>core.listen(0,'127.0.0.1',r));
const target='http://127.0.0.1:'+core.address().port;
let browser;
try {
  browser=await chromium.launch({channel:'chrome',headless:true});
  console.log('Chrome',browser.version(),'Vite',vite.version,'clean checkout modules + loopback setup service');
  for (const corrected of [false,true]) {
    write('compose.yml',corrected?readFileSync(join(repo,'deploy/compose.core.yml')):read('deploy/compose.core.yml'));
    const cfg=JSON.parse(execFileSync('docker',['compose','-p','routecheck','-f','compose.yml','config','--no-env-resolution','--format','json'],{cwd:root}));
    const prefix=cfg.services.console.environment.VITE_GLOB_API_URL;
    assert.equal(prefix,corrected?'/api':undefined);
    delete process.env.VITE_GLOB_API_URL;
    if(prefix)process.env.VITE_GLOB_API_URL=prefix;
    const server=await vite.createServer({root,configFile:false,envDir:root,logLevel:'error',
      resolve:{alias:Object.fromEntries([...aliases].map(([k,v])=>[k,join(root,v)]))},
      server:{host:'127.0.0.1',port:0,proxy:{'/api':{target,changeOrigin:true}}}});
    try {
      await server.listen();
      for (state of (corrected?['READY','ACCOUNT_REQUIRED']:['READY'])) {
        hits=0;
        const page=await browser.newPage();
        const seen=[];
        page.on('pageerror',e=>console.error(e.message));
        page.on('response',resp=>{
          const path=new URL(resp.url()).pathname;
          if(path.endsWith('/noauth/setup/state'))seen.push([path,resp.status(),resp.headers()['content-type'].split(';')[0]]);
        });
        await page.goto('http://127.0.0.1:'+server.httpServer.address().port+'/auth/login');
        await page.waitForFunction(()=>document.body.dataset.done,undefined,{timeout:20000});
        const dest=new URL(page.url()).pathname;
        console.log(JSON.stringify({prefix:prefix||'missing',state,seen,hits,dest}));
        assert.deepEqual(seen,[[corrected?'/api/noauth/setup/state':'/noauth/setup/state',200,corrected?'application/json':'text/html']]);
        assert.equal(dest,corrected && state==='READY'?'/auth/login':'/auth/setup');
        assert.equal(hits,corrected?1:0);
        await page.close();
      }
    } finally {await server.close();}
  }
} finally {await browser?.close();core.close();}
