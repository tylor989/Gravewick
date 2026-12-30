// The skulk: does it stay on the walls, keep out of sight, and only jump when it can? node skulk.js map horror [still|run|look]
const open=require('./lib').open;const[,,map='0',hor='0',how='still']=process.argv;(async()=>{const{b,p}=await open({viewport:{width:640,height:400}});
const r=await p.evaluate(([map,hor,how])=>{window.__test=1;window.__sim=1;window.requestAnimationFrame=()=>0;const g=gravewick,P=g.P;g.setMap(map);g.setDread(hor);g.start();const S=g.S;S.gap=1e9;S.tollT=S.stormT=S.dr=S.jump=S.turnT=1e9;S.round=6;for(const d of g.doors)if(d.m===map)g.setDoor(d,true);
const o={leaps:0,caught:0,missed:0,seenLeap:0,winds:0,modes:{},nan:0,inWall:0,slip:0,off:0,farFoot:0,wound:0};let z=g.spawnZed('skulk');const st=[P.pos.x,P.pos.z];let was='',ft=[];
for(let i=0;i<60*90;i++){S.hp=100;S.time;if(z.dead||!g.zeds.includes(z)){z=g.spawnZed('skulk');was=''}z.hp=z.max;
 if(how==='run'){for(const k in g.keys)g.keys[k]=false;g.keys.KeyW=true;if(i%50===0)P.yaw+=(Math.random()-.5)*2.2}if(how==='still'&&i%400===0)P.yaw+=1.3;if(how==='look'){const a=Math.atan2(P.pos.x-z.bp.x,P.pos.z-z.bp.z);P.yaw=a}
 g.tick(1/60);if(S.grab&&i%8===0)g.melee();if(S.down){o.died=1;break}o.modes[z.sm]=(o.modes[z.sm]||0)+1;
 if(z.sm!==was){if(z.sm==='wind'){o.winds++;if(g.skSeen(z.bp))o.seenLeap++}if(z.sm==='leap')o.leaps++;if(was==='leap')o[z.sm==='cling'?'caught':'missed']++;was=z.sm}
 const q=[z.bp.x,z.bp.y,z.bp.z,z.g.quaternion.x,z.g.quaternion.w];if(!q.every(isFinite))o.nan++;if(z.sm!=='cling'&&g.blocksShot(...q))o.inWall++;
 if(z.ft)z.ft.forEach((f,k)=>{const l=ft[k];if(l&&l.f===f&&f.k>=1&&l.k>=1&&l.p.distanceTo(f.p)>.001)o.slip++;ft[k]={f,k:f.k,p:f.p.clone()};if(f.k>=1){const d=z.limbs[k].position.distanceTo(z.g.worldToLocal(f.p.clone()));if(d>1.29)o.farFoot++}});else ft=[]}
return o},[+map,+hor,how]);const t=Object.values(r.modes).reduce((a,c)=>a+c,0);for(const k in r.modes)r.modes[k]=+(r.modes[k]/t).toFixed(3);const bad=r.nan||r.slip||r.inWall>20||(how==='still'&&!r.leaps);console.log(bad?'FAIL':'ok',map,hor,how,JSON.stringify(r));await b.close();process.exit(bad?1:0)})().catch(e=>{console.log('skulk FAIL',e.message.slice(0,700));process.exit(1)});
