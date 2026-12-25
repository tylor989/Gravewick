# ================= HORROR: A BEAM IN THE DARK, HANDS ON YOU, AND SILENCE =================
# ---- the lantern throws a beam. you see what you point it at, and it trails behind when you spin round. only eyes carry outside it
r("const grP=pass('t b r tm hurt gm br',`uniform sampler2D t,b,r;uniform float tm,hurt,gm,br;","const grP=pass('t b r tm hurt gm br bm',`uniform sampler2D t,b,r;uniform float tm,hurt,gm,br;uniform vec4 bm;")
r("x*=1.02*br;","x*=1.02*br;if(bm.z>0.){vec2 q=(u-.5-bm.xy)*vec2(bm.w,1.);float d=length(q*vec2(.92,1.)),w=mix(.13,1.32,smoothstep(.66,.17,d)),e=smoothstep(.55,1.1,max(x.r,max(x.g,x.b)));x*=mix(1.,mix(w,max(w,.7),e),bm.z);}")
# ---- nearly all the colour is gone. blood keeps its own
r("x=mix(vec3(l),x,1.1-.42*gm);","x=mix(vec3(l),x,1.1-gm*(.74-.7*clamp((x.r-max(x.g,x.b)*2.1-.015)*7.,0.,1.)));")
r("{gm:gloom,br:1+gloom*($('bri').value/100-1),","{gm:gloom,bm:beamV,br:1+gloom*($('bri').value/100-1),")
r("let RT=null;const half=","const beamV=new T.Vector4(0,0,0,1);let RT=null;const half=")
r("function dreadAir(dt){","""let beamY=0,beamP=0,beamF=1;
function stepLamp(dt){ // where the beam points, a moment behind your eyes
  const k=1-Math.exp(-dt*7),w=((P.yaw-beamY)%6.2832+9.4248)%6.2832-3.1416;beamY+=w*k;beamP+=(P.pitch-beamP)*k;const th=Math.tan(cam.fov*Math.PI/360),r=((P.yaw-beamY)%6.2832+9.4248)%6.2832-3.1416,a=cam.aspect;
  if(!calm){if((S.flkT=(S.flkT??9)-dt)<0){S.flkT=S.flk>0?rnd(6,18):.55;S.flk=S.flk>0?0:1}const f=S.flk>0?.45+.55*Math.max(0,Math.sin(S.time*47)*Math.sin(S.time*19)):1;beamF+=(f-beamF)*Math.min(1,dt*30)}else beamF=1;
  beamV.set(clamp(r/(2*th*a),-.42,.42)+(calm?0:Math.sin(P.bob||0)*.008),clamp((beamP-P.pitch)/(2*th),-.4,.4)-.02,gloom*lit*(S.down?.55:1)*(beamF<.999?1:1),a);if(beamF<.999)beamV.z=1;lampF=beamF}
let lampF=1;
/* ---- one that reaches you unseen does not hit you. it takes hold ---- */
const GRAB={taps:5,max:3.2,bite:.62};
const canGrab=z=>S.hor&&!S.grab&&!S.boss&&!z.big&&!z.dog&&!z.air&&(z.type==='zed'||z.type==='caster')&&S.round>2&&S.time>(S.grabAt||0)&&!(S.safe>S.time);
function grab(z){S.grab={z,t:0,n:0,b:0,last:-1,crawl:!!z.crawl};z.atk=0;z.struck=true;z.stun=0;S.wind=0;P.vx=P.vz=0;casting=lefting=false;layGhost();hideEyes();S.halt=0;for(const q of zeds)q.halted=false;S.hurtT=.05;play('screech',{v:1,rate:.85,wet:.25,gap:0});play('gib',{v:.6,rate:.6,gap:0});play('snarl',{p:z.pos,v:1,at:.15,gap:0});if(!calm)S.shake=.45;S.flkT=0;S.flk=0}
function struggle(){const q=S.grab;if(!q||q.t<.22||S.time-q.last<.07)return;q.last=S.time;q.n++;S.kick=1.6;if(!calm)S.shake=Math.max(S.shake,.16);play('swing',{v:.4,rate:.8,gap:0});if(q.n>=GRAB.taps)letGo(true)}
function letGo(won){const q=S.grab,z=q.z;S.grab=null;S.grabAt=S.time+rnd(16,30);S.safe=Math.max(S.safe||0,S.time+1.1);if(won)for(const o of zeds)if(o!==z&&!o.dead&&!o.air&&o.pos.distanceTo(P.pos)<3){shove(o,V(o.pos.x-P.pos.x,0,o.pos.z-P.pos.z),7);o.atk=0;if(!o.big)o.stun=Math.max(o.stun,.8)}if(!z.dead){z.near=z.crawl?1.25:.9;z.atk=0;z.stun=Math.max(z.stun,won?1.3:.5);const f=V(z.pos.x-P.pos.x,0,z.pos.z-P.pos.z);shove(z,f,z.crawl?4:won?9:5);if(won){play('thud',{v:.9});play('crack',{v:.5});via='strike';hurt(z,Math.min(strikeDmg()*.6,z.max*.45),{melee:true});via=''}}}
function stepGrab(dt){const q=S.grab,z=q.z;q.t+=dt;S.hurtT+=dt;S.cd-=dt;S.melee-=dt;S.mana=Math.min(maxMana(),S.mana+dt*8);if(z.dead||!zeds.includes(z)){letGo(false);return}
  const h=z.head.getWorldPosition(V()),k=1-Math.exp(-dt*13),yaw=Math.atan2(P.pos.x-z.pos.x,P.pos.z-z.pos.z);P.yaw+=(((yaw-P.yaw)%6.2832+9.4248)%6.2832-3.1416)*k;P.pitch+=(clamp(Math.atan2(h.y-.05-P.pos.y,Math.max(.25,Math.hypot(h.x-P.pos.x,h.z-P.pos.z))),-1.2,.6)-P.pitch)*k;
  if(q.t>.5+q.b*GRAB.bite){q.b++;S.safe=0;hitPlayer(8,z);if(!S.grab||S.down){S.grab=null;return}play('squelch',{v:.9,rate:.8,gap:0});if(!calm)S.shake=.25}
  S.safe=Math.max(S.safe||0,S.time+.1);if(q.t>GRAB.max)letGo(false);findNear()}
function grabbing(z,dt){const q=S.grab,g=z.g,s=z.scale,m=1-Math.exp(-dt*12);z.t+=dt;z.ph+=dt*5;const a=Math.atan2(z.pos.x-P.pos.x,z.pos.z-P.pos.z),D=z.crawl?1.3:.84,x=P.pos.x+Math.sin(a)*D,y=P.pos.z+Math.cos(a)*D;z.pos.x+=(x-z.pos.x)*m;z.pos.z+=(y-z.pos.z)*m;z.pos.y=P.fy;z.yaw=Math.atan2(P.pos.x-z.pos.x,P.pos.z-z.pos.z);z.lx=z.pos.x;z.lz=z.pos.z;if(z.crawl)return;
  const b=Math.max(0,Math.sin(q.t*10.1-1.6)),lean=.3+.12*b;g.rotation.order='YXZ';g.rotation.set(0,z.yaw,Math.sin(z.t*21)*.03);g.position.set(z.pos.x,z.pos.y+(P.pos.y-P.fy-1.62*s)*.8,z.pos.z);z.body.rotation.set(0,0,0);z.tor.rotation.set(lean,Math.sin(z.t*17)*.05,0);z.fx.bend.value.set(lean,Math.sin(z.t*17)*.05,0);z.head.rotation.set(-lean*.9+.1*b,Math.sin(z.t*23)*.1,Math.sin(z.t*9)*.28);z.fx.jaw.value=.25+.65*b;
  z.arms.forEach((r,i)=>{r.rotation.set(-1.72-lean+Math.sin(z.t*19+i*2)*.07,0,(i?1:-1)*.05);r.fore.rotation.set(-.12,0,(i?-1:1)*.12)});
  g.updateMatrixWorld(true);const h=z.head.getWorldPosition(V()).sub(P.pos),l=h.length()||1;if(l<.5)g.position.addScaledVector(h,(.5-l)/l)}
addEventListener('pointerdown',()=>{if(S&&S.grab&&mode==='play')struggle()},true);addEventListener('keydown',e=>{if(!e.repeat&&S&&S.grab&&mode==='play'&&!/^(Escape|KeyP)$/.test(e.code))struggle()},true);
// turn round too fast and something may be standing there
function stepTurn(dt){const v=((P.yaw-(S.y0??P.yaw))%6.2832+9.4248)%6.2832-3.1416;S.y0=P.yaw;S.spin=(S.spin||0)*Math.exp(-dt*2.6)+v;S.turnT=(S.turnT??rnd(28,45))-dt;
  if(S.turnT>0||S.gap<=0&&S.toSpawn<1||Math.abs(S.spin)<1.25||ghost||S.boss||S.hounds||S.down||S.grab||S.out>0)return;if(zeds.some(z=>!z.dead&&z.pos.distanceTo(P.pos)<4.5)){S.turnT=2;return}const s=spotAt(P.yaw+Math.sign(S.spin)*.12,1.5,2.2);if(!s)return;S.spin=0;S.turnT=rnd(55,95);raiseGhost(...s,'jump',.62);play('screech',{v:1,rate:.95,wet:.4,gap:0});play('smash',{v:.45,rate:.6,wet:.4});if(!calm)S.shake=.4}
// you hear nothing of the one behind you until its breath is on your neck
function stepNear(dt){S.brT=(S.brT||0)-dt;S.tenT=(S.tenT||0)-dt;let n=null,D=4.2;for(const z of zeds)if(!z.dead&&!(z.rise>0)&&z.state==='chase'&&!z.dog&&!inSight(z.pos.x,z.pos.z)){const d=z.pos.distanceTo(P.pos);if(d<D){D=d;n=z}}
  if(n&&D<3.4&&S.brT<0){S.brT=rnd(2.6,4.5);play('whisper',{p:n.pos,v:1.05,rate:.62,wet:.12,gap:0})}
  if(S.fear>.3&&S.tenT<0){S.tenT=.85;const v=.2*S.fear;play('cello',{rate:2.24,v,wet:.5,gap:0});play('cello',{rate:2.38,v:v*.8,wet:.5,gap:0,at:.1})}}
function dreadAir(dt){""")
r("l.intensity=1.25*(play_?wallK","l.intensity=1.25*(play_?lampF*wallK")
r("  if(S.time>14)tip1('bright'","  stepLamp(dt);if(!S.down){stepTurn(dt);stepNear(dt)}if(S.time>14)tip1('bright'")
# the beam is only for Horror, and only while you play
r("function stepWorld(dt,t){","function stepWorld(dt,t){if(mode==='title'||mode==='shop'||!S||!S.hor)beamV.z=0;")
# hooks for the grab
r("else if(dist<reach&&lvl&&!S.down&&!z.lu){z.atk=","else if(dist<reach&&lvl&&!S.down&&!z.lu&&canGrab(z)&&(!inSight(z.pos.x,z.pos.z)||z.crawl&&Math.random()<.5)){grab(z);return true}else if(dist<reach&&lvl&&!S.down&&!z.lu){z.atk=")
r("  if(z.feed&&S.down){feeding(z,dt);return true}","  if(S.grab&&S.grab.z===z&&!S.down){grabbing(z,dt);return true}if(z.feed&&S.down){feeding(z,dt);return true}")
r("function recoil(z,dt){if(z.feed&&!z.crawl||","function recoil(z,dt){if(z.feed&&!z.crawl||S.grab&&S.grab.z===z&&!z.crawl||")
r("&&!(z.feed&&S.down)),n=L.length;","&&!(z.feed&&S.down)&&!(S.grab&&S.grab.z===z&&!z.crawl)),n=L.length;")
r("gameOver();return}}else stepPlayer(dt);","gameOver();return}}else if(S.grab)stepGrab(dt);else stepPlayer(dt);")
r("function melee(){if(S.melee>0||S.down)return;","function melee(){if(S.grab){struggle();return}if(S.melee>0||S.down)return;")
r("  if(S.blink>0||S.down)return;let mx=","  if(S.blink>0||S.down||S.grab)return;let mx=")
r("function rune(){if(S.runes<1||S.down)","function rune(){if(S.grab)return;if(S.runes<1||S.down)")
r("{if(mode!=='play'||S.down)return;P.yaw-=","{if(mode!=='play'||S.down||S.grab)return;P.yaw-=")
r("  const u=near;if(!u||S.down)return;","  const u=near;if(!u||S.down||S.grab)return;")
r("  const e=$('prompt'),key=a+","  if(S.grab){a=`${touch?'Tap':'Hit any key'}, fast, to break free`;c='';rr=null}const e=$('prompt'),key=a+")
r("S.hp=0;S.down=true;S.downT=0;","S.hp=0;S.down=true;S.downT=0;S.grab=null;")
# silent when you are not looking
r("  if((z.groan-=dt)<0){z.groan=rnd(4,11);","  if((z.groan-=dt)<0){z.groan=rnd(4,11);if(S.hor&&dist<9&&!z.big&&!inSight(z.pos.x,z.pos.z)){}else ")
# ---- less of a game on the screen
r("+(left>0&&left<6&&!S.boss?`   ${left} left`:'')","+(left>0&&left<6&&!S.boss&&!S.hor?`   ${left} left`:'')")
r("#killer{margin",".dread #pops{display:none}.dread .bl,.dread .br{opacity:.72}.dread .cross.hit i,.dread .cross.crit i{background:#c9b8a4;box-shadow:none}\n#killer{margin")
# ---- silence before each round, and something always happens in it
r("S.gap=6;if(relDue(S.round))S.relT=1.2;","S.gap=S.hor?10:6;if(S.hor){S.dr=rnd(3,5);S.hush=5}if(relDue(S.round))S.relT=1.2;")
r("S.hor=run?!!run.s.hor:dread===1;","S.hor=run?!!run.s.hor:dread===1;if(S.hor){beamY=P.yaw;S.gap=9;S.dr=3.2;S.drL='hang'}")
r("window.gravewick={","window.gravewick={GRAB,grab,struggle,stepTurn,beamV,")
r("z.head.rotation.set(-1.05+Math.sin(z.t*2.3)*.12,","z.head.rotation.set((S.grab&&S.grab.z===z?-1.75:-1.05)+Math.sin(z.t*2.3)*.12,")
r("b.toggle('dying',!!(S.down&&S.hor));","b.toggle('dying',!!(S.down&&S.hor));b.toggle('gripped',!!S.grab);")
r("#killer{margin",".gripped #touch,.gripped .banner,.gripped .from{opacity:.12!important}.gripped #prompt{font-size:22px!important}\n#killer{margin")
# challenges wait for the end of the run instead of cheering over it
r("toast(`Challenge complete: ${CHALS[k].name}. +${CHALS[k].pay} souls`,4.5);SND.buy()}","if(S.hor){(S.chq=S.chq||[]).push(`${CHALS[k].name}, +${CHALS[k].pay} souls`);return}toast(`Challenge complete: ${CHALS[k].name}. +${CHALS[k].pay} souls`,4.5);SND.buy()}")
r("$('best2').textContent=rec?","if(S.chq)$('carried').insertAdjacentHTML('beforeend',S.chq.map(q=>`<span>${q}</span>`).join(''));$('best2').textContent=rec?")
