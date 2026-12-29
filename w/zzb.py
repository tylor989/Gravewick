# ---- WHEN YOUR MAGIC FALLS BEHIND: the nearest better thing you can reach and afford burns with light ----
r("function stepWorks(dt){",r"""const NUDGE={u:null,t:0,m:0,k:0};
const walkTo=p=>{let b=1e9;const X=at(p.x),Z=at(p.z);for(let z=Math.max(0,Z-1);z<=Math.min(GH-1,Z+1);z++)for(let x=Math.max(0,X-1);x<=Math.min(GW-1,X+1);x++){const f=flow[I(x,z)];if(f>=0&&f<b)b=f}return b};
function wantNow(){ // what would help most right now, or nothing
  if(S.arena||S.fin||S.down||S.round<3||S.slots.length<1)return null;const plain=S.slots.every(q=>q.id==='bolt'&&!q.tier),flat=S.slots.every(q=>!q.tier)&&!S.staff;let l=[];
  if(plain)l=uses.filter(u=>u.type==='tome'&&SPELLS[u.id].cost<=S.ess);
  else if(flat&&S.round>=8)l=uses.filter(u=>u.type==='forge'&&STAFF[1].cost<=S.ess||u.type==='altar'&&TIER_COST[0]<=S.ess);
  let b=null,bd=1e9;for(const u of l){if(mapAt(u.pos.x/CELL)!==mapId)continue;const d=walkTo(u.pos);if(d<bd){b=u;bd=d}}return b}
function stepNudge(dt){const n=NUDGE;if((n.t-=dt)<0){n.t=.5;const u=wantNow();if(u!==n.u){if(n.u&&n.u.sig)n.u.sig.scale.setScalar(1);n.u=u;n.k=0}}
  const u=n.u;if(!u)return;n.k=Math.min(1,n.k+dt);const flat=u.type!=='tome';if(u.sig)u.sig.scale.setScalar(1+n.k*(flat?.1:.35)*(1+.5*Math.sin(S.time*4)));
  if((n.m-=dt)<0&&P.pos.distanceTo(u.pos)<34){n.m=.13;const c=u.type==='tome'?SPELLS[u.id].col:u.type==='forge'?0xff8a2a:0xff3fae,s=u.sig?u.sig.position:u.pos,a=rnd(-.5,.5),X=u.pos.x-s.x,Z=u.pos.z-s.z;puff(V(u.pos.x+X*1.6+(Z?a:rnd(-.1,.1)),u.pos.y-.4,u.pos.z+Z*1.6+(X?a:rnd(-.1,.1))),c,1,.25,.2,1.8,-1.1)}
  if(!S.nudged)S.nudged={};const key=flat?'up':'book';if(S.nudged[key]||S.gap>0&&S.round<2||zeds.some(z=>!z.dead&&z.pos.distanceTo(P.pos)<4))return;S.nudged[key]=1;
  play('chime',{p:u.pos.clone(),v:.5,wet:.5,gap:0});toast(flat?`Your spells are falling behind. The ${u.type} is glowing, and you can afford it`:`Your bolt is fading. The glowing book teaches ${SPELLS[u.id].name}`,5)}
function stepWorks(dt){""")
r("stepWorks(dt);stepRite(dt)}","stepWorks(dt);stepNudge(dt);stepRite(dt)}")
r("function wipe(){","function wipe(){if(NUDGE.u&&NUDGE.u.sig)NUDGE.u.sig.scale.setScalar(1);NUDGE.u=null;NUDGE.t=0;")
r("window.gravewick={","window.gravewick={NUDGE,wantNow,")
# in the Cinderworks the brick piers stand proud of the wall and cut the circles behind the books in half
r("q.position.set(m.x+dx*.3,1.7+m.y,m.z+dz*.3)","q.position.set(m.x+dx*(x>=OW?.12:.3),1.7+m.y,m.z+dz*(x>=OW?.12:.3))")
