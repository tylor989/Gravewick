# ================= HORROR: ANOTHER WAY TO PLAY, ASKED FOR ON THE OPENING SCREEN. THE SAME DEAD, THE SAME ROOMS, AND NEARLY NO LIGHT =================
# --- the question
r('<div class="row maps"><button id="map0"','''<div class="ask" role="group" aria-labelledby="askh"><b id="askh">How do you want to play?</b><div class="row maps"><button id="dr0" class="quiet" aria-pressed="false">Survival</button><button id="dr1" class="quiet" aria-pressed="false">Horror</button></div><p id="drsay" aria-live="polite"></p></div>
  <div class="row maps"><button id="map0"''')
r('.maps button{min-height:44px;padding:0 18px}','''.maps button{min-height:44px;padding:0 18px}.ask b{display:block;font-size:20px;margin-bottom:6px}.ask .maps{margin-bottom:4px}.ask #drsay{margin:0 0 12px;font-size:17px}#dr1[aria-pressed=true]{background:#d8392f3d;box-shadow:inset 0 0 0 3px #ff5a4d}#play:disabled{opacity:.6;cursor:default}
.dread .screen{background:linear-gradient(#05030400 0,#05030466 35%,#050304f5 78%)}.dread .solid{background:#050304e8}.dread .cross{opacity:.5}
#title{justify-content:flex-start}#title h1{margin-top:auto}@media(max-height:700px){#title h1{font-size:60px}#title>p{margin-bottom:10px}#title .keys{margin-top:14px}}
@media(max-height:500px) and (orientation:landscape){#title>p{display:none}#title h1{font-size:52px}#title{padding-top:12px}.ask b{display:inline-block;margin:0 14px 0 0}.ask .maps{display:inline-flex;vertical-align:middle;margin:0}.ask #drsay{margin:4px 0 8px;font-size:16px}}''')
r('<label for="gfx">Graphics<select','<label for="bri" id="brirow" hidden>Brightness<input id="bri" type="range" min="60" max="240" value="100"></label>\n    <label for="gfx">Graphics<select')
r("let device=store.get('device',null);","let dread=store.get('dread',null);dread=dread===1||dread===0?dread:null;let gloom=0,lit=1;const HR=()=>mode==='title'||mode==='shop'?dread===1:!!(S&&S.hor),bestKey=()=>(mapId?'best1':'best')+(HR()?'H':'');\nlet device=store.get('device',null);")
r("function toTitle(){","""function askDread(){
  $('dr0').setAttribute('aria-pressed',dread===0);$('dr1').setAttribute('aria-pressed',dread===1);
  $('drsay').textContent=dread===null?'Pick one to begin. You can change it before any run.':dread?'Almost no light. Fewer of the dead, but they hit harder, and some only move when you look away. Expect jump scares and sudden noises.':'Crowds of the dead, big magic and a fast fight.';
  $('play').disabled=dread===null;if(!waiting)$('play').textContent=dread===null?'Survival or Horror?':M().go;document.body.classList.toggle('dread',HR());$('brirow').hidden=!HR();bestLine()}
function setDread(i){dread=i;store.set('dread',i);askDread()}
for(const i of[0,1])$('dr'+i).onclick=()=>setDread(i);
function toTitle(){""")
r("if(!waiting)$('play').textContent=m.go;bestLine();store.set('map',i)}","askDread();store.set('map',i)}")
r("$('play').textContent=M().go;show('title')}","show('title');askDread()}")
r("$('play').disabled=false;setMap(","setMap(");r("show('title');requestAnimationFrame(frame);","show('title');askDread();requestAnimationFrame(frame);")
r("b.textContent=`Continue round ${run.s.round}`;","if(dread===null)dread=run.s.hor?1:0;b.textContent=`Continue round ${run.s.round}${run.s.hor?', Horror':''}`;askDread();")
r("const bk=mapId?'best1':'best',b=","const bk=bestKey(),b=");r("const b=store.get(mapId?'best1':'best',null);","const b=store.get(bestKey(),null);")
r("`Your best is round ${b.round}`:''}","`Your best${HR()?' in Horror':''} is round ${b.round}`:''}")
r("run:{v:2,s:{round:S.round,","run:{v:2,s:{hor:S.hor,round:S.round,")
r("waiting=false;S=fresh();if(run){Object.assign(S,run.s);","waiting=false;S=fresh();S.hor=run?!!run.s.hor:dread===1;document.body.classList.toggle('dread',S.hor);$('brirow').hidden=!S.hor;if(run){Object.assign(S,run.s);S.hor=!!run.s.hor;")
r("if(!run)banner(M().open,'Mend windows, earn essence, open doors')}","S.dr=rnd(24,34);if(!run)banner(S.hor?'Stay in your light':M().open,'Mend windows, earn essence, open doors')}")
r("mus:+$('mus').value,gfx:","mus:+$('mus').value,bri:+$('bri').value,gfx:");r("for(const i of['sens','vol','mus','gfx','assist'])","for(const i of['sens','vol','mus','bri','gfx','assist'])");r("if(opt.mus!=null)$('mus').value=opt.mus;","if(opt.mus!=null)$('mus').value=opt.mus;if(opt.bri)$('bri').value=opt.bri;")
# --- the dark: moon, sky, fog and the sky's soft light all fall away. what is left is your staff and a few weak torches
r("scene.fog=new T.FogExp2(0x47191f,.0175);","""T.ShaderLib.physical.uniforms.dimU={value:dimU};{const k=T.ShaderChunk.envmap_physical_pars_fragment,A='#if defined( USE_ENVMAP )',B=' * envMapIntensity;';T.ShaderChunk.envmap_physical_pars_fragment=k.replace(A,A+'\\nuniform vec3 dimU[1];').split(B).join(' * envMapIntensity * dimU[0];')}
scene.fog=new T.FogExp2(0x47191f,.0175);""")
r("envs=[],SHV=[],","envs=[],dimU=[V(1,1,1)],uDk={value:1},SHV=[],")
r("red:uRed,wx:uWx}","red:uRed,wx:uWx,dk:uDk}");r("uniform float uT,ice,red,wx;","uniform float uT,ice,red,wx,dk;")
r("wx*(1.-.35*smoothstep(.15,.9,h)));\ngl_FragColor=vec4(c,1.);","wx*(1.-.35*smoothstep(.15,.9,h)));\ngl_FragColor=vec4(c*dk,1.);")
r("scene.fog.density+=(d-scene.fog.density)*Math.min(1,dt*.8);scene.fog.color.lerp(c,","if(HR())c.setHex(mapId?0x05080e:0x0a0406);scene.fog.density+=((HR()?Math.min(.1,.05+(d-M().dens)*.45):d)-scene.fog.density)*Math.min(1,dt*(HR()?2:.8));scene.fog.color.lerp(c,")
r("torchL.forEach((l,i)=>{const o=nr[i][0];","stepGloom(dt,t);torchL.forEach((l,i)=>{if(i===1&&gloom>.02){lantern(l,t);return}const o=nr[i][0];l.distance=15-7*gloom;l.color.setHex(M().torch);")
r("+Math.sin(t*23+o.ph)*.11)*clamp(1.6-nr[i][1]/900,.0,1)});","+Math.sin(t*23+o.ph)*.11)*clamp(1.6-nr[i][1]/900,.0,1)*(1-.45*gloom)*lit});")
r("if(o.s.visible)o.s.scale.setScalar((o.k||2.4)*k)}","if(o.s.visible)o.s.scale.setScalar((o.k||2.4)*k*(1-.5*gloom)*Math.max(.01,lit))}")
r("function stepWorld(dt,t){","""function stepGloom(dt,t){
  const on=HR()?1:0;gloom+=(on-gloom)*Math.min(1,dt*2.2);if(Math.abs(on-gloom)<.004)gloom=on;const k=1-gloom;
  lit+=((mode==='play'&&S.out>0?0:1)-lit)*Math.min(1,dt*(calm?3:9));flameM.visible=lit>.3;
  moon.intensity=1.55*(1-Math.max(0,deep))*(1-.9*gloom);hemi.intensity=(mapId?.6:.3)*(1-.82*gloom);dimU[0].setScalar(1-(mapId?.9:.84)*gloom);uDk.value=1-.86*gloom;
  if(k===1&&torchL[1].distance!==15){torchL[1].distance=15;torchL[1].decay=1.7}}
const _ln=V();
function lantern(l,t){ // the light you carry. it shivers when something you have not seen is close
  const play_=mode==='play';let f=1;if(play_&&!calm){const q=S.fear||0;f=1-q*(.16+.3*Math.max(0,Math.sin(t*31)*Math.sin(t*13.7+1)))}
  _ln.set(.34,-.5,.1).applyEuler(cam.rotation).add(cam.position);l.position.copy(_ln);l.distance=17;l.decay=1.05;l.color.setHex(play_?SPELLS[spell().id].col:M().torch).lerp(C.setHex(0xffe2c0),.62);l.intensity=1.25*gloom*f*lit}
function stepWorld(dt,t){""")
# the film goes grey, grainy and closes in at the edges
r("const grP=pass('t b r tm hurt',`uniform sampler2D t,b,r;uniform float tm,hurt;","const grP=pass('t b r tm hurt gm br',`uniform sampler2D t,b,r;uniform float tm,hurt,gm,br;")
r("x=mix(vec3(l),x,1.1);","x=mix(vec3(l),x,1.1-.42*gm);");r("x*=1.-v*1.05;","x*=1.-v*(1.05+.75*gm);");r("*43758.5)-.5)*.012;","*43758.5)-.5)*(.012+.022*gm);");r("+texture2D(r,u).rgb;x*=1.02;","+texture2D(r,u).rgb;x*=1.02*br;")
r("draw(grP,RT.ldr,{","draw(grP,RT.ldr,{gm:gloom,br:1+gloom*($('bri').value/100-1),")
# --- the dead: fewer, tougher, and some of them only move when you look away
r("addM(hd?houndEyeB:eyeB,hd?houndEyeM:eyeM,z.head,false);","z.eye=addM(hd?houndEyeB:eyeB,hd?houndEyeM:eyeM,z.head,false);")
r("z.parts.forEach(m=>m.castShadow=true);z.g.position.copy(z.pos);zeds.push(z);return z;","z.eye.visible=true;z.eye.scale.setScalar(S.hor?1.18:1);z.stalk=false;if(S.hor&&type!=='boss'){z.max=z.hp*=Math.min(2.8,1.35+S.round*.08);if(type==='zed'&&!ghosting&&S.round>=2&&Math.random()<Math.min(.5,.24+S.round*.03)){z.stalk=true;z.eye.visible=false;z.speed=4.4;z.seen=0;z.cl=0;z.held=false;z.hl=z.hp}}z.parts.forEach(m=>m.castShadow=true);z.g.position.copy(z.pos);zeds.push(z);return z;")
r("  if(z.type==='wraith')return stepWraith(z,dt);if(z.type==='garg'){if(z.air)","  if(z.stalk&&z.state==='chase'&&held(z,dt)){g.position.x=z.pos.x;g.position.z=z.pos.z;return true}\n  if(z.type==='wraith')return stepWraith(z,dt);if(z.type==='garg'){if(z.air)")
r("function stepZed(z,dt){","""function inSight(x,z){ // is this spot on the screen, in the light, with nothing in between?
  const dx=x-P.pos.x,dz=z-P.pos.z,d=Math.hypot(dx,dz)||.01;if(d>15||lit<.4)return false;
  return(-Math.sin(P.yaw)*dx-Math.cos(P.yaw)*dz)/d>Math.cos(Math.min(1.35,Math.atan(Math.tan(cam.fov*Math.PI/360)*cam.aspect)+.07))&&clearLine(x,z,P.pos.x,P.pos.z)}
function held(z,dt){ // true while your eyes are pinning it. they cannot do it for ever
  z.groan=9;if(z.stun>0||z.atk>0||S.down)return false;
  if((z.cl-=dt)<0){z.cl=.08;const was=z.held;z.held=inSight(z.pos.x,z.pos.z);if(z.held&&!was&&!z.met){z.met=true;if(z.pos.distanceTo(P.pos)<8)play('creak',{p:z.pos,v:.45,rate:.55});tip1('stalk','Some of the dead only move when you look away. They will not hold still for ever')}}
  if(z.hp<z.hl){z.hl=z.hp;z.seen+=.45}
  if(!z.held){z.seen=Math.max(0,z.seen-dt*.4);return false}
  if((z.seen+=dt)<5)return true;
  z.stalk=false;z.eye.visible=true;z.speed=5;z.groan=rnd(4,9);z.jo=1.4;play('screech',{p:z.pos,v:.6,rate:.8,wet:.5});S.shake=Math.max(S.shake,.15);return false}
function stepZed(z,dt){""")
r("S.toSpawn=S.hounds?Math.min(30,5+S.round):S.boss?26:Math.round(roundCount(S.round)*(S.event==='ley'?1.5:1));","S.toSpawn=S.hounds?Math.min(30,5+S.round):S.boss?26:Math.round(roundCount(S.round)*(S.event==='ley'?1.5:1));if(S.hor)S.toSpawn=Math.max(4,Math.round(S.toSpawn*Math.min(.85,.45+S.round*.025)));")
r("live<(S.hounds?7:S.boss?9:22)","live<(S.hor?(S.hounds?5:S.boss?6:Math.min(16,7+Math.round(S.round*.6))):S.hounds?7:S.boss?9:22)")
r("Math.max(.35,2.1*Math.pow(.92,S.round))*rnd(.7,1.3);","Math.max(.35,2.1*Math.pow(.92,S.round))*rnd(.7,1.3)*(S.hor?Math.max(1.05,1.8-S.round*.07):1);")
r("function earn(n){","function earn(n){if(S.hor)n=Math.round(n*.16)*10;")
r("return;S.hp-=d;S.bareRound=false;","return;S.hp-=S.hor?d*1.3:d;S.bareRound=false;")
r("if(S.hurtT>3.5-.4*up('heal'))","if(S.hurtT>(S.hor?5.5:3.5)-.4*up('heal'))")
r("const digs=w=>mapId?","let ghosting=false;const digs=w=>ghosting?false:mapId?")
# the last thing you see is what killed you
r("S.hp=0;S.down=true;S.downT=0;","S.hp=0;S.down=true;S.downT=0;if(S.hor){S.kl=z&&z.pos&&z.g?z:null;play('screech',{v:.8,rate:.7,wet:.6});layGhost()}")
r("if(S.down){S.downT+=dt;","if(S.down){S.downT+=dt;if(S.hor){if(S.downT>1.3)S.out=9;const z=S.kl;if(z){z.near=1.35;const h=z.head.getWorldPosition(V()),a=Math.atan2(P.pos.x-h.x,P.pos.z-h.z),e=((a-P.yaw)%6.2832+9.4248)%6.2832-3.1416,k=Math.min(1,dt*7);P.yaw+=e*k;P.pitch+=(Math.atan2(h.y-.04-P.pos.y,Math.max(.3,Math.hypot(h.x-P.pos.x,h.z-P.pos.z)))-P.pitch)*k;z.jo=1}}")
r("Math.max(.35,EYE-S.downT*1.6)","Math.max(S.hor?1.05:.35,EYE-S.downT*1.6)")
r("staff.gem.material.emissiveIntensity=2+S.kick*5;vmL.intensity=1.1+S.kick*2.4;","staff.gem.material.emissiveIntensity=(2+S.kick*5)*Math.max(.03,lit);vmL.intensity=(1.1+S.kick*2.4)*lit;staff.gl.material.opacity=(staff.gl.o0??=staff.gl.material.opacity)*lit;hand.gl.material.opacity=(hand.gl.o0??=hand.gl.material.opacity)*lit;")
# --- dread: a slow hand that decides when to frighten you. nothing it shows can touch you
r("function stepPlay(dt){","""let ghost=null;
function layGhost(){if(!ghost)return;const z=ghost.z;ghost=null;z.g.visible=false;z.fx.dis.value=0;pool[z.pk].push(z)}
function raiseGhost(x,z0,kind,life){ // a borrowed body that only stands there
  layGhost();const w=wins.find(q=>q.m===mapId);ghosting=true;const z=spawnZed('zed',w);ghosting=false;zeds.splice(zeds.indexOf(z),1);z.state='chase';z.rise=0;z.pos.set(x,groundAt(x,z0),z0);z.stun=99;z.groan=99;z.yaw=Math.atan2(P.pos.x-x,P.pos.z-z0);ghost={z,kind,t:0,life,end:0};stepZed(z,.001);return ghost}
const openView=(x,z)=>{for(let k=.08;k<.97;k+=.05)if(blocksShot(P.pos.x+(x-P.pos.x)*k,P.fy+1.3,P.pos.z+(z-P.pos.z)*k))return false;return true};
function spotAt(a,lo,hi,see=true){for(let i=0;i<24;i++){const q=a+rnd(-.45,.45),d=rnd(lo,hi),x=P.pos.x-Math.sin(q)*d,z=P.pos.z-Math.cos(q)*d;if(!solidAt(x,z,P.fy)&&Math.abs(groundAt(x,z)-P.fy)<.7&&(!see||clearLine(x,z,P.pos.x,P.pos.z)&&openView(x,z))&&!zeds.some(e=>!e.dead&&Math.hypot(e.pos.x-x,e.pos.z-z)<1.5))return[x,z]}return null}
const behindAt=(a,d)=>({x:P.pos.x-Math.sin(a)*d,z:P.pos.z-Math.cos(a)*d});
const SCARES={
  out(){S.out=rnd(2,3.2);S.outA=true;play('gust',{v:.55,rate:.7,wet:.5});play('whisper',{v:.4,at:.7,pan:rnd(-.7,.7),wet:.8});return true},
  behind(){const a=P.yaw+Math.PI+rnd(-.4,.4);for(let i=0;i<5;i++)play(mapId?'snow':'stone',{p:behindAt(a,6.5-i*1.15),v:.55,rate:.8,at:i*.46,gap:0,wet:.35});play('whisper',{p:behindAt(a,1),v:.5,at:2.5,wet:.6});if(Math.random()<.5){const s=spotAt(a,4,6);if(s)raiseGhost(...s,'wait',9)}return true},
  figure(){const s=spotAt(P.yaw,6.5,9.5);if(!s)return false;raiseGhost(...s,'figure',10);play('creak',{v:.25,rate:.5,wet:.8});return true},
  knock(){const w=wins.filter(q=>q.m===mapId&&q.pos.distanceTo(P.pos)<18).sort((a,b)=>a.pos.distanceTo(P.pos)-b.pos.distanceTo(P.pos))[0];if(!w)return false;for(const[t,v]of[[0,.7],[.34,.75],[.68,.8],[1.9,1]])play(t>1?'smash':'thud',{p:w.pos,v,at:t,gap:0,wet:.5});return true},
  hush(){S.hush=7;return true}};
function stepDread(dt){
  if(!S.hor)return;S.out=Math.max(0,(S.out||0)-dt);S.hush=Math.max(0,(S.hush||0)-dt);S.jump=(S.jump??70)-dt;
  if(S.time>14)tip1('bright','Too dark? Pause to change the brightness');
  let nd=99,hid=0;for(const z of zeds)if(!z.dead&&!(z.rise>0)){const d=z.pos.distanceTo(P.pos);nd=Math.min(nd,d);if(d<9&&!inSight(z.pos.x,z.pos.z))hid=Math.max(hid,1-d/9)}
  S.fear=(S.fear||0)+(hid-(S.fear||0))*Math.min(1,dt*4);
  if((nd<9||S.hush>0)&&S.hp>=maxHp()*.35&&!S.down&&(S.hb2=(S.hb2||0)-dt)<0){const k=S.hush>0?.4:nd/9;S.hb2=.62+k*.6;play('heart',{v:.7-.4*k,wet:0,vary:.02})}
  if(S.outA&&S.out<=0&&!S.down){S.outA=false;play('ember',{v:.25});const s=S.jump<0&&Math.random()<.6&&spotAt(P.yaw,1.7,2.5);if(s){raiseGhost(...s,'jump',.55);S.jump=rnd(80,130);play('screech',{v:.85,rate:.9,wet:.5});if(!calm)S.shake=.3}}
  if(ghost){const q=ghost,z=q.z,d=Math.hypot(z.pos.x-P.pos.x,z.pos.z-P.pos.z);q.t+=dt;z.stun=99;z.yaw=Math.atan2(P.pos.x-z.pos.x,P.pos.z-z.pos.z);if(q.kind==='jump')z.jo=1.2;stepZed(z,dt);
    if(!q.end){const seen=inSight(z.pos.x,z.pos.z);if(q.kind==='wait'&&seen&&!q.s){q.s=q.t;play('thud',{v:.5,wet:.6});play('screech',{p:z.pos,v:.35,rate:.6,wet:.7})}
      if(q.t>q.life||q.s&&q.t-q.s>.7||q.kind==='figure'&&(d<4.5||!seen&&q.t>2.5)||shots.some(s=>Math.hypot(s.p.x-z.pos.x,s.p.z-z.pos.z)<1.2)){q.end=.001;if(q.kind!=='jump')play('whisper',{p:z.pos,v:.45,wet:.8,rate:.8})}}
    else{q.end+=dt;z.fx.dis.value=Math.min(1,q.end*2.4);if(q.end>.45)layGhost()}}
  if(!S.down&&(S.dr-=dt)<0){const l=Object.keys(SCARES).filter(k=>k!==S.drL&&!(k==='out'&&(S.boss||S.hounds)));for(let i=0;i<4;i++){const k=pick(l);if(SCARES[k]()){S.drL=k;break}}S.dr=rnd(20,42)}
}
// no tune here: long low notes far apart, and things you cannot place
function dreadAir(dt){const v=$('mus').value/100;if(!AC)return;if(S.hush>0){windG.gain.setTargetAtTime(.002,AC.currentTime,.3);return}
  if(v&&(S.beat=(S.beat||0)-dt)<0){S.beat=rnd(5,9);const f=pick([.42,.45,.5,.53]);play('cello',{rate:f,v:.34*v,bus:musG,wet:0,gap:0});play('cello',{rate:f*1.06,v:.2*v,bus:musG,wet:0,gap:0,at:1.2});if(Math.random()<.4)play('chant',{rate:.5,v:.16*v,bus:musG,wet:0,gap:0,at:.6})}
  if((S.oddT=(S.oddT??9)-dt)<0){S.oddT=rnd(7,16);const o={pan:rnd(-.95,.95),wet:.9,vary:.2};play(...pick([['whisper',{...o,v:.16}],['drag',{...o,v:.22}],['creak',{...o,v:.18,rate:.5}],['groan',{...o,v:.12,rate:.6}],['chains',{...o,v:.14,rate:.7}],['knock',{...o,v:.2,rate:.6}]]))}}
function stepPlay(dt){""")
r("hudTick();stepToast(dt);stepFroms(dt);stepTips();stepMusic(dt);","stepDread(dt);hudTick();stepToast(dt);stepFroms(dt);stepTips();stepMusic(dt);")
r("stepAir(dt);if(!AC||!v)return;S.beat=","stepAir(dt);if(S.hor)return dreadAir(dt);if(!AC||!v)return;S.beat=")
r("function wipe(){","function wipe(){layGhost();lit=1;")
r("window.gravewick={","window.gravewick={setDread,get dread(){return dread},SCARES,get ghost(){return ghost},get gloom(){return gloom},get lit(){return lit},inSight,")
r("mode==='title'?($('resume2').hidden?$('play'):$('resume2'))","mode==='title'?($('resume2').hidden?$('play').disabled?$('dr0'):$('play'):$('resume2'))")
