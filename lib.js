const {chromium}=require('playwright');const fs=require('fs');
exports.open=async(o={})=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const c=await b.newContext({viewport:{width:960,height:540},...o});const p=await c.newPage();
p.on('pageerror',e=>{console.log('PAGEERR',e.stack.slice(0,500));if(!exports.keep)process.exit(1)});p.on('console',m=>{if(m.type()==='error'&&!/ERR_FAILED/.test(m.text())){console.log('CONSOLE',m.text().slice(0,900));if(!exports.keep)process.exit(1)}});
await p.route('**/*',r=>{const u=r.request().url();if(u.includes('three.min.js'))return r.fulfill({contentType:'text/javascript',body:fs.readFileSync('three.min.js')});if(u.startsWith('http://game/'))return r.fulfill({contentType:'text/html',body:fs.readFileSync(process.env.GAME||'index.html')});return r.abort()});
await p.goto('http://game/');await p.waitForFunction(()=>window.gravewick,null,{timeout:25000});return{b,p}};
