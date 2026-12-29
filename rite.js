// plays the hidden quest of one map from the fifth skull to the ending: node rite.js world horror [picture prefix]
const open=require('./lib').open,[,,W,H,pre]=process.argv;(async()=>{const{b,p}=await open({viewport:{width:pre?844:200,height:pre?390:100},hasTouch:true,isMobile:true,deviceScaleFactor:1});
const shot=async n=>{if(!pre)return;await p.evaluate(()=>{window.__sim=0;if(gravewick.S.fin||gravewick.S.endT>0)document.getElementById('touch')&&(document.getElementById('touch').style.opacity=.3);gravewick.tick(.001);window.__sim=1});await p.screenshot({path:pre+'-'+n+'.png'})};
const out=await p.evaluate(([W,H])=>{window.__test=1;window.W0=+W;window.__sim=1;window.requestAnimationFrame=()=>0;const g=gravewick;g.finish.now=1;if(!g.finish.done)g.finish();g.setQuality('high');g.setMap(+W);g.setDread(+H);g.start();const S=g.S,P=g.P;S.round=7;S.gap=1e9;S.toSpawn=0;S.safe=1e9;S.time=99;S.tollT=S.stormT=S.dr=S.jump=S.turnT=1e9;S.ess=99999;for(const d of g.doors)if(d.m===+W)g.openDoor(d,true);
window.run=(t,f)=>{for(let i=0;i<t*30;i++){if(f&&f())return i/30;g.tick(1/30)}return -1};window.face=(x,z,d=2.2)=>{let a;for(a=0;a<6.3;a+=.2){const X=x+Math.sin(a)*d,Z=z+Math.cos(a)*d;if(!g.solidAt(X,Z)){P.pos.x=X;P.pos.z=Z;break}}P.vx=P.vz=0;P.pitch=-.12;P.yaw=Math.atan2(P.pos.x-x,P.pos.z-z);P.fy=g.groundAt?g.groundAt(P.pos.x,P.pos.z):P.fy;P.pos.y=P.fy+1.7;run(.3)};window.use=()=>{g.findNear&&g.findNear();return document.getElementById('prompt').textContent};
S.skulls=5;run(3);window.L=[S.q]},[W,H]);
const st=async(n,f,a)=>{const r=await p.evaluate(f,a);console.log(n,JSON.stringify(r));await shot(n);if(n==='lose')ok(r[0]===null&&r[1]===want,'a lost ending can be tried again');if(n==='again')ok(!r[0],'not twice in one round');if(n==='saved')ok(r===want,'the quest is saved');if(n==='fin3')ok(r.q===99&&r.mx>3,'the ending finishes');if(n==='end2')ok(r[0].length===6&&r[2]===60&&r[4]===1,'the reward is paid');if(n==='after')ok(r[0]===8&&!r[2]&&!r[3],'the run goes on');if(r&&r.cold>60)ok(false,'his light is warm')};let bad=0;const want=W==='0'?6:4,ok=(v,m)=>{if(!v){bad++;console.log('WRONG:',m)}};
const q=()=>gravewick.S.q;
await p.evaluate(()=>{window.go=()=>{const g=gravewick,S=g.S;S.gap=0;S.toSpawn=40;S.spawnT=1e9;run(.2);return[document.getElementById('prompt').textContent,document.getElementById('banner').textContent]}});
if(W==='0'){
 await st('bell',()=>{const g=gravewick,S=g.S;const r=go();g.startToll();for(let n=0;n<3;n++){const f=g.flamesUp;if(!f||!f.length)break;const q=f[0];g.P.pos.x=q.x;g.P.pos.z=q.z;g.P.fy=q.g.position.y;run(.2)}run(3.4);return[r,S.tollN,S.q]});
 await st('tomb',()=>{const g=gravewick,a=g.RITE[0][2].at();face(a[0],a[2]);const r=go();g.use();run(.5);return[r,g.S.q]});
 await st('grave',()=>{const g=gravewick;face(g.GRAVE[0],g.GRAVE[2]);const r=go();g.use();run(.6);return[r,g.S.q]});
 await st('feed',()=>{const g=gravewick,S=g.S;for(let i=0;i<9;i++){const z=g.spawnZed('zed');z.state='chase';z.pos.set(g.GRAVE[0]+4*Math.sin(i),0,g.GRAVE[2]-3);run(.1);g.kill(z,{});run(.3)}return[S.q,S.qn,document.getElementById('banner').textContent]});
 await st('fed',()=>{const g=gravewick,S=g.S;for(let i=0;i<9;i++){const z=g.spawnZed('zed');z.state='chase';z.pos.set(g.GRAVE[0]+4*Math.sin(i),0,g.GRAVE[2]-3);g.kill(z,{});run(.2)}run(2.5);return[S.q,S.qn]});
 await st('take',()=>{const g=gravewick;face(g.GRAVE[0],g.GRAVE[2]);const r=go();g.use();run(.4);return[r,g.S.q]});
 await st('altar',()=>{const g=gravewick;face(57,17,2.5);const r=go();g.use();run(1.5);return[r,!!g.S.fin]});
}else if(W==='2'){
 await st('furnace',()=>{const g=gravewick;face(207,15,2.2);const r=go();g.use();run(6);return[r,g.S.furn,g.S.q]});
 await st('feed',()=>{const g=gravewick,S=g.S;face(198,66,2);for(let k=0;k<3;k++){g.pour(0);run(2);for(let i=0;i<5;i++){const z=g.spawnZed('zed');z.state='chase';z.pos.set(194+i*.5,0,51);run(.2)}}run(4);return[S.q,S.qn]});
 await st('tongue',()=>{const g=gravewick;run(3);face(207,15,2.4);const r=go();g.use();run(.6);return[r,g.S.q]});
 await st('hang',()=>{const g=gravewick;face(193.4,58,2);const r=go();g.use();run(1.5);return[r,!!g.S.fin,document.getElementById('banner').textContent]});
}else{
 await st('fires',()=>{const g=gravewick,S=g.S;go();g.startStorm(26);run(.5);const n=g.fires.filter(f=>f.lit).length;for(const f of g.fires.slice(0,3)){g.setFire(f,true)}run(2.5);return[n,S.q]});
 await st('ice',()=>{const g=gravewick,S=g.S;face(130,60,7.5);for(let i=0;i<12;i++){const z=g.spawnZed('zed');z.state='chase';z.pos.set(130+2*Math.sin(i),0,63);g.kill(z,{});run(.15)}return[S.q,S.qn]});
 await st('crown',()=>{const g=gravewick;run(4);g.P.pos.x=130;g.P.pos.z=65.6;g.P.yaw=0;const r=go();return[r,g.S.q]});
 await st('throne',()=>{const g=gravewick;g.use();run(.5);face(g.SEAT[0],g.SEAT[2],2.4);const r=go();g.use();run(1.5);return[r,g.S.q,!!g.S.fin,g.S.fin&&g.S.fin.path.length]});
}
await st('lose',()=>{const g=gravewick,S=g.S,P=g.P;const x=P.pos.x,z=P.pos.z;P.pos.x=g.M?0:P.pos.x;const s=g.M().start;P.pos.x=s[0];P.pos.z=s[1];if(W0===2){P.pos.x=220;P.pos.z=65}P.fy=0;run(24);return[S.fin||null,S.q]});
await st('again',()=>{const g=gravewick,S=g.S;const a=g.RITE[W0][S.q].at();face(a[0],a[2],2.4);S.gap=0;S.toSpawn=40;S.spawnT=1e9;run(.2);g.use();return[!!S.fin]});
await st('saved',()=>gravewick.pack().run.s.q);
await p.evaluate(()=>{const g=gravewick,S=g.S;S.round--;S.qr=0;S.gap=0;S.toSpawn=40;S.spawnT=1e9;S.round++;S.qr=0;for(const z of g.zeds)if(!z.dead)g.kill(z,{});run(.3);g.use();run(.5)});
const step=async(n,T)=>st(n,T=>{const g=gravewick,S=g.S,P=g.P;S.safe=1e9;const t0=S.time;let mx=0;run(T,()=>{const F=S.fin;if(!F)return true;S.mana=200;if(F.k==='rest'){const a=F.yaw+3.14;const x=F.x+Math.sin(a)*3,z=F.z+Math.cos(a)*3;if(!g.solidAt(x,z)){P.pos.x=x;P.pos.z=z}P.fy=g.groundAt(P.pos.x,P.pos.z);P.pos.y=P.fy+1.7;P.yaw=F.yaw+3.14}const l=g.zeds.filter(z=>!z.dead);mx=Math.max(mx,l.length);if(l.length>5&&Math.random()<.05)g.kill(l[0],{})});return{took:+(S.time-t0).toFixed(1),p:S.fin&&+S.fin.p.toFixed(2),out:S.fin&&S.fin.out,mx,cold:S.cold,q:S.q,b:document.getElementById('banner').textContent}},T);
await step('fin1',20);await step('fin2',25);await step('fin3',60);
await st('end1',()=>{run(3);return document.getElementById('banner').textContent});await st('end2',()=>{const S=gravewick.S;run(6);return[S.perks,S.ess,S.bonus,S.q,gravewick.uDawn.value,document.getElementById('banner').textContent]});
await st('after',()=>{const S=gravewick.S;gravewick.P.pitch=.25;run(12);return[S.round,S.gap,gravewick.relicG.visible,S.fin]});
console.log('rite',W,H,bad?bad+' WRONG':'ok');await b.close();process.exit(bad?1:0)})().catch(e=>{console.log('FAIL',e.message.slice(0,900));process.exit(1)})