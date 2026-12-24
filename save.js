const open=require('./lib').open;const w=process.argv[2];(async()=>{const{b,p}=await open();
await p.evaluate(()=>{window.__test=1;window.__sim=1;localStorage['gravewick.opts']='{"gfx":"low","vol":60,"sens":100}'});
const re=async()=>{await p.reload({waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.gravewick,null,{timeout:30000});await p.evaluate(()=>{window.__test=1;window.__sim=1})};
const row=()=>p.evaluate(()=>[...document.querySelectorAll('#title button')].filter(e=>!e.hidden).map(e=>e.textContent));
const click=id=>p.evaluate(id=>document.getElementById(id).click(),id);
const seed=()=>p.evaluate(()=>{const g=gravewick;g.start();g.S.round=6;g.S.ess=4321;g.S.runes=1;g.S.staff=1;g.S.perks=['stone'];g.S.slots=[{id:'bolt',tier:2},{id:'fire',tier:1}];g.openDoor(g.doors[0],true);g.nextRound()});
const say=(...a)=>console.log(w,JSON.stringify(a));
if(w==='resume'){say(await row());await seed();await re();say(await row());await p.evaluate(()=>{window.__sim=0});await p.waitForTimeout(1500);await p.screenshot({path:'save-title.png'});await p.evaluate(()=>{window.__sim=1});await click('resume2');
 say(await p.evaluate(()=>{const g=gravewick;for(let i=0;i<120;i++)g.tick(1/30);const s=g.S;return[s.round,s.ess,s.runes,s.staff,s.perks,s.slots,s.hp,g.doors[0].open,document.getElementById('hpn').textContent,g.mode]}))}
if(w==='death'){await seed();say('down',await p.evaluate(()=>{const g=gravewick;g.S.perks=[];g.S.hp=1;const z=g.spawnZed('zed',g.wins[0]);z.state='chase';z.pos.set(g.P.pos.x,0,g.P.pos.z-1);for(let i=0;i<90&&!g.S.down;i++)g.tick(1/30);return[g.S.down,localStorage['gravewick.run']]}));await re();say(await row())}
if(w==='corrupt'){await p.evaluate(()=>localStorage['gravewick.run']='{"s":{"round":3,"slots":[{"id":"zzz"}]}}');await re();say(await row())}
if(w==='new'){await seed();await re();await click('play');say(await row(),await p.evaluate(()=>gravewick.mode));await click('play');say(await p.evaluate(()=>[gravewick.mode,gravewick.S.round,localStorage['gravewick.run']]))}
await b.close()})().catch(e=>{console.log(w,'FAIL',e.message.slice(0,300));process.exit(1)});
