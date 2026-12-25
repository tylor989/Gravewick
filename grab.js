// Horror's beam, hands on you, and the thing behind you when you turn: node grab.js check | film <world> <prefix>
const open=require('./lib').open;const[,,w='check',W='0',out='grab']=process.argv;(async()=>{const{b,p}=await open({viewport:w==='film'?{width:844,height:390}:{width:480,height:240},hasTouch:true,isMobile:true,deviceScaleFactor:1});
await p.evaluate(()=>{window.__test=1;window.__sim=1;const g=gravewick,P=g.P;g.finish.now=1;if(!g.finish.done)g.finish();window.requestAnimationFrame=()=>0;g.setQuality('low');
window.tk=(s,f)=>{for(let i=0;i<s*30;i++){const S=g.S;S.dr=S.stormT=S.tollT=S.haltT=1e9;S.flkT=9;S.flk=0;if(!f)S.turnT=1e9;S.out=0;g.tick(1/30)}};
window.fresh=(m,h=1,r=5)=>{g.casting=false;g.setMap(m);g.setDread(h);g.start();const S=g.S;S.opk=9;S.gap=1e9;S.safe=1e9;S.time=50;S.round=r;if(m){P.pos.x=138;P.pos.z=54;P.yaw=1.57}tk(2.6)};
window.put=(d,back,t='zed')=>{const z=g.spawnZed(t,g.wins.find(q=>q.m===g.mapId)),k=back?1:-1;z.state='chase';z.rise=0;z.stalk=false;z.eye.visible=true;z.pos.set(P.pos.x+k*Math.sin(P.yaw)*d,P.fy,P.pos.z+k*Math.cos(P.yaw)*d);z.yaw=Math.atan2(P.pos.x-z.pos.x,P.pos.z-z.pos.z);return z}});
if(w==='check'){const r=await p.evaluate(()=>{const g=gravewick,P=g.P,o={},bad=[];const wait=(n=90)=>{let t=0;g.S.safe=0;while(!g.S.grab&&t++<n)tk(.034);return!!g.S.grab};
for(const m of[0,1]){fresh(m);let z=put(1.6,true);const y0=P.yaw;o['behind'+m]=wait();const hp0=g.S.hp,x0=P.pos.x;g.keys.KeyW=true;tk(.45);const h=z.head.getWorldPosition(P.pos.clone()).sub(P.pos);o['face'+m]=[+h.length().toFixed(2),+Math.abs(((Math.atan2(-h.x,-h.z)-P.yaw+9.4248)%6.2832)-3.1416).toFixed(2),Math.abs(((P.yaw-y0+9.4248)%6.2832)-3.1416)>2.4];if(P.pos.x!==x0)bad.push('walked');if(!/break free/.test(document.getElementById('prompt').textContent))bad.push('no prompt');g.keys.KeyW=false;let n=0;while(g.S.grab&&n++<20){dispatchEvent(new Event('pointerdown'));tk(.1)}o['taps'+m]=[n,+(hp0-g.S.hp).toFixed(0),z.stun>0,g.S.grabAt>g.S.time+10];tk(1.5);if(/break free/.test(document.getElementById('prompt').textContent))bad.push('prompt stays');if(z.near!==.9||z.g.position.y>z.pos.y+.1)bad.push('pose left')}
// not from the front, not in Survival, not twice running
fresh(0);put(1.6,false);o.front=wait(40);fresh(0,0);put(1.6,true);o.survival=wait(60);o.survBeam=g.beamV.z;
fresh(0);g.S.hp=100;put(1.6,true);wait();let t=0;while(g.S.grab&&t++<200)tk(.034);o.noTaps=[+(t*.034).toFixed(1),Math.round(100-g.S.hp),g.mode];
fresh(0);g.S.hp=9;put(1.6,true);wait();t=0;while(!g.S.down&&t++<100)tk(.034);o.kills=[g.S.down,g.S.grab===null];t=0;while(g.mode==='play'&&t++<200)tk(.034);o.over=g.mode;
fresh(0);let c=put(1.8,true);g.fellLegs(c,{x:0,z:1});tk(.7);g.grab(c);tk(.6);const ch=c.head.getWorldPosition(P.pos.clone()).sub(P.pos);o.crawler=[+ch.length().toFixed(2),+P.pitch.toFixed(2)];while(g.S.grab){g.struggle();tk(.1)}
fresh(0);let k=put(1.6,true);wait();g.kill?.(k,{});g.hurt(k,1e9,{});tk(.2);o.diesHolding=g.S.grab===null;
// spinning round
let hit=0,hurt=0;for(let i=0;i<8;i++){fresh(i%2);const S=g.S;S.gap=5;S.toSpawn=5;const hp=S.hp;for(let j=0;j<40&&!g.ghost;j++){S.turnT=S.turnT>5?-1:S.turnT;P.yaw+=.3;tk(.034,1);S.gap=5}if(g.ghost)hit++;tk(3);if(g.ghost)bad.push('stays');if(S.hp<hp)hurt++}o.turn=[hit,hurt];
// the beam trails and catches up
fresh(0);const a=g.beamV.x;P.yaw+=1;tk(.034);const l=g.beamV.x;tk(1.2);o.beam=[+a.toFixed(2),+l.toFixed(2),+g.beamV.x.toFixed(2),+g.beamV.z.toFixed(2)];
fresh(0);wait;put(1.6,true);wait();fresh(0);o.restart=!g.S.grab;o.bad=bad;return o});console.log('grab',JSON.stringify(r));if(r.bad.length)process.exitCode=1}
else{const shot=async n=>{await p.evaluate(()=>{window.__sim=0;gravewick.tick(.001);window.__sim=1});await p.screenshot({path:`${out}-${W}-${n}.png`})};
await p.evaluate(m=>{fresh(m);const z=put(6,false);z.speed=0;const q=put(8,false);q.pos.x+=2;q.speed=0;const y=put(7,false);y.pos.x-=4;y.speed=0;tk(.3)},+W);await shot('1beam');
await p.evaluate(()=>{gravewick.casting=true;tk(.45);gravewick.casting=false});await shot('2fire');
await p.evaluate(()=>{const g=gravewick;for(let i=0;i<4;i++){g.P.yaw+=.2;tk(.034)}});await shot('3turn');
await p.evaluate(m=>{fresh(m);const z=put(1.5,true);gravewick.S.safe=0;gravewick.grab(z);tk(.5)},+W);await shot('4grab');await p.evaluate(()=>tk(.35));await shot('5grab');
await p.evaluate(m=>{fresh(m);const z=put(1.8,true);gravewick.fellLegs(z,{x:0,z:1});tk(.7);gravewick.S.safe=0;gravewick.grab(z);tk(.7)},+W);await shot('6ankle')}
await b.close()})().catch(e=>{console.log('grab FAIL',e.message.slice(0,600));process.exit(1)});
