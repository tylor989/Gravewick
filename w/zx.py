# ---- THE LAST RITE: a hidden quest in each map, with an ending ----
r("  king:{name:'Thaw',say:'Destroy the Winter King in Winterhold',pay:50},","""  king:{name:'Thaw',say:'Destroy the Winter King in Winterhold',pay:50},
  mass:{name:'The Last Mass',say:'Learn what the five skulls want in the Abbey, and finish it',pay:75},
  rest:{name:'The King\\'s Rest',say:'Learn what the five skulls want in Winterhold, and finish it',pay:75},""")
# a dawn that breaks when the rite is done
r("uRed={value:0},","uRed={value:0},uDawn={value:0},")
r("uniforms:{uT,m:{value:MOON},ice:uIce,","uniforms:{uT,dawn:uDawn,m:{value:MOON},ice:uIce,")
r("varying vec3 p;uniform float uT,ice,red,wx,dk;uniform vec3 m;","varying vec3 p;uniform float uT,ice,red,wx,dk,dawn;uniform vec3 m;")
r("gl_FragColor=vec4(c*dk,1.);}`}));","c+=(vec3(1.25,.5,.16)*exp(-max(h,0.)*7.)+vec3(.2,.13,.2)*exp(-max(h,0.)*2.2))*dawn*(1.-.45*cl)*smoothstep(.0,.02,h);\ngl_FragColor=vec4(c*max(dk,dawn*.6),1.);}`}));")
# hooks
r("if(S.skulls===5){chal('skulls');","if(S.skulls===5){chal('skulls');riteNext(1,3.4);")
r("if(S.tolls>=3)chal('rites');","if(S.tolls>=3)chal('rites');if(S.q===1)riteNext(2,3.2);")
r("  const inside=z.state!=='walk'&&z.state!=='break'&&z.state!=='climb';\n  if(!o.free","  riteSoul(z,c);\n  const inside=z.state!=='walk'&&z.state!=='break'&&z.state!=='climb';\n  if(!o.free")
r("else{stepRound(dt);stepStorm(dt);stepToll(dt)}","else{if(S.fin)stepFin(dt);else stepRound(dt);stepStorm(dt);stepToll(dt);stepRite(dt)}")
r("if(S.round>=3&&S.gap<=0&&!S.boss&&!S.hounds&&S.toSpawn>2&&","if(S.round>=3&&S.gap<=0&&!S.fin&&!S.boss&&!S.hounds&&S.toSpawn>2&&")
r("on=S.round>=DUSK.from&&S.gap<=0&&","on=S.round>=DUSK.from&&!S.fin&&S.gap<=0&&")
r("&&Math.hypot(f.pos.x-P.pos.x,f.pos.z-P.pos.z)<FIRE.reach);","&&Math.hypot(f.pos.x-P.pos.x,f.pos.z-P.pos.z)<FIRE.reach)||!!(S.fin&&S.fin.k==='rest'&&Math.hypot(S.fin.x-P.pos.x,S.fin.z-P.pos.z)<6.5);")
r("(S.storm>0?`${S.insta>0","(S.storm>0&&!S.fin?`${S.insta>0")
r("if($('boss').hidden!==!b)$('boss').hidden=!b;if(b){","if($('boss').hidden!==!(b||S.fin))$('boss').hidden=!(b||S.fin);if(S.fin){const e=$('boss');e.firstElementChild.textContent=S.fin.say;e.querySelector('i').style.transform=`scaleX(${clamp(S.fin.p,0,1)})`}else if(b){")
r("const usable=u=>","const usable=u=>u.type==='rite'?!!riteAt()&&!S.fin:!(S.fin&&u.type==='altar')&&")
r("if(s<b){b=s;near=u}}","const w=u.type==='rite'&&!riteBusy()?s-3:s;if(w<b){b=w;near=u}}")
r("    if(u.type==='rope'){a=","    if(u.type==='rite'){const q=riteAt();a=riteBusy()?q.wait||'Not now':`${k}: ${q.use}`;c=riteBusy()?'The dead have to be here for it':q.sub||''}\n    if(u.type==='rope'){a=")
r("  if(u.type==='rope'){startToll();","  if(u.type==='rite'){if(riteBusy())SND.no();else riteAt().go()}\n  if(u.type==='rope'){startToll();")
r("left=S.gap>0||!S.round?99:","left=S.gap>0||!S.round||S.fin||S.endT>0?99:")
r("function wipe(){","function wipe(){riteClean();")
r("skulls:S.skulls,bonus:S.bonus","skulls:S.skulls,q:S.q,qn:S.qn,bonus:S.bonus")
r("""  <p class="saved">""","""  <p id="riddle" hidden></p>\n  <p class="saved">""")
r("$('held').innerHTML=heldList();","$('held').innerHTML=heldList();riddle();")
r("function pause(){","""const riteU={type:'rite',pos:V(0,-99,0),reach:2.7};uses.push(riteU);
const RITE=[{
  1:{say:'They want their bell',tell:'Ring for the dead, and gather every flame before it burns out'},
  2:{say:'Someone heard',tell:'One of the tombs in the crypt is lit from the inside',at:()=>[sarcs[1].pos.x,-4.93,sarcs[1].pos.z],use:'open the lit tomb',go(){const p=V(sarcs[1].pos.x,-4.4,sarcs[1].pos.z);SND.boom(p);play('scrape',{p,v:1,rate:.6,gap:0});smoke(p,6,0x6a7a78,1.4,1.6,.5);puff(p,0xb58cff,60,4,.2,1,-1);flash(p,0xb58cff,5);riteNext(3,.1)}},
  3:{say:'A black candle',tell:'It burns on the dead. Take it out to the graves',at:()=>[...GRAVE],use:'set the black candle down',go(){SND.wood(V(...GRAVE));play('chime',{v:.6,rate:.5});S.qn=0;riteNext(4,.1)}},
  4:{say:'Feed it',tell:'Put the dead down close to the candle in the graveyard',need:18},
  5:{say:'The candle is lit',tell:'Take it to the altar in the Black Chapel',at:()=>[...GRAVE],use:'take up the candle',go(){play('ember',{v:1});flash(V(GRAVE[0],1.4,GRAVE[2]),0xb58cff,4);S.q=6}},
  6:{say:'The candle is lit',tell:'Take it to the altar in the Black Chapel',at:()=>[mid(28),0,mid(8)],use:'begin the last mass',sub:'Hold the chapel until the candle burns down',go(){startFin('mass')}},
},{
  1:{say:'It was so warm here once',tell:'Have three fires burning at the same time in a blizzard'},
  2:{say:'Something shines under the ice',tell:'Put the dead down on the ice until it gives it up',need:12},
  3:{say:'The ice gives up a crown',tell:'Take it from the frozen pool in the courtyard',at:()=>[POOLC[0],0,POOLC[1]],use:'take the crown',go(){play('chime',{v:.8,rate:.6});flash(V(POOLC[0],1.4,POOLC[1]),0x9fe0ff,5);riteNext(4,.1)}},
  4:{say:'The crown is heavy',tell:'It belongs on the throne',at:()=>[...SEAT],use:'set the crown on the throne',sub:'Then walk him to his grave',go(){startFin('rest')}},
}],GRAVE=[34,0,57],POOLC=[OX*2+34,63.4],SEAT=[0,0,0];
SEAT.splice(0,3,mid(OX+16),fh[I(OX+16,2)]||fh[I(OX+16,3)],mid(2));
const riteNow=()=>S&&!S.arena&&!pitOn?RITE[mapId][S.q]:null,riteAt=()=>{const q=riteNow();return q&&q.at?q:null},riteBusy=()=>{const q=S.q;return(mapId?q===4:q===6)&&(S.gap>0||S.boss||S.hounds||!S.round||flamesUp.length>0||S.qr===S.round)};
function riteNext(q,wait){S.q=q;S.qw=wait}
const riddle=()=>{const q=riteNow(),e=$('riddle');e.hidden=!q;if(q)e.textContent=`${q.say}. ${q.tell}${q.need?`, ${S.qn||0} of ${q.need}`:''}.`};
// what you carry: a black candle for the Abbey, a crown for Winterhold
const relicG=new T.Group(),candleG=new T.Group(),crownG=new T.Group();scene.add(relicG);relicG.visible=false;relicG.add(candleG,crownG);
{const wax=new T.MeshStandardMaterial({color:0x17101a,roughness:.32,metalness:.1}),gold=new T.MeshStandardMaterial({color:0x8fb6d8,roughness:.22,metalness:.9,envMapIntensity:2.4,emissive:0x0c2a44}),L=(a,n=24)=>new T.LatheGeometry(a.map(q=>new T.Vector2(...q)),n);
  const c=new T.Mesh(L([[0,0],[.17,0],[.165,.05],[.14,.08],[.135,.3],[.142,.42],[.13,.56],[.138,.68],[.12,.77],[.06,.79],[0,.76]]),wax),d=new T.Mesh(L([[0,-.02],[.3,-.02],[.34,.03],[.31,.05],[.2,.02],[0,.02]]),ironM);const drips=[];for(let i=0;i<9;i++){const a=i*.7+.3,h=.14+.3*((i*7)%5)/5;drips.push([cyl(.022,.03,h,7),'#17101a',Math.sin(a)*.134,.74-h/2,Math.cos(a)*.134])}const dr=new T.Mesh(bake(drips),wax);candleG.add(c,d,dr);
  candleG.core=glow(0xffffff,.2,candleG,.9);candleG.f=glow(0xb58cff,.7,candleG,.8);candleG.h=glow(0x7a3cff,2.4,candleG,.35);candleG.core.position.y=.86;candleG.f.position.y=.92;candleG.h.position.y=.9;
  const b=[[new T.CylinderGeometry(.25,.235,.1,28,1,true),'#ffffff',0,0,0],[new T.TorusGeometry(.25,.018,8,30),'#ffffff',0,.05,0,Math.PI/2],[new T.TorusGeometry(.236,.018,8,30),'#ffffff',0,-.05,0,Math.PI/2]];for(let i=0;i<9;i++){const a=i*.698,h=i===0?.4:i%2?.2:.29;b.push([cyl(0,.032,h,5),'#ffffff',Math.sin(a)*.268,.05+h/2,Math.cos(a)*.268,Math.cos(a)*.16,0,-Math.sin(a)*.16])}const cr=new T.Mesh(bake(b),gold);gold.side=T.DoubleSide;const g=new T.Mesh(new T.OctahedronGeometry(.05),gemM(0x6fe0ff));g.position.set(0,.01,.25);crownG.add(cr,g);crownG.h=glow(0x9fe0ff,1.7,crownG,.4)}
const riteBeam=glow(0xffffff,1,null,.5);scene.add(riteBeam);riteBeam.visible=false;
function riteClean(){altarGem.visible=true;riteU.pos.y=-99;relicG.visible=riteBeam.visible=false;uDawn.value=0;if(S)S.fin=null}
function riteSoul(z,c){const q=riteNow();if(!q||!q.need||S.qw>0||S.down)return;const p=mapId?icy[I(at(z.pos.x),at(z.pos.z))]?V(z.pos.x,z.pos.y-.6,z.pos.z):null:Math.hypot(z.pos.x-GRAVE[0],z.pos.z-GRAVE[2])<9.5?V(GRAVE[0],.95,GRAVE[2]):null;if(!p)return;
  S.qn=(S.qn||0)+1;const n=S.qn,col=mapId?0x9fe0ff:0xb58cff,g=new T.Group(),a=c.clone(),s=V(rnd(-1.5,1.5),rnd(1,2.4),rnd(-1.5,1.5));glow(col,.8,g,.9);glow(0xffffff,.3,g,1);const T0=mapId?.8:.95;
  fxAdd(g,T0,(dt,f)=>{const k=1-f.t/T0,e=k*k;g.position.set(a.x+(p.x-a.x)*e+s.x*Math.sin(k*3.14),a.y+(p.y-a.y)*e+s.y*Math.sin(k*3.14),a.z+(p.z-a.z)*e+s.z*Math.sin(k*3.14));if(Math.random()<dt*30)puff(g.position,col,1,.3,.12,.5,-.5)},()=>{puff(p,col,16,2.2,.16,.6,-1);tone(330+n*22,340+n*24,.35,.09,'triangle');if(mapId)play('crack',{p,v:.45,rate:.7+n*.02,gap:0});S.qf=1});
  if(n===Math.ceil(q.need/2))banner(mapId?'The ice remembers them':'It burns brighter','Half way');if(n>=q.need)S.qd=1.3}
function stepRite(dt){
  const q=riteNow();if(uDawn.value<(S.dawn||0))uDawn.value=Math.min(1,uDawn.value+dt/7);if(S.endT>0)riteEnd(dt);
  if(!q){if(S.skulls>=5&&!S.q)riteNext(1,2);relicG.visible=riteBeam.visible=false;return}
  if(S.qw>0&&!S.down&&(S.qw-=dt)<=0){S.qw=0;banner(q.say,q.tell);SND.bell();play('whisper',{v:.7,wet:.6,gap:0});if(mapId&&S.q===3){const p=V(POOLC[0],.3,POOLC[1]);play('shatter',{p,v:1,rate:.7});SND.boom(p);puff(p,0xcdeaff,90,8,.24,1.1,8,2);flash(p,0x9fe0ff,6)}}
  if(S.qd>0&&(S.qd-=dt)<=0){S.qd=0;riteNext(mapId?3:5,.2)}
  if(mapId&&S.q===1&&S.storm>0&&!S.fin&&!(S.qw>0)){let n=0;for(const f of fires)n+=f.lit;if(n>=3){for(const f of fires)if(f.lit){puff(f.pos,0xffb060,60,5,.24,1,-2);ring(f.pos,0xffa040,7,.8);f.t=FIRE.burns}S.qn=0;riteNext(2,1)}else if(n===2&&S.fr2!==S.round){S.fr2=S.round;toast('Two fires hold. One more',3)}}
  const a=S.fin?null:q.at&&!(S.qw>.15)?q.at():null;if(a)riteU.pos.set(a[0],a[1]+1.3,a[2]);else riteU.pos.y=-99;
  // the thing itself, wherever it stands
  let v=null;if(!mapId){if(S.q===4||S.q===5)v=GRAVE;else if(S.fin)v=[mid(28),1.52,mid(8)]}else if(S.fin)v=[S.fin.cx,S.fin.cy,S.fin.cz];else if(S.q===3)v=[POOLC[0],1.25+.12*Math.sin(S.time*1.6),POOLC[1]];
  altarGem.visible=!(S.fin&&!mapId);relicG.scale.setScalar(1.15);{const h=S.fin&&!mapId?1-.6*S.fin.p:1;for(let i=0;i<3;i++)if(i!==1)candleG.children[i].scale.y=h;const y=.8*h;candleG.core.position.y=y+.06;candleG.f.position.y=y+.12;candleG.h.position.y=y+.1}relicG.visible=!!v;candleG.visible=!mapId;crownG.visible=!!mapId;const t=S.time;S.qf=Math.max(0,(S.qf||0)-dt*1.6);
  if(v){relicG.position.set(...v);if(mapId){if(!S.fin)crownG.rotation.y=t*.6;crownG.h.material.opacity=.35+.1*Math.sin(t*3)}else{const k=(S.q===4?.25+.75*(S.qn||0)/RITE[0][4].need:1)*(S.fin?.7+S.fin.p*.6:1)+S.qf*.4,w=1+.12*Math.sin(t*17)+.08*Math.sin(t*29);candleG.core.scale.set(.16*k*w,.34*k*w,1);candleG.f.scale.set(.5*k,.95*k*w,1);candleG.h.scale.setScalar(2.6*k*w);if(Math.random()<dt*7*k)puff(V(v[0],v[1]+1.05,v[2]),0xb58cff,1,.2,.1,.9,-1.4)}}
  const m=a||(S.q===4&&!mapId&&!S.fin?GRAVE:null);riteBeam.visible=!!m;if(m){riteBeam.position.set(m[0],m[1]+5.2,m[2]);riteBeam.scale.set(.75,11,1);riteBeam.material.color.setHex(mapId?0x9fe0ff:0xb58cff);riteBeam.material.opacity=(.4+.1*Math.sin(t*2))*clamp((Math.hypot(P.pos.x-m[0],P.pos.z-m[2])-1.6)/4,0,1)}}
/* ---- the ending: hold the chapel, or walk the king to his grave ---- */
const MASS=70,WALK=1.25;
function startFin(k){const s=S.hor;S.qr=S.round;S.toSpawn=0;S.fin={k,t:0,p:0,sp:3.2,out:0,n:0,say:k==='mass'?'The Last Mass':'The King Walks'};const F=S.fin;S.qw=0;
  if(k==='mass'){banner('The last mass','Hold the chapel until the candle burns down');const p=V(mid(28),2.4,mid(8));SND.bell();setTimeout(()=>{if(S.fin===F)SND.bell()},1400);play('chant',{v:1,wet:.8,gap:0});play('bigboom',{v:.6,rate:.7});flash(p,0xb58cff,8);ring(p,0xb58cff,12,1.2);puff(p,0xb58cff,120,9,.3,1.3,1,2);if(!calm)S.shake=.4}
  else{const i0=I(at(P.pos.x),at(P.pos.z)),goal=I(at(POOLC[0]),at(POOLC[1]));F.path=wayTo(i0,goal);if(!F.path){S.fin=null;SND.no();return}F.len=F.path.length;F.i=0;F.x=SEAT[0];F.z=SEAT[2];F.cx=SEAT[0];F.cy=SEAT[1]+2.3;F.cz=SEAT[2];F.st=0;F.yaw=0;F.hold=3;startStorm(9,true);banner('He stands up','Walk him to his grave. Only his light is warm');play('groan',{v:1,rate:.42,wet:.8,gap:0});play('bigboom',{v:.7,rate:.6});play('chains',{v:.8,rate:.6});flash(V(F.cx,F.cy,F.cz),0x9fe0ff,8);if(!calm)S.shake=.4}
  hud()}
function wayTo(a,b){const d=new Int32Array(GW*GH).fill(-1),q=[b];d[b]=0;for(let h=0;h<q.length&&d[a]<0;h++)for(const o of[1,-1,GW,-GW]){const n=q[h]+o;if(kind[n]===FLOOR&&d[n]<0&&walk(n,q[h])){d[n]=d[q[h]]+1;q.push(n)}}
  if(d[a]<0)return null;const p=[a];let c=a;while(c!==b){let m=-1;for(const o of[1,-1,GW,-GW])if(d[c+o]>=0&&d[c+o]===d[c]-1&&walk(c,c+o)){m=c+o;if(p.length>1&&c-p[p.length-2]===o)break}if(m<0)return null;c=m;p.push(c)}return p}
function loseFin(a,b){S.fin.lost=1;S.fin=null;if(mapId)endStorm();banner(a,b);SND.no();play('sob',{v:.7,rate:.7,gap:0});for(const z of zeds)if(!z.dead)z.stun=Math.max(z.stun,1.5);S.toSpawn=0;hud()}
function stepFin(dt){const F=S.fin;F.t+=dt;unjam(dt);if(S.down)return;const live=zeds.reduce((n,z)=>n+!z.dead,0),cap=S.hor?Math.min(9,5+S.round*.3):Math.min(18,9+S.round*.7);
  if((F.sp-=dt)<=0&&live<cap&&F.p<.97){F.sp=(S.hor?2.3:1.2-.45*F.p)*Math.max(.62,1-S.round*.018)*rnd(.75,1.25);const near=F.n++%3===0;if(near)spawnZed('zed');else{const k=kindFor(S.round);spawnZed(k,k==='wolf'||k==='garg'||k==='wraith'?undefined:pickWin())}}
  if(F.k==='mass'){const inn=roomIdx()===5;F.p=clamp(F.p+(inn?dt/MASS:-dt/MASS*1.3),0,1);F.out=inn?0:F.out+dt;F.say=inn?'The Last Mass':'Get back to the chapel';
    if(F.out>12||F.out>4&&F.p<=0){loseFin('The candle goes out','Light it again in a later round');return}
    const v=Math.floor(F.p*5);if(v>(F.v||0)&&v<5){F.v=v;const p=V(mid(28),2.6,mid(8));SND.bell();play('chant',{v:.9,wet:.8,rate:1+.06*v,gap:0});[0,4,7].forEach((s,i)=>tone(147*Math.pow(2,(s+v*2)/12),147*Math.pow(2,(s+v*2)/12),2.4,.09,'triangle'));ring(p,0xb58cff,9,.9);flash(p,0xb58cff,6);banner(['','A voice joins','A second voice','A third voice','The fourth'][v],v===2?'Runes +2. Hold on':v===4?'Nearly done':'');if(v===2)S.runes=Math.min(4,S.runes+2);for(const z of zeds)if(!z.dead){const x=z.pos.x-p.x,q=z.pos.z-p.z,d=Math.hypot(x,q);if(d<11&&z.state==='chase'){z.stun=Math.max(z.stun,z.big?.6:1.7);shove(z,V(x,0,q),9)}}}
    if(F.p>=1)winFin()}
  else{S.storm=9;const d=Math.hypot(P.pos.x-F.x,P.pos.z-F.z),by=d<7.5&&Math.abs(P.fy-groundAt(F.x,F.z))<2.6;F.out=by?0:F.out+dt;F.say=by?'The King Walks':'He is waiting for you';
    if(F.out>22){loseFin('He sits back down','The crown is on the throne. Wake him in a later round');return}
    if(F.hold>0)F.hold-=dt;else if(by&&F.i<F.path.length){let j=F.i;while(j<F.path.length-1&&j<F.i+5&&clearLine(F.x,F.z,mid(F.path[j+1]%GW),mid(F.path[j+1]/GW|0)))j++;F.i=j;const tx=mid(F.path[j]%GW),tz=mid(F.path[j]/GW|0),dx=tx-F.x,dz=tz-F.z,l=Math.hypot(dx,dz),s=WALK*dt;if(l<=s||l<.15){F.x=tx;F.z=tz;F.i++}else{F.x+=dx/l*s;F.z+=dz/l*s;let a=Math.atan2(dx,dz)-F.yaw;a=((a%6.2832)+9.4248)%6.2832-3.1416;F.yaw+=a*Math.min(1,dt*3);F.st+=s;
        if(F.st>.78){F.st=0;F.ft=!F.ft;const o=F.ft?.2:-.2,p=V(F.x+Math.cos(F.yaw)*o,groundAt(F.x,F.z)+.03,F.z-Math.sin(F.yaw)*o),m=sigil(0x9fe0ff,.5,null,1.2);m.rotation.x=-Math.PI/2;m.position.copy(p);fxAdd(m,7,(dt,f)=>{m.material.opacity=Math.min(1,f.t/5)},()=>m.material.dispose());puff(p,0xdcecff,7,1.4,.13,.6,3);play('thud',{p,v:.7,rate:.5,wet:.4,gap:0});if(F.ft)play('chains',{p,v:.25,rate:.7,gap:0})}}
      const lj=Math.min(F.i,F.path.length-1),k=clamp(1-(F.path.length-1-lj+Math.hypot(mid(F.path[lj]%GW)-F.x,mid(F.path[lj]/GW|0)-F.z)/CELL)/F.path.length,0,1),v=Math.floor(k*3);F.p=Math.max(F.p,k);if(v>(F.v||0)&&v<3){F.v=v;F.hold=8;banner(v===1?'He stops to listen':'He is tired',v===1?'Stay close. Keep them off him':'Runes +2. One more stretch');if(v===2)S.runes=Math.min(4,S.runes+2);play('groan',{p:V(F.x,2,F.z),v:1,rate:.42,wet:.7,gap:0});SND.bell()}}
    const kn=F.hold>0&&F.v?.65:0;F.kn=(F.kn||0)+(kn-(F.kn||0))*Math.min(1,dt*2);const e=Math.min(1,dt*4);F.cx+=(F.x-F.cx)*e;F.cz+=(F.z-F.cz)*e;F.cy+=(groundAt(F.x,F.z)+2.3-F.kn+.04*Math.sin(F.st*8)-F.cy)*e;crownG.rotation.set(.1+F.kn*.4,F.yaw,0);if(Math.random()<dt*22){const y=rnd(.2,1.9);puff(V(F.cx+rnd(-.3,.3),F.cy-2.3+y+F.kn,F.cz+rnd(-.3,.3)),0xbfe9ff,1,.25,.12,.9,-.3)}
    crownG.h.scale.setScalar(3.2);if(F.i>=F.path.length)winFin()}}
function winFin(){const k=S.fin.k,p=k==='mass'?V(mid(28),2.4,mid(8)):V(S.fin.x,1,S.fin.z);S.fin=null;S.q=99;S.toSpawn=0;S.endT=11;S.endK=k;S.end0=0;S.safe=Math.max(S.safe||0,S.time+12);S.dawn=1;if(mapId)endStorm();S.shake=.7;
  SND.big(p);play('bigboom',{v:1,rate:.6,gap:0});SND.toll();ring(p,0xffffff,26,1.8);ring(p,mapId?0x9fe0ff:0xb58cff,18,1.4);flash(p,0xffffff,10);puff(p,mapId?0xcdeaff:0xd9c2ff,220,15,.32,1.8,0,2);for(const z of zeds)if(!z.dead){z.stun=Math.max(z.stun,9);z.atk=0}
  altarGem.visible=true;banner(k==='mass'?'It is finished':'The ice closes over him','');relicG.visible=false;hud()}
function riteEnd(dt){const t=11-(S.endT-=dt);S.endD=(S.endD||0)-dt;if(t>1.2&&S.endD<0){S.endD=.16;const l=zeds.filter(z=>!z.dead).sort((a,b)=>a.pos.distanceTo(P.pos)-b.pos.distanceTo(P.pos));if(l[0]){puff(chest(l[0]),0xffe2b0,30,3,.18,1.2,-2);hurt(l[0],1e9,{free:true,quiet:true})}}
  const say=(n,at,a,b)=>{if(S.end0===n&&t>at){S.end0=n+1;banner(a,b);SND.bell()}};say(0,3.4,...(S.endK==='mass'?['Five voices stop','Four hundred years of singing, and then quiet']:['He was only cold','Four hundred winters, and nobody had walked him home']));
  if(S.end0===1&&t>6.8){S.end0=2;for(const id in PERKS)if(id!==(mapId?'communion':'hearth')&&!has(id))S.perks.push(id);S.hp=maxHp();S.mana=maxMana();S.runes=4;S.bonus+=60;chal(S.endK);earn(3000);banner('Every draught is yours','+60 souls when this run ends');SND.buy();puff(P.pos,0xffe2b0,70,5,.2,1.2,-1.5);hud();store.set('run',pack().run)}
  if(S.gap>0)S.gap=Math.max(S.gap,S.endT+4);if(S.endT<=0)S.endT=0}
function pause(){""")
s=s.replace("#eaten{position:fixed","#riddle{font-style:italic;opacity:.85;max-width:34em;margin:.2em 0 .4em}#eaten{position:fixed",1)
r("window.gravewick={VM,","window.gravewick={M,pack,wayTo,walk,kind,riteBusy,RITE,GRAVE,POOLC,SEAT,riteNow,riteU,startFin,uDawn,relicG,")
