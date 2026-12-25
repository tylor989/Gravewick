// A body shot in a window stays down, and a zombie stuck in a wall comes back in through a window: node walled.js
const open=require('./lib').open;(async()=>{const{b,p}=await open({viewport:{width:320,height:160}});
const r=await p.evaluate(()=>{window.__test=1;window.__sim=1;const g=gravewick,P=g.P,D=1/30,bad=[],o={};window.requestAnimationFrame=()=>0;g.finish.now=1;if(!g.finish.done)g.finish();
const R=Math.random;for(const W of[0,1])for(const H of[0,1]){g.setMap(W);g.setDread(H);g.start();const S=g.S;S.round=4;S.gap=0;S.toSpawn=0;S.dr=S.turnT=S.haltT=S.grabAt=1e9;
const w=g.wins.filter(w=>w.m===W&&!w.yard).sort((a,c)=>a.pos.distanceTo(P.pos)-c.pos.distanceTo(P.pos))[0],put=z=>{z.win=w;z.state='chase';z.rise=0;z.pos.set(w.pos.x,0,w.pos.z)};
const keep=g.spawnZed('zed',w);keep.stun=1e9;keep.pos.set(P.pos.x+3,P.fy,P.pos.z);keep.state='chase';
const hold=()=>{S.hp=100;S.toSpawn=0;S.safe=S.time+1;keep.stun=1e9};
if(H){let up=0,upFloor=0;for(let i=0;i<30;i++){for(const floor of[0,1]){const z=g.spawnZed('zed',w);put(z);if(floor)z.pos.set(P.pos.x+2,P.fy,P.pos.z+1);z.rose=false;z.hp=0;z.dead=3;z.how='';z.head.visible=true;for(const l of z.legs)l.visible=true;z.lie=5;z.wk=.01;for(let t=0;t<3;t++){hold();g.tick(D)}if(z.rose&&!z.dead)floor?upFloor++:up++;z.lie=0;z.wk=undefined;z.dead=9;z.hp=0;g.tick(D)}}o['rise'+W]=[up,upFloor];if(up)bad.push('rose in a wall');if(!upFloor)bad.push('never rises on the floor')}
const z=g.spawnZed('zed',w);put(z);let t=0,freed=-1;for(;t<30*45;t++){hold();g.tick(D);if(freed<0&&S.freed)freed=+(t*D).toFixed(1);if(z.state==='chase'&&z.pos.distanceTo(P.pos)<3)break}o['net'+W+H]=[freed,+(t*D).toFixed(1)];if(t>=30*45)bad.push('still stuck '+W+H)}
o.bad=bad;return o});console.log('walled',JSON.stringify(r));await b.close();if(r.bad.length)process.exit(1)})().catch(e=>{console.log('walled FAIL',e.message.slice(0,400));process.exit(1)});
