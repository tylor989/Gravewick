// Horror's blood: node gore.js check | film <world> [picture prefix]
const open=require('./lib').open;const[,,w='check',W='0',out='gore']=process.argv;(async()=>{const{b,p}=await open({viewport:{width:640,height:320},hasTouch:true,isMobile:true,deviceScaleFactor:w==='film'?1.5:1});
await p.evaluate(()=>{window.__test=1;window.__sim=1;const g=gravewick;g.finish.now=1;if(!g.finish.done)g.finish();window.requestAnimationFrame=()=>0;g.setQuality('low');const s=document.createElement('style');s.textContent='#touch,#toast,#banner{display:none!important}';document.head.append(s);
window.tk=s=>{for(let i=0;i<s*30;i++){g.S.dr=g.S.stormT=g.S.tollT=1e9;g.S.out=0;g.tick(1/30)}};
window.fresh=(m,hor=1)=>{g.casting=false;g.setMap(m);g.setDread(hor);g.start();const S=g.S;S.gap=1e9;S.safe=1e9;S.time=50;S.round=5;tk(2.6)};
window.put=(d,dx=0,t='zed')=>{const P=g.P,z=g.spawnZed(t,g.wins.find(q=>q.m===g.mapId));z.state='chase';z.rise=0;z.speed=0;z.stalk=false;z.eye.visible=true;z.stun=1e9;z.pos.set(P.pos.x+dx,0,P.pos.z-d);z.pos.y=g.groundAt(z.pos.x,z.pos.z);z.g.position.copy(z.pos);z.yaw=0;g.tick(.001);return z};
window.shoot=(z,id,o={})=>{const S=g.S;S.slots=[{id,tier:0}];g.swap(0);S.freeCast=1e9;S.mana=100;z.hp=o.hp??1;let n=0;g.P.pitch=o.head?-.02:-.12;g.casting=true;while(!z.dead&&n++<90)g.tick(1/30);g.casting=false;return n}});
if(w==='check'){console.log('gore',JSON.stringify(await p.evaluate(()=>{const g=gravewick,o={},cnt=()=>Object.fromEntries(Object.entries(g.goreK).map(([k,q])=>[k,q.at.filter(Boolean).length]));
fresh(0);o.dressed=cnt();o.limbs=g.torn.filter(q=>q.t>0).length;
let z=put(4);g.hurt(z,1e9,{head:true});o.headOff=!z.head.visible;tk(3);o.lies=g.zeds.includes(z);o.afterHead=cnt();tk(16);o.gone=!g.zeds.includes(z);
const ways={};for(const id of['fire','beam','chain','frost','rift','swarm','grasp']){fresh(g.SPELLS[id].map||0);const q=put(id==='frost'?3:5);shoot(q,id);tk(1.5);ways[id]=[q.how||'topple',g.torn.filter(t=>t.t>0&&t.t<1e6).length]}o.ways=ways;
// every body part is back on the next one to use this body
fresh(0);let miss=0,off=0;for(let r=0;r<14;r++){const L=[];for(let i=0;i<5;i++)L.push(put(4+i,(i-2)*.8,['zed','caster','bloat','hound','abbot'][i]));for(const q of L)for(const m of[q.head,...q.arms,...q.legs])if(!m.visible)miss++;for(const q of L){if(q.type==='zed')for(let k=0;k<4;k++){g.S.time+=.2;g.hurt(q,q.max*.2,{})}g.hurt(q,1e9,{head:r%2===0,melee:r%3===0})}off+=L.filter(q=>[q.head,...q.arms,...q.legs].some(m=>!m.visible)).length;tk(.5);for(const q of g.zeds)if(q.dead){q.lie=0;q.dead=9}tk(.1)}o.missing=miss;o.cameApart=off;
// floating stains: floor stains must rest on flat floor, wall stains on a wall
let bad=0,all=0;for(const m of[0,1]){fresh(m);for(let i=0;i<14;i++){const q=put(2+i%4,(i%5-2)*1.1);g.hurt(q,1e9,{head:i%2,melee:i%3===0});tk(.4)}tk(6);for(const k in g.goreK)for(const s of g.goreK[k].at)if(s){all++;if(s.n){if(!g.solidAt(s.x-s.n[0]*.3,s.z-s.n[1]*.3)||g.solidAt(s.x+s.n[0]*.3,s.z+s.n[1]*.3))bad++}else if(Math.abs(g.groundAt(s.x,s.z)-s.y)>.05)bad++}}o.stains=all;o.floating=bad;
let nan=0;for(const q of g.gobs)if(!isFinite(q.p.x+q.p.y+q.p.z))nan++;o.nan=nan;o.lying=g.zeds.filter(q=>q.dead&&q.lie>0).length;
// how long a busy moment takes to work out
fresh(0);const T=()=>{const L=[];for(let i=0;i<8;i++)L.push(put(4+i%3,(i-4)*.8));for(const q of L)g.hurt(q,1e9,{melee:true});const t=performance.now();for(let i=0;i<30;i++)g.tick(1/30);return(performance.now()-t)/30};T();o.msPerFrame=+T().toFixed(2);
fresh(0,0);z=put(4);g.hurt(z,1e9,{head:true});tk(2.4);o.survival=[Object.values(cnt()).reduce((a,b)=>a+b),z.head.visible,g.zeds.includes(z),g.gobs.filter(q=>q.t>0).length];return o})))}
else{const m=+W,shot=async n=>{await p.evaluate(()=>{window.__sim=0;gravewick.tick(.001);gravewick.tick(.001);window.__sim=1});await p.screenshot({path:`${out}-${W}-${n}.png`})};
await p.evaluate(m=>{fresh(m);gravewick.P.pitch=-.12},m);await shot('1room');
await p.evaluate(()=>{const g=gravewick;window.z=put(3.4,-.2);put(5.5,1.5);z.hp=z.max;g.hurt(z,z.max*.35,{});g.tick(1/30);g.S.time+=.2;g.hurt(z,z.max*.3,{});tk(.12)});await shot('2hit');
await p.evaluate(()=>{const g=gravewick;g.hurt(z,1e9,{head:true});tk(.17)});await shot('3head');
await p.evaluate(()=>{tk(2.6);gravewick.P.pitch=-.32;tk(.05)});await shot('4lies');
await p.evaluate(()=>{const g=gravewick;g.P.pitch=-.12;window.q=[put(4,-.9),put(4.4,.6),put(5,-.1)];g.S.slots=[{id:'fire',tier:0}];g.swap(0);for(const z of q)z.hp=1;shoot(q[2],'fire');tk(.2)});await shot('5fire');
await p.evaluate(()=>{const g=gravewick;tk(4);g.P.pitch=-.42;tk(.05)});await shot('6after');
await p.evaluate(()=>{const g=gravewick;for(let i=0;i<4;i++){const z=put(1.5,(i-1.5)*.5);g.hurt(z,1e9,{melee:true});tk(.6)}g.P.pitch=-.1;tk(.4)});await shot('7hands');
// find a stained wall
await p.evaluate(()=>{const g=gravewick,P=g.P,s=g.goreK.splat.at.filter(s=>s&&s.n&&!g.solidAt(s.x+s.n[0]*3,s.z+s.n[1]*3)&&s.w>.8)[0];if(s){P.pos.x=s.x+s.n[0]*3;P.pos.z=s.z+s.n[1]*3;P.fy=g.groundAt(P.pos.x,P.pos.z);P.yaw=Math.atan2(s.n[0],s.n[1]);P.pitch=-.1;tk(.4)}});await shot('8wall')}
await b.close()})().catch(e=>{console.log('gore FAIL',e.message.slice(0,500));process.exit(1)});
