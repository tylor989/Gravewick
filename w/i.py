# ================= HOW THINGS DIE, EVENED-OUT SPELLS, A MAP, AND TIPS OFF THE CROSSHAIR =================
# --- spells: rare and epic ones that barely beat a common one, and two that beat everything (node spells.js)
r("mana:12,rate:.42,dmg:85,cost:800","mana:10,rate:.4,dmg:108,cost:800")
r("mana:15,rate:.65,dmg:170,cost:1400","mana:13,rate:.6,dmg:215,cost:1400")
r("mana:8,rate:.42,dmg:215,cost:1100","mana:6,rate:.36,dmg:330,cost:1100")
r("mana:12,rate:.8,dmg:190,cost:1700","mana:10,rate:.68,dmg:270,cost:1700")
r("mana:3.6,rate:.13,dmg:58,cost:2500","mana:2.8,rate:.13,dmg:82,cost:2500")
r("mana:20,rate:.95,dmg:46,cost:1600","mana:22,rate:1.05,dmg:38,cost:1600")
r("mana:38,rate:1.4,dmg:190,cost:3000","mana:40,rate:1.5,dmg:140,cost:3000")
# --- what struck the blow: by is the spell or trick at work, byP where a blast went off
r("function hurt(z,dmg,o={}){","""let via='',byP=null;
const DEATHS={fire:'fling',meteor:'fling',rune:'fling',echo:'fling',gale:'fling',strike:'fling',avalanche:'fling',beam:'ash',wyrm:'ash',ember:'ash',blood:'ash',chain:'jolt',needle:'jolt',hex:'jolt',swarm:'soul',shade:'soul',storm:'soul',toll:'soul',aurora:'soul',rift:'crush',grasp:'sink'};
function howDies(z,o){
  if(z.big||z.type==='garg'||z.type==='wraith')return'';if(z.frz>0||via==='frost'||via==='rime'||via==='spear')return'shatter';
  let h=DEATHS[via]||(z.burn>0?'ash':'');if(byP)h='fling';if(z.dog&&h&&h!=='fling'&&h!=='ash'&&h!=='shatter')h='';if(!h&&o.head&&!z.dog)h='fold';return h;
}
function fell(z,o){ // called once as an enemy dies
  z.how=howDies(z,o);z.g.rotation.order='YXZ';z.dy=0;z.c0=z.m.color.clone();
  if(z.how==='fling'){const p=byP||P.pos;let x=z.pos.x-p.x,q=z.pos.z-p.z;const l=Math.hypot(x,q)||1,k=z.dog?1.15:1;x/=l;q/=l;const v=rnd(5.5,8.5)*k;z.dvx=x*v;z.dvz=q*v;z.dvy=rnd(4.2,6.2);z.spin=rnd(3,7);z.yaw=Math.atan2(-x,-q);z.g.rotation.y=z.yaw;z.bounced=0}
  if(z.how==='shatter'){const c=chest(z),low=Q===QUALITY.low,n=low?6:10;hiss(6500,1400,.35,.3*place(c)[1],2);tone(2400,900,.2,.07,'triangle');puff(c,0xdff4ff,low?24:44,6,.18,.6,8,2);
    const g=new T.Group(),fl=groundAt(z.pos.x,z.pos.z)+.07,l=[];for(let i=0;i<n;i++){const m=new T.Mesh(chunkG,chunkM);m.position.set(z.pos.x+rnd(-.28,.28),z.pos.y+rnd(.25,1.6),z.pos.z+rnd(-.28,.28));m.scale.set(rnd(.1,.24),rnd(.12,.3),rnd(.1,.22));m.rotation.set(rnd(6),rnd(6),rnd(6));g.add(m);l.push([m,rnd(-3,3),rnd(1,4.5),rnd(-3,3),rnd(-9,9),m.scale.clone()])}
    fxAdd(g,1.5,(dt,f)=>{for(const a of l){const m=a[0];if(m.position.y>fl||a[2]>0){a[2]-=16*dt;m.position.x+=a[1]*dt;m.position.y=Math.max(fl,m.position.y+a[2]*dt);m.position.z+=a[3]*dt;m.rotation.x+=a[4]*dt;m.rotation.z+=a[4]*.6*dt}if(f.t<.5)m.scale.copy(a[5]).multiplyScalar(Math.max(.01,f.t*2))}})}
}
const chunkG=new T.IcosahedronGeometry(1,0),chunkM=new T.MeshStandardMaterial({color:0xa9dcf5,emissive:0x1d5c80,roughness:.12,metalness:.1,flatShading:true});
function dying(z){ // where the body is, t seconds after death. false once it is gone
  const g=z.g,t=z.dead,dt=z.ddt,k=Math.min(1,t/.55),h=z.how;let gone=2;
  if(h==='fling'){
    const nx=z.pos.x+z.dvx*dt,nz=z.pos.z+z.dvz*dt;if(solidAt(nx,nz,Math.max(z.pos.y+z.dy,groundAt(z.pos.x,z.pos.z)))){if(Math.hypot(z.dvx,z.dvz)>3){puff(V(z.pos.x,z.pos.y+z.dy+1,z.pos.z),mapId?0xbfd8ec:0xa08070,8,2,.14,.5,3);hiss(400,90,.12,.25*place(z.pos)[1],.8,0,'lowpass')}z.dvx*=-.2;z.dvz*=-.2}else{z.pos.x=nx;z.pos.z=nz}
    z.dvy-=19*dt;z.dy+=z.dvy*dt;const f=groundAt(z.pos.x,z.pos.z)-z.pos.y;if(z.dy<=f){z.dy=f;z.dvy=z.bounced++?0:Math.max(0,-z.dvy*.28);z.dvx*=z.bounced>1?1-Math.min(1,dt*9):.55;z.dvz*=z.bounced>1?1-Math.min(1,dt*9):.55}
    if(z.dog)g.rotation.z=Math.min(1.5,g.rotation.z+z.spin*dt);else g.rotation.x=Math.max(-1.5,g.rotation.x-(z.bounced?7:z.spin*.55)*dt);g.position.set(z.pos.x,z.pos.y+z.dy+.12*k,z.pos.z);for(const a of z.arms){a.rotation.x+=(-2.4-a.rotation.x)*Math.min(1,dt*6)}z.fx.dis.value=sst(.75,2.1,t)*1.12;gone=2.2;
  }else if(h==='ash'){ // burned where it stands
    z.m.color.copy(z.c0).multiplyScalar(1-.93*Math.min(1,t*3.2));if(z.dog)g.rotation.z=.9*k;else g.rotation.x=.22*k;g.position.y=z.pos.y-.16*Math.min(1,t);for(const a of z.arms)a.rotation.x*=1-dt*2;z.fx.dis.value=sst(.3,1.35,t)*1.12;
    if(t>.2&&t<1.3&&Math.random()<dt*46)puff(V(z.pos.x+rnd(-.35,.35),z.pos.y+rnd(.2,1.7)*(1-t*.4),z.pos.z+rnd(-.35,.35)),Math.random()<.6?0xff7a2a:0x5a2a1c,1,.8,.09,1.1,-2.4);if(t<1&&Math.random()<dt*5)smoke(V(z.pos.x,z.pos.y+1,z.pos.z),1,0x1c1614,.7,1.1,.5,.5);gone=1.45;
  }else if(h==='shatter'){z.fx.ice.value=1;g.visible=t<.05;gone=.1}
  else if(h==='jolt'){const j=t<.45?1:0,q=Math.min(1,Math.max(0,t-.45)/.45);g.rotation.z=j*Math.sin(t*75)*.13;g.rotation.x=j*Math.sin(t*51)*.1+(z.fall||-1)*q*q*1.5;g.position.y=z.pos.y+.12*q+j*Math.abs(Math.sin(t*40))*.07;for(const a of z.arms)a.rotation.x=j?-1.3+Math.sin(t*63)*.5:a.rotation.x*(1-dt*4);if(j&&Math.random()<dt*30)puff(V(z.pos.x+rnd(-.35,.35),z.pos.y+rnd(.3,1.7),z.pos.z+rnd(-.35,.35)),z.dcol,2,2.5,.1,.22);z.fx.dis.value=sst(.75,2.1,t)*1.12;gone=2.1}
  else if(h==='soul'){const q=t/1.3;g.position.y=z.pos.y+1.5*q*q+.1*k;g.rotation.y+=dt*(1+q*7);g.rotation.x=-.35*k;for(const a of z.arms)a.rotation.x+=(-.2-a.rotation.x)*Math.min(1,dt*4);z.fx.dis.value=sst(.25,1.25,t)*1.12;if(Math.random()<dt*34)puff(V(z.pos.x+rnd(-.3,.3),g.position.y+rnd(.3,1.5),z.pos.z+rnd(-.3,.3)),0x9dffcf,1,.5,.1,.9,-2.2);gone=1.35}
  else if(h==='sink'){const q=Math.min(1,t/.9);g.position.y=z.pos.y-1.9*q*q;g.rotation.z=Math.sin(t*22)*.07;for(const a of z.arms)a.rotation.x+=(-2.9-a.rotation.x)*Math.min(1,dt*9);if(Math.random()<dt*30)puff(V(z.pos.x+rnd(-.5,.5),z.pos.y+.1,z.pos.z+rnd(-.5,.5)),0x8fff9a,1,1.4,.1,.5,2);gone=.95}
  else if(h==='crush'){const q=Math.min(1,t/.42);g.scale.setScalar(z.scale*Math.max(.02,1-q*q));g.position.y=z.pos.y+1.1*q*q;g.rotation.y+=dt*16;g.rotation.x=-q;gone=.44}
  else if(h==='fold'){const a=Math.min(1,t/.28),q=Math.min(1,Math.max(0,t-.24)/.42);g.position.y=z.pos.y-.3*a*(1-q)+.12*q;g.rotation.x=.18*a+1.32*q*q;for(const m of z.arms)m.rotation.x*=1-dt*7;z.legs.forEach((l,i)=>{if(l.rotation)l.rotation.x+=((i<2?.95:0)*(1-q)-l.rotation.x)*Math.min(1,dt*14)});z.fx.dis.value=sst(.6,1.95,t)*1.12;gone=2}
  else{if(z.dog){g.rotation.z=(z.fall||-1)*k*k*1.5}else g.rotation.x=(z.fall||-1)*k*k*1.5;g.position.y=z.pos.y+.12*k+z.lift;for(const a of z.arms)a.rotation.x*=1-dt*3;z.fx.dis.value=sst(.45,1.9,t)*1.12}
  if(t>1.1)z.parts.forEach(m=>m.castShadow=false);if(t>.5&&(!h||h==='fling'||h==='jolt'||h==='fold')&&Math.random()<dt*22)puff(V(z.pos.x+rnd(-.5,.5),g.position.y+.2,z.pos.z+rnd(-.5,.5)),mapId?0x8fd0ff:0xff6a2a,1,.5,.07,1,-1.6);return t<gone;
}
function hurt(z,dmg,o={}){""")
r("const k=Math.min(1,z.dead/.55);g.rotation.x=(z.fall||-1)*k*k*1.5;g.position.y=z.pos.y+.12*k+z.lift;for(const a of z.arms)a.rotation.x*=1-dt*3;z.fx.dis.value=sst(.45,1.9,z.dead)*1.12;if(z.dead>1.1)z.parts.forEach(m=>m.castShadow=false);if(z.dead>.5&&Math.random()<dt*22)puff(V(z.pos.x+rnd(-.5,.5),z.pos.y+.3,z.pos.z+rnd(-.5,.5)),mapId?0x8fd0ff:0xff6a2a,1,.5,.07,1,-1.6);return z.dead<2}","z.ddt=dt;return dying(z)}")
r("z.fall=Math.random()<.75?-1:1;z.fx.ice.value*=.5;","z.fall=Math.random()<.75?-1:1;z.dcol=via==='hex'?0xc06bff:0xfff27a;fell(z,o);z.fx.ice.value*=.5;")
r("p.g.rotation.set(0,0,0);return p}","p.g.rotation.order='XYZ';p.g.rotation.set(0,0,0);p.g.scale.setScalar(p.scale);if(p.c0){p.m.color.copy(p.c0);p.c0=null}return p}")
r("const fxAdd=(g,t,step,end)=>{scene.add(g);const f={g,t,step,end};","const fxAdd=(g,t,step,end)=>{scene.add(g);const f={g,t,step,end,via};")
r("for(const f of l){f.t-=dt;f.step(dt,f);","for(const f of l){via=f.via;f.t-=dt;f.step(dt,f);")
r("else fxs.push(f)}\n","else fxs.push(f)}via='';\n")
r("const heavy=d.way==='both';if(s.id!=='bolt')S.tr.bolt=false;","via=s.id;const heavy=d.way==='both';if(s.id!=='bolt')S.tr.bolt=false;")
r("if(!l||!ready(l,true))return;SND[l.id]();","if(!l||!ready(l,true))return;via=l.id;SND[l.id]();")
r("  shots=shots.filter(s=>{\n","  shots=shots.filter(s=>{via=s.id;\n")
r("function stepRifts(dt){","function stepRifts(dt){via='rift';")
r("  buildFlow(P.pos.x,P.pos.z);stepRound(dt);","  via='';buildFlow(P.pos.x,P.pos.z);stepRound(dt);")
r("for(const z of[...zeds])if(!z.dead){const d=chest(z).distanceTo(p);if(d<r+.5)hurt(z,dmg*(1-.45*d/(r+.5)),o)}}","byP=p;for(const z of[...zeds])if(!z.dead){const d=chest(z).distanceTo(p);if(d<r+.5)hurt(z,dmg*(1-.45*d/(r+.5)),o)}byP=null}")
r("if(S.melee>0||S.down)return;S.melee=.7;","if(S.melee>0||S.down)return;via='strike';S.melee=.7;")
r("function echo(p){","function echo(p){via='echo';")
r("hurt(z,z.max*(z.big?.05:.26),{quiet:true})","via='';hurt(z,z.max*(z.big?.05:.26),{quiet:true})")
# --- tips: off the crosshair on computers too, and never on top of a banner
r("if(touch){const up=$('banner')","{const up=$('banner')")
r("#toast{position:absolute;left:50%;top:33%;","#toast{position:absolute;left:50%;top:84px;")
r("border-radius:4px;background:rgba(20,8,12,.86);text-align:center;font-weight:700;opacity:0","border-radius:4px;background:rgba(20,8,12,.6);text-align:center;font-weight:700;opacity:0")
r("(max-height:500px){#toast{top:36%}","(max-height:500px){")
# --- the map, on the pause screen
r("""<button id="resume">Back to the fight</button>""","""<button id="resume">Back to the fight</button><button id="mapb" class="quiet" aria-pressed="false">Map</button>""")
r("""  <h2>Paused</h2>""","""  <h2 id="pauseh">Paused</h2>
  <div id="mapbox" hidden><canvas id="map" role="img" aria-label="Map of the rooms, doors and shops"></canvas><ul id="legend"></ul></div>""")
