const open=require('../lib').open;(async()=>{const{b,p}=await open();console.log('new2',JSON.stringify(await p.evaluate(()=>{window.__test=1;window.__sim=1;const g=gravewick,o={load:g.loadMs},P=g.P,ban=()=>document.getElementById('banner').textContent;g.setQuality('low');
const run=(s,f)=>{for(let i=0;i<s*30;i++){f&&f();g.tick(1/30)}},fresh=m=>{g.setMap(m);g.start();g.S.gap=1e9;g.S.time=99;g.S.safe=1e9;g.tick(.01)},put=(t,x,z,hp)=>{const q=g.spawnZed(t);q.pos.set(x,g.groundAt(x,z),z);q.state='chase';q.rise=0;q.speed=0;q.cool=99;if(hp)q.hp=q.max=hp;q.g.position.copy(q.pos);return q};
for(const id of['toll','grasp']){fresh(0);P.yaw=0;P.pitch=-.05;const q=[0,1,2].map(i=>put('zed',32+i,P.pos.z-6,1e5)),B=put('abbot',33,P.pos.z-8,1e5);g.S.slots=[{id,tier:0}];g.S.cur=0;g.tick(.01);g.cast();let st=0;run(5,()=>st=Math.max(st,q[0].stun));o['s_'+id]=[q.map(e=>1e5-e.hp|0),1e5-B.hp|0,+st.toFixed(1)]}
o.here=['grasp','toll','spear','hex'].map(i=>g.here(i));g.setMap(1);o.here1=['grasp','toll','spear','hex'].map(i=>g.here(i));
// the bell starts by itself, waits for its round, and pays out
fresh(0);g.S.gap=0;g.S.toSpawn=99;g.S.round=3;g.S.tollT=1;let n=0;run(1.5,()=>{g.zeds.forEach(z=>z.speed=0)});o.toll=[g.flamesUp.length,g.S.toll|0,ban()];const z0=g.zeds.length;const Z=put('zed',33,P.pos.z-5,1000);g.S.mana=10;g.S.hp=50;const e0=g.S.ess;while(g.flamesUp.length&&n++<9){const q=g.flamesUp[0];P.pos.x=q.x;P.pos.z=q.z;run(.1)}o.got=[g.S.tolls,g.S.hp|0,g.S.mana|0,g.S.ess-e0,Z.hp|0,+Z.stun.toFixed(1),ban()];
g.S.toSpawn=99;g.startToll();const alive=()=>g.zeds.filter(z=>!z.dead).length;g.S.toll=.05;const a0=alive();g.tick(.1);o.missed=[alive()-a0,ban(),g.flamesUp.length];run(3);
// quitting mid toll clears flames, 60 random tolls always reachable
g.startToll();g.start();o.cleared=g.flamesUp.length;let bad=0;for(let i=0;i<60;i++){g.tick(.01);g.startToll();if(g.flamesUp.length!==3||g.flamesUp.some(q=>g.solidAt(q.x,q.z)))bad++;g.flamesUp.splice(0).forEach(q=>g.scene.remove(q.g))}o.bad=bad;
fresh(0);g.S.perks=['communion'];g.S.hp=50;g.hurt(put('zed',33,P.pos.z-5),1e9);o.communion=g.S.hp;
// rimebound
fresh(1);g.S.safe=0;const r=put('bloat',P.pos.x+2,P.pos.z),nb=put('zed',P.pos.x+3.5,P.pos.z,5000);g.hurt(r,1e9);run(1);o.rime=[g.S.hp|0,+g.S.chill.toFixed(1),+nb.frz.toFixed(1),5000-nb.hp|0];
fresh(0);const bl=put('bloat',P.pos.x+2,P.pos.z);g.S.safe=0;g.hurt(bl,1e9);run(1);o.bloat=[g.S.hp|0,g.S.chill];
return o})));await b.close()})().catch(e=>{console.log('new2 FAIL',e.message.slice(0,900));process.exit(1)});
