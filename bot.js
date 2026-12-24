const open=require('./lib').open;const mode=process.argv[2];
(async()=>{const{b,p}=await open();const out=await p.evaluate(mode=>{window.__test=1;window.__sim=1;const g=gravewick,log=[];g.setQuality('low');if(g.setMap)g.setMap(mode==='keep'?1:0);if(mode==='horror'&&g.setDread)g.setDread(1);g.start();
 const S=()=>g.S;S().staff=3;S().slots=[{id:'bolt',tier:3},{id:mode==='yard'?'chain':'barrage',tier:3}];S().cur=1;S().perks=['stone','quick','swift','well'];if(mode!=='late')g.doors.forEach(d=>g.openDoor(d,true));
 if(mode==='late')S().round=11;
 let last=0,since=0,nan=0,out=0;const st=performance.now();let s=0;
 for(;s<3000&&g.mode!=='over'&&performance.now()-st<30000;s++){if(g.mode==='relic')g.pickRelic(window.noRel?undefined:g.S.offer[Math.random()*g.S.offer.length|0]);if(g.mode==='win')document.getElementById('stay').click();S().hp=200;S().freeCast=9;
  for(let k=0;k<5;k++){const n=g.zeds.filter(z=>!z.dead).sort((a,b)=>a.pos.distanceTo(g.P.pos)-b.pos.distanceTo(g.P.pos))[0];
   if(n){const dx=n.pos.x-g.P.pos.x,dz=n.pos.z-g.P.pos.z,h=((n.dog||n.type==='hound')?.6:1.25)*n.scale;g.P.yaw=Math.atan2(-dx,-dz);g.P.pitch=Math.atan2(n.g.position.y+h-g.P.pos.y,Math.hypot(dx,dz))}g.casting=!!n;for(let i=0;i<6;i++)g.tick(1/30)}
  for(const z of g.zeds){if([z.pos.x,z.pos.z,z.hp].some(Number.isNaN))nan++;if(!z.dead&&!z.air&&z.type!=='wraith'&&z.state==='chase'&&g.solidAt(z.pos.x,z.pos.z,z.pos.y))out++}
  if(S().round!==last){last=S().round;since=s;log.push(last+'@'+s)}
  if(s-since>240){log.push(['STUCK',last,S().toSpawn,g.zeds.filter(z=>!z.dead).map(z=>[z.type,z.state,z.pos.x|0,z.pos.z|0,z.hp|0])]);break}}
 return{simSeconds:s,nan,insideWall:out,mem:g.info.memory,sceneObjs:g.fxs.length,log}},mode);console.log(mode,JSON.stringify(out));await b.close()})();
