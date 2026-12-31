// Tests every relic. node relics.js check | shots
const open=require('./lib').open,w=process.argv[2]||'check';
(async()=>{if(w==='check'){const{b,p}=await open();console.log('relics',JSON.stringify(await p.evaluate(()=>{window.__test=1;window.__sim=1;const g=gravewick,P=g.P,o={},f=g.setQuality('low');let S;
const run=(s,fn)=>{for(let i=0;i<s*30;i++){fn&&fn();g.tick(1/30)}},fresh=(...k)=>{g.casting=false;for(const q in g.keys)g.keys[q]=false;g.setMap(0);g.start();S=g.S;S.gap=1e9;S.safe=1e9;S.time=99;S.round=6;S.relics=k;S.blink=0;P.pos.x=33;P.pos.z=44;P.fy=0;P.vx=P.vz=0;P.yaw=P.pitch=0;g.tick(.01)},put=(dz,dx=0,t='zed')=>{const z=g.spawnZed(t,g.wins[0]);z.state='chase';z.rise=0;z.speed=0;z.pos.set(P.pos.x+dx,0,P.pos.z+dz);z.g.position.copy(z.pos);g.tick(.001);return z},two=(k,fn)=>[fn(fresh()),fn(fresh(k))];
o.echo=two('echo',()=>{const z=put(1.6);S.safe=0;g.blink();run(1.2);return[z.hp/z.max].map(v=>+v.toFixed(2))[0]});
o.coin=two('coin',()=>{const z=put(-6);S.mana=20;g.hurt(z,1e9,{head:true});return S.mana});
o.salt=two('salt',()=>{const l=[-1,0,1].map(x=>put(-1.9,x));l.forEach(z=>z.max=z.hp=1e5);g.melee();run(.4);return l.filter(z=>z.hp<z.max).length+' hit, pushed '+Math.min(...l.map(z=>P.pos.z-z.pos.z)).toFixed(1)});
o.glass=two('glass',()=>{const z=put(-1);z.max=z.hp=1e6;z.speed=2;S.safe=0;S.hp=60;let t=0;while(!(S.slowT>0)&&S.hp>0&&t++<300)g.tick(1/30);const c=S.slowT>0;S.safe=1e9;z.pos.z=P.pos.z-9;const z0=z.pos.z;run(1);return[c,+(z.pos.z-z0).toFixed(2)]});
o.miser=two('miser',()=>{S.ess=5000;const z=put(-6);z.max=z.hp=1e5;P.pitch=-.05;g.casting=true;run(.5);g.casting=false;run(.6);return Math.round(z.max-z.hp)});
o.heart=two('heart',()=>{const z=put(-6);z.max=z.hp=1e5;P.pitch=-.05;run(1.2);g.cast();run(.6);return[Math.round(z.max-z.hp),document.body.classList.contains('steady')]});
o.split=two('split',()=>{let n=0;S.runes=1;P.pitch=-.4;g.rune();run(4,()=>{n=Math.max(n,g.shots.length)});return n});
o.mirror=two('mirror',()=>{let n=0,seen=new Set();S.freeCast=99;g.casting=true;run(4,()=>g.shots.forEach(s=>seen.add(s)));g.casting=false;return seen.size});
o.lantern=two('lantern',()=>{const z=put(-6);z.max=z.hp=1e5;run(6);return[Math.round(z.max-z.hp),g.lan.visible]});
o.blood=two('blood',()=>{S.mana=0;S.hp=100;S.slots=[{id:'fire',tier:0}];S.cur=0;let n=0;for(let i=0;i<30;i++){S.cd=0;S.mana=0;const s=g.shots.length;g.cast();n+=g.shots.length-s}return[n,Math.round(S.hp)]});
o.nail=two('nail',()=>{const w=g.wins[0];const z=g.spawnZed('zed',w);z.speed=4;let t=0;while(w.planks>=4&&t++<900)g.tick(1/30);return[w.planks,+(z.hp/z.max).toFixed(2)]});
o.crow=two('crow',()=>{S.blink=4;g.hurt(put(-6),1e9);return S.blink|0});
o.due=[1,2,3,5,8,15,17].map(r=>(fresh(),g.relDue(r)));
// the choice itself, in the flow of a run
fresh();S.round=2;S.relR=0;S.gap=0;S.toSpawn=0;g.zeds.length=0;run(3);o.offer=[g.mode,S.offer.length,document.querySelectorAll('#relics button').length];const T0=S.time;run(2);o.frozen=S.time===T0;const k=S.offer[1];g.pickRelic(k);o.took=[g.mode,S.relics.join()===k,S.relR];run(10.5);o.next=[S.round,g.mode];
const sv=JSON.parse(localStorage['gravewick.run']);o.saved=sv.s.relics.join()===k&&sv.s.relR;sv.s.relics.push('zzz');g.start(sv);o.loaded=g.S.relics.join()===k;const old=JSON.parse(JSON.stringify(sv));delete old.s.relics;delete old.s.relR;g.start(old);run(1);o.oldSave=[g.mode,g.S.relics];
fresh();S.round=5;S.gap=0;S.toSpawn=0;run(3);const e=S.ess;g.pickRelic();o.essence=[S.ess-e,S.relics.length,g.mode];
fresh(...Object.keys(g.RELICS));S.gap=0;S.safe=0;S.toSpawn=60;S.slots=[{id:'barrage',tier:1}];g.casting=true;run(25,()=>{S.hp=Math.max(S.hp,60);P.yaw+=.05;if(S.blink<=0)g.blink();S.runes=3;if(Math.random()<.05)g.rune();if(g.mode==='relic')g.pickRelic()});o.all=[g.mode,S.kills,isFinite(P.pos.x+S.hp+S.mana)];
return o}),null,0).replace(/,"/g,',\n  "'));await b.close()}
else for(const[m,vw,vh]of[['desk',960,540],['land',844,390],['port',390,844],['small',667,375]]){const{b,p}=await open({viewport:{width:vw,height:vh},...(m==='desk'?{}:{hasTouch:true,isMobile:true})});
await p.evaluate(()=>{window.__test=1;window.__sim=1;const g=gravewick;g.setQuality('low');g.start();g.S.gap=1e9;for(let i=0;i<90;i++)g.tick(1/30);g.S.round=8;g.S.relics=['echo','lantern','miser'];g.S.perks=['stone','quick','well'];g.S.staff=1;const q=Math.random;g.offerRelics();window.__sim=0});await p.waitForTimeout(900);await p.screenshot({path:`rel-${m}-pick.png`});
const fit=()=>p.evaluate(()=>{const s=document.querySelector('.screen:not([hidden])');return s.scrollHeight-s.clientHeight});const f1=await fit();await p.click('#relics button:nth-child(2)');await p.waitForTimeout(700);await p.screenshot({path:`rel-${m}-play.png`});const st=await p.evaluate(()=>[gravewick.mode,gravewick.S.relics.length,(()=>{const r=document.getElementById('rels').getBoundingClientRect();return[r.left,r.top,r.width,r.height].map(Math.round)})()]);
await p.evaluate(()=>gravewick.pauseNow());await p.waitForTimeout(400);await p.screenshot({path:`rel-${m}-pause.png`});console.log(m,'scroll',f1,await fit(),JSON.stringify(st));await b.close()}
})().catch(e=>{console.log('relics FAIL',e.message.slice(0,600));process.exit(1)});
