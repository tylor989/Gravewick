# ================= HORROR: THE DARK SETTLES ON ANY ROOM YOU STAY IN, AND LIFTS WHEN YOU LEAVE =================
# S.dk holds how long each room has had you, 0 to 1. dusk() is how far that has gone where you stand: nothing for the first minute or so, then up to 1
r("const roomIdx=()=>","""const DUSK={from:3,fill:135,clear:55,grace:.45};
function dusk(){if(!S||!S.hor||!S.dk)return 0;return S.dusk||0}
function stepDusk(dt){
  const r=roomIdx(),D=S.dk??={},on=S.round>=DUSK.from&&S.gap<=0&&!S.boss&&!S.hounds&&!(S.storm>0)&&!flamesUp.length;
  for(const k in D)if(+k!==r)D[k]=Math.max(0,D[k]-dt/DUSK.clear);
  if(r>=0){if(on&&canLeave(r))D[r]=Math.min(1,(D[r]||0)+dt/DUSK.fill);const w=clamp(((D[r]||0)-DUSK.grace)/(1-DUSK.grace),0,1),was=S.dusk||0;S.dusk=was+clamp(w-was,-dt*.9,dt*.5);
    if(w>0&&S.dkR!==r){S.dkR=r;play('gust',{v:.6,rate:.55,wet:.6});play('whisper',{v:.6,at:.5,pan:rnd(-.7,.7),wet:.7});tip1('dusk','The dark settles where you stay. Go to another room and your light comes back')}
    else if(w<=0&&S.dkR!=null&&S.dkR!==r){S.dkR=null;play('ember',{v:.3})}}}
// never punished for a door you could not pay for: only once one is open, or you are carrying enough to open one
function canLeave(r){const o=doors.filter(d=>d.m===mapId);if(o.some(d=>d.open)||r!==M().room)return true;return S.ess>=Math.min(...o.map(d=>d.cost))}
const roomIdx=()=>""")
r("stepDread(dt);hudTick();","if(S.hor)stepDusk(dt);stepDread(dt);hudTick();")
r("(r>=0?ROOMS[r].name:'')+","(r>=0?ROOMS[r].name:'')+(dusk()>.02?', dark':'')+")
# your light shrinks to a small circle
r("l.distance=17;l.decay=1.05;","const dw=play_?dusk():0;l.distance=17-7.5*dw;l.decay=1.05+.35*dw;");r("l.intensity=1.25*gloom*f*lit}","l.intensity=1.25*(1-.35*dw)*gloom*f*lit}")
# more of them hold still for your eyes, and they stop bothering with the windows: they come up out of the floor, behind you
r("Math.random()<Math.min(.5,.24+S.round*.03))","Math.random()<Math.min(.5,.24+S.round*.03)+.3*dusk())")
r("if(!((!mapId||!z.big)&&digs(win)&&rise(z)))","if(!(!ghosting&&!z.big&&Math.random()<dusk()*.75&&riseNear(z))&&!((!mapId||!z.big)&&digs(win)&&rise(z)))")
r("function spawnZed(type,win){","""function riseNear(z){const o=[],r=roomIdx();for(let i=0;i<flow.length;i++){if(flow[i]<0||roomOf[i]!==r||kind[i]!==FLOOR||gx[i]||gz[i])continue;const x=mid(i%GW),y=mid(i/GW|0),d=Math.hypot(x-P.pos.x,y-P.pos.z);if(d>4.5&&d<11&&!inSight(x,y)&&!solidAt(x,y,groundAt(x,y)))o.push([x,y])}
  if(!o.length)return false;const[x,y]=pick(o);z.state='chase';z.rise=1;z.far=0;z.lx=null;z.direct=false;z.pos.set(x,0,y);z.pos.y=groundAt(x,y);play('dirt',{p:z.pos,v:.8,rate:.85});play('groan',{p:z.pos,v:.55,rate:.7,at:.4,gap:.1});smoke(V(x,z.pos.y+.3,y),4,0x0a0a10,1.2,1.4,.7);return true}
function spawnZed(type,win){""")
r("*(S.hor?Math.max(1.05,1.8-S.round*.07):1);","*(S.hor?Math.max(1.05,1.8-S.round*.07)*(1-.4*dusk()):1);")
r("S.dr-=dt*(busy>2","S.dr-=(1+dusk())*dt*(busy>2")
r("window.gravewick={","window.gravewick={DUSK,dusk,canLeave,ROOMS,roomOf,")
r("fill:135,clear:55,grace:.45}","fill:85,clear:45,grace:.4,weak:.5,flare:35,boost:1.5}")
# your light is your power: spells weaken as it shrinks, and stepping out of a dark room into a fresh one makes it flare
r("  if(z.dead)return;if(S.insta>0&&!z.big)dmg=1e9;","  if(z.dead)return;if(S.hor)dmg*=(1-DUSK.weak*dusk())*(S.flare>0?DUSK.boost:1);if(S.insta>0&&!z.big)dmg=1e9;")
r("const r=roomIdx(),D=S.dk??={},on=","S.flare=Math.max(0,(S.flare||0)-dt);const r=roomIdx(),D=S.dk??={},on=")
r("else if(w<=0&&S.dkR!=null&&S.dkR!==r){S.dkR=null;play('ember',{v:.3})}","else if(w<=0&&S.dkR!=null&&S.dkR!==r){S.dkR=null;S.flare=DUSK.flare;play('ember',{v:.6});play('chime',{v:.35,rate:.6,wet:.6});tip1('flare','Your light flares in a fresh room. For a while your spells hit harder')}")
r("'The dark settles where you stay. Go to another room and your light comes back'","'The dark settles where you stay, and weakens your spells. Go to another room and your light comes back'")
r("l.intensity=1.25*(1-.35*dw)*gloom","l.intensity=1.25*(1-.35*dw)*(play_&&S.flare>0?1+.6*Math.min(1,S.flare/3):1)*gloom")