r("#tiny,#timers{white-space:pre}","""#tiny,#timers{white-space:pre}
#mapbox{display:flex;gap:14px 26px;align-items:flex-start;margin:12px 0 18px}#map{flex:none}#legend{flex:1;min-width:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(178px,1fr));gap:5px 16px;margin:0;padding:0;list-style:none;font-size:16px;line-height:1.25}#legend li{display:flex;align-items:center;gap:8px}#legend i{flex:none;width:12px;height:12px;border-radius:50%;background:var(--c)}#legend i.sp{border-radius:2px;transform:rotate(45deg) scale(.85)}#legend .got{opacity:.6}#legend b{margin-left:auto;font-weight:800;white-space:nowrap}
.mapping .opts,.mapping .saved,.mapping .held{display:none}@media (orientation:portrait){#mapbox{flex-direction:column}#legend{width:100%;grid-template-columns:1fr 1fr;font-size:14px;gap:4px 14px}}@media(max-height:500px) and (orientation:landscape){.mapping #pauseh{display:none}#pause.mapping{padding:10px 20px}#mapbox{margin:0 0 10px}#legend{font-size:14px;gap:3px 14px;grid-template-columns:1fr 1fr}#legend li{gap:6px}#legend i{width:10px;height:10px}}@media(max-height:500px) and (max-width:760px) and (orientation:landscape){#legend{grid-template-columns:1fr;font-size:12.5px;line-height:1.1;gap:1px}#mapbox{gap:20px}}""")
r("function pause(){if(mode!=='play')return;","""// the map is drawn from the same grid the walls are built from, so it can never be out of date
const PRICE=n=>n.toLocaleString();
function drawMap(){
  const c=$('map'),x0=mapId?OX+1:1,x1=mapId?OX+33:48,z0=1,z1=36,W=x1-x0,H=z1-z0,port=innerHeight>innerWidth,side=parseFloat(getComputedStyle($('pause')).paddingLeft)*2;
  const k=Math.max(5,Math.min((innerWidth-side)*(port?1:.62)/W,(innerHeight-(innerHeight<500?92:port?430:250))/H,17)),dp=Math.min(3,devicePixelRatio||1);c.width=W*k*dp;c.height=H*k*dp;c.style.width=W*k+'px';c.style.height=H*k+'px';
  const g=c.getContext('2d');g.setTransform(dp,0,0,dp,0,0);const X=v=>(v/CELL-x0)*k,Z=v=>(v/CELL-z0)*k;flowCell=-1;buildFlow(P.pos.x,P.pos.z);
  const open=i=>flow[i]>=0,fl=i=>kind[i]===FLOOR||kind[i]===PROP||kind[i]===DOOR;
  for(let z=z0;z<z1;z++)for(let x=x0;x<x1;x++){const i=I(x,z);if(!fl(i))continue;const near=open(i)||kind[i]!==FLOOR&&[1,-1,GW,-GW].some(o=>open(i+o)),st=gx[i]||gz[i];g.fillStyle=near?(st?'#b0705f':'#8a4a48'):(st?'#4a2a2e':'#3d2127');g.fillRect((x-x0)*k,(z-z0)*k,k+.5,k+.5);if(kind[i]===PROP){g.fillStyle='#0004';g.fillRect((x-x0)*k+1,(z-z0)*k+1,k-2,k-2)}}
  g.strokeStyle='#f0e4cf';g.lineWidth=1.4;g.beginPath();for(let z=z0;z<z1;z++)for(let x=x0;x<x1;x++){const i=I(x,z);if(!fl(i))continue;const a=(x-x0)*k,b=(z-z0)*k;for(const[o,q]of[[-1,[a,b,a,b+k]],[1,[a+k,b,a+k,b+k]],[-GW,[a,b,a+k,b]],[GW,[a,b+k,a+k,b+k]]])if(!fl(i+o)){g.moveTo(q[0],q[1]);g.lineTo(q[2],q[3])}}g.stroke();
  const fs=clamp(k*1.25,9,17),text=(t,x,y,col,s=fs,w=700)=>{g.font=`${w} ${s}px "Alegreya Sans",system-ui,sans-serif`;g.textAlign='center';g.textBaseline='middle';g.lineWidth=3;g.strokeStyle='#1b0a0ed0';g.lineJoin='round';g.strokeText(t,x,y);g.fillStyle=col;g.fillText(t,x,y)};
  const spots=[],seenP={},leg=[];
  for(const u of uses){if(mapAt(at(u.pos.x))!==mapId)continue;const x=X(u.pos.x),y=Z(u.pos.z);
    if(u.type==='perk'){const p=PERKS[u.id];spots.push([x,y,p.col,0]);leg.push([p.col,0,p.name,has(u.id)?'yours':PRICE(p.cost),has(u.id)])}
    if(u.type==='tome'){const p=SPELLS[u.id],cc='#'+p.col.toString(16).padStart(6,'0'),mine=S.slots.some(s=>s.id===u.id);spots.push([x,y,cc,1]);leg.push([cc,1,p.name,mine?'yours':PRICE(p.cost),mine])}}
  ROOMS.forEach((r,i)=>{if(mapAt(r.x)!==mapId)return;const cx=(r.x+r.w/2-x0)*k,cy=(r.z-z0+(i===YARD?6:0))*k+fs*1.5,l=r.name.replace('The ','').split(' '),on=open(I(at(P.pos.x),at(P.pos.z)))&&(()=>{for(let z=r.z;z<r.z+r.h;z++)for(let x=r.x;x<r.x+r.w;x++)if(open(I(x,z)))return true})();if(r.w<4)return;const ls=l.join(' ').length*fs*.5>r.w*k?l:[l.join(' ')];ls.forEach((t,n)=>text(t,cx,cy+n*fs*1.05,on?'#f0e4cf':'#f0e4cfa0'))});
  for(const[u,t]of[[forge,'Forge'],[altar,'Altar'],[caul,'Cauldron'],...(mapId?[]:[[rope,'Bell']])]){const x=X(u.pos.x),y=Z(u.pos.z);g.fillStyle='#1b0a0e';g.strokeStyle='#ffb638';g.lineWidth=2;g.beginPath();g.arc(x,y,Math.max(3,k*.42),0,7);g.fill();g.stroke();text(t,x,y+(u===rope?-1:1)*(fs*.55+k*.55),'#ffb638',fs*.92)}
  for(const[x,y,col,sq]of spots){g.fillStyle=col;g.strokeStyle='#1b0a0e';g.lineWidth=1.6;const r=Math.max(3.2,k*.5);g.beginPath();if(sq){g.moveTo(x,y-r);g.lineTo(x+r,y);g.lineTo(x,y+r);g.lineTo(x-r,y);g.closePath()}else g.arc(x,y,r*.92,0,7);g.stroke();g.fill()}
  for(const d of doors)if(!d.open&&(d.x>=OX+0&&d.m===1?1:0)===mapId){const x=X(d.pos.x),y=Z(d.pos.z);text(String(d.cost),x,y,S.ess>=d.cost?'#9dffcf':'#ffd34d',fs*.88,800)}
  {const x=X(P.pos.x),y=Z(P.pos.z),r=Math.max(6,k*.85);g.save();g.translate(x,y);g.rotate(-P.yaw);g.beginPath();g.moveTo(0,-r);g.lineTo(r*.72,r*.8);g.lineTo(0,r*.4);g.lineTo(-r*.72,r*.8);g.closePath();g.fillStyle='#7fe6ff';g.strokeStyle='#1b0a0e';g.lineWidth=2;g.stroke();g.fill();g.restore()}
  $('legend').innerHTML='<li><i style="--c:#7fe6ff"></i>You</li><li><i style="--c:#9dffcf"></i>Price of a locked door</li>'.replace('<i style="--c:#9dffcf"></i>','<span style="color:#ffd34d;font-weight:800">750</span>')+leg.map(([c,s,n,p,got])=>`<li${got?' class="got"':''}><i class="${s?'sp':''}" style="--c:${c}"></i>${n}<b>${p}</b></li>`).join('');
}
function mapView(v){$('pause').classList.toggle('mapping',v);$('mapbox').hidden=!v;$('pauseh').textContent=v?M().name:'Paused';$('mapb').textContent=v?'Settings':'Map';$('mapb').setAttribute('aria-pressed',v);if(v)drawMap();$('pause').scrollTop=0}
$('mapb').onclick=()=>mapView($('mapbox').hidden);addEventListener('resize',()=>{if(mode==='pause'&&!$('mapbox').hidden)drawMap()});
function pause(){if(mode!=='play')return;mapView(false);""")
r("if(mode==='pause'&&e.code==='KeyP')resume();","if(mode==='pause'&&(e.code==='KeyP'||e.code==='KeyM'&&!$('mapbox').hidden))resume();else if(mode==='pause'&&e.code==='KeyM')mapView(true);")
r("if(c==='KeyP'||c==='Escape')pause()});","if(c==='KeyP'||c==='Escape')pause();if(c==='KeyM'){pause();mapView(true)}});")
r("window.gravewick={","window.gravewick={mapView,howDies,")
r("['V','strike with your staff'],['Controller'","['V','strike with your staff'],['M','map'],['Controller'")
