// Photographs tips and banners on a phone, and reports what they cover. node tips.js land|port|small [file prefix]
const open=require('./lib').open;const[,,m='land',out='tips']=process.argv,V={land:[844,390],port:[390,844],small:[667,375]}[m];
(async()=>{const{b,p}=await open({hasTouch:true,isMobile:true,viewport:{width:V[0],height:V[1]}});
await p.evaluate(()=>{window.__test=1;window.__sim=1;const g=gravewick;g.setQuality('low');g.start();g.S.gap=1e9;g.S.safe=1e9;for(let i=0;i<20;i++)g.tick(1/30);
 g.S.slots=[{id:'ember',tier:0},{id:'bolt',tier:0}];g.S.staff=1;g.S.ess=12450;g.S.perks=['stone','quick'];g.swap(0);
 for(let i=0;i<5;i++){const z=g.spawnZed('zed');z.state='chase';z.rise=0;z.speed=0;z.stun=99;z.pos.set(29+i*2,0,g.P.pos.z-7-i%2*2)}});
const shot=async(n,f)=>{await p.evaluate(f);await p.evaluate(()=>{window.__sim=0});await p.waitForTimeout(700);await p.screenshot({path:`${out}-${m}-${n}.png`});
 console.log(m,n,JSON.stringify(await p.evaluate(()=>{const R=e=>e.getBoundingClientRect(),vis=e=>e&&!e.hidden&&+getComputedStyle(e).opacity>.3&&R(e).height>0,T=['toast','banner','boss'].map(i=>document.getElementById(i)).filter(vis).map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=e.id==='toast'?R(e):r.getBoundingClientRect();return[e.id,q]}),O=[...document.querySelectorAll('.bl>*,.br>*,#place,#touch button')].filter(e=>e.offsetParent&&R(e).width&&e.textContent.trim()+e.id).map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=e.matches('button,.hp,.bar')?R(e):r.getBoundingClientRect();return[e.dataset.k||e.id||e.className,q]});
  const hit=(a,b)=>a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1,o={};for(const[n,r]of T)o[n]={y:[r.top/innerHeight,r.bottom/innerHeight].map(v=>Math.round(v*100)+'%').join('-'),over:[...O,...T.filter(t=>t[0]!==n)].filter(([,q])=>hit(r,q)).map(q=>q[0])};return o})));
 await p.evaluate(()=>{window.__sim=1})};
await shot('start',()=>{const g=gravewick;g.S.round=1;g.S.gap=0;g.S.toSpawn=9;g.S.spawnT=1e9;g.S.time=6;g.banner('Hold the abbey','Mend windows, earn essence, open doors');for(let i=0;i<4;i++)g.tick(1/30)});
await p.waitForTimeout(2600);await shot('tip',()=>{for(let i=0;i<4;i++)gravewick.tick(1/30)});
await shot('boss',()=>{const g=gravewick;g.S.boss=true;const z=g.spawnZed('boss');z.pos.set(33,0,30);z.speed=0;z.cool=99;z.stun=99;g.toast('Gargoyles perch on the walls. When one screeches it is about to dive: step aside with a wall behind you and it will hit the stone',9);for(let i=0;i<200;i++){g.S.safe=1e9;g.tick(1/30)}});
await b.close()})().catch(e=>{console.log(m,'FAIL',e.message.slice(0,500));process.exit(1)});
