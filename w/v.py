# ================= HORROR: DARK UP CLOSE, AND A DEATH WORTH FEARING =================
# ---- near a wall the lantern and the flash of a spell no longer turn night into day
r("const flash=(p,c,i=2.5)=>{const l=flashL[flashI++%2];l.position.copy(p);l.color.setHex(c);l.intensity=i*1.7};","const flash=(p,c,i=2.5)=>{const l=flashL[flashI++%2];l.position.copy(p);l.color.setHex(c);l.intensity=i*1.7*(1-gloom*(.8-.45*Math.min(1,cam.position.distanceTo(p)/11)))};")
r("const _ln=V();","const _ln=V();let wallK=1;")
r("l.intensity=1.25*(1-.35*dw)","if(play_){const w=S.down?9:wallDist(P.pos,fwd(),8);wallK+=((.34+.66*sst(1.2,6.5,w))-wallK)*.12}l.intensity=1.25*(play_?wallK*(S.down?.62+.38*Math.sin(t*27)*Math.sin(t*8.3):1):1)*(1-.35*dw)")
r("boltL.intensity=(b0.id==='bolt'?2:3.6)*(1-gloom*(1-.42*(.35+.65*near_)))","boltL.intensity=(b0.id==='bolt'?2:3.6)*(1-gloom*(1-.42*(.35+.65*near_)*(.45+.55*wallK)))")
# ---- the end of a run: on your back, with them over you
r("function gore(z,o){ // dead","""const FEED={bites:[.95,1.4,1.8,2.1,2.35],dark:2.55,end:3.5};
const canFeed=z=>!z.dead&&!z.big&&!z.dog&&!z.air&&z.type!=='wraith'&&z.type!=='garg'&&z.state==='chase'&&!(z.rise>0);
function feast(){ // who gets to you first, and where the rest kneel
  const d=z=>Math.hypot(z.pos.x-P.pos.x,z.pos.z-P.pos.z),l=zeds.filter(z=>canFeed(z)&&d(z)<6&&Math.abs(z.pos.y-P.fy)<1.2).sort((a,b)=>(b===S.kl)-(a===S.kl)||d(a)-d(b));S.bite=0;S.hurtT=0;
  const kl=S.kl,own=kl&&!canFeed(kl)&&kl.type!=='wraith'&&!kl.dead&&zeds.includes(kl);if(!own)S.kl=l[0]||null;const lead=S.kl,a0=lead?Math.atan2(lead.pos.x-P.pos.x,lead.pos.z-P.pos.z):0;let n=0;
  if(own&&kl.dog)kl.feed={x:P.pos.x+Math.sin(a0)*1.3,z:P.pos.z+Math.cos(a0)*1.3,a:0,k:0};
  for(const a of own?[1.15,-1.15,2.1,-2.1]:[0,1.15,-1.15,2.1,-2.1]){const z=l[n];if(!z)break;const r=a?1.45:z.crawl?1.15:1.02,x=P.pos.x+Math.sin(a0+a)*r,q=P.pos.z+Math.cos(a0+a)*r;if(a&&solidAt(x,q))continue;z.feed={x,z:q,a,k:0};z.near=.5;if(z.arm)z.arm.visible=false;z.atk=0;z.cast=0;z.wake=0;n++}
  for(const z of zeds)if(!z.feed)z.near=Math.max(z.near,z===S.kl?2.9:3.4)}
function feeding(z,dt){const f=z.feed,t=S.downT,g=z.g,s=z.scale,k=f.k=Math.min(1,f.k+dt*1.5),e=k*k*(3-2*k),m=Math.min(1,dt*6);z.t+=dt;z.pos.x+=(f.x-z.pos.x)*m;z.pos.z+=(f.z-z.pos.z)*m;z.yaw=Math.atan2(P.pos.x-z.pos.x,P.pos.z-z.pos.z);z.crowd=0;
  const last=f.a?0:sst(FEED.dark+.25,FEED.end-.2,t),b=Math.max(0,1-Math.abs(t-(FEED.bites[S.bite-1]??-9)-.06)*7)*(f.a?.3:1),jerk=Math.sin(z.t*(f.a?13:9)+f.a*5);
  g.rotation.order='YXZ';g.rotation.set(0,z.yaw,0);g.position.set(z.pos.x,z.pos.y-(f.a?.42:.72)*s*e-.16*b-.2*last,z.pos.z);z.ph+=dt*4;if(z.crawl)return;
  if(z.dog){const c=.1*b+.12*last;g.position.set(z.pos.x+Math.sin(z.yaw)*c,z.pos.y-.3*s*e,z.pos.z+Math.cos(z.yaw)*c);z.body.rotation.x=.06;z.body.position.y=0;z.head.rotation.set(.1+.3*b-.12*Math.sin(z.t*7),Math.sin(z.t*17)*.12,Math.sin(z.t*5)*.2);z.legs.forEach((q,i)=>{q.rotation.x=i<2?-.3:.25});return}
  const lean=(f.a?.62:.78)*e+.22*b+.16*last;z.body.rotation.set(.05,0,0);z.tor.rotation.set(lean,0,jerk*.05);z.fx.bend.value.set(lean,0,jerk*.05);
  const hy=z.pos.y-(f.a?.42:.72)*s*e+(1+.8*Math.cos(lean))*s-P.pos.y,hd=Math.max(.2,Math.hypot(f.x-P.pos.x,f.z-P.pos.z)-(.12+.8*Math.sin(lean))*s);z.head.rotation.set(clamp(Math.atan2(hy,hd)-lean,-.95,.5)*e,Math.sin(z.t*1.9+f.a)*.1,(f.a?.3:.22)*Math.sin(z.t*1.1+f.a*3));z.fx.jaw.value=Math.max(.16+.1*Math.sin(z.t*5+f.a),f.a?0:.75*Math.min(1,FEED.bites.reduce((m,q)=>Math.max(m,sst(q-.3,q-.05,t)*(1-sst(q,q+.09,t))),0)),last*.95);
  z.arms.forEach((a,i)=>{const o=(i?1:-1);a.rotation.set(-(f.a?1.05:.5)*e-.16*Math.sin(z.t*11+i*2.6+f.a),0,o*(f.a?.16:.62)*e);a.fore.rotation.set(-.45-.25*Math.sin(z.t*11+i*2.6+1),0,0)});
  g.updateMatrixWorld(true);const h=z.head.getWorldPosition(V()).sub(P.pos),l=h.length()||1,lo=(f.a?.7:.56-.06*last)*s;if(l<lo)g.position.addScaledVector(h,(lo-l)/l)}
function stepDeath(dt){const t=S.downT;if(S.bite===undefined)feast();S.hurtT+=dt*.55;S.fear=0;if(t>FEED.dark)S.out=9;const z=S.kl;
  if(z){const h=z.head.getWorldPosition(V()),e=((Math.atan2(P.pos.x-h.x,P.pos.z-h.z)-P.yaw)%6.2832+9.4248)%6.2832-3.1416,k=Math.min(1,dt*7);if(Math.hypot(h.x-P.pos.x,h.z-P.pos.z)>.12)P.yaw+=e*k;P.pitch+=(Math.min(1.05,Math.atan2(h.y-.1-P.pos.y,Math.max(.22,Math.hypot(h.x-P.pos.x,h.z-P.pos.z))))-P.pitch)*k;if(!z.feed)z.jo=1}else P.pitch+=(.35-P.pitch)*Math.min(1,dt*3);
  if(t>=FEED.bites[S.bite]&&(z||zeds.some(q=>q.feed))){S.bite++;const f=fwd(),p=V(P.pos.x,P.pos.y-.2,P.pos.z).addScaledVector(f,.42);spray(p,{x:-f.x*.4,z:-f.z*.4},S.bite>3?50:34,1.7,2.7,.013,1);if(S.bite%2)meat(p,{x:rnd(-1,1),z:rnd(-1,1)},2,2);S.hurtT=.12;S.gore=1;play('squelch',{v:1,rate:rnd(.7,.95),gap:0});play(S.bite%2?'crack':'gib',{v:.6,rate:rnd(.7,1),at:.05,gap:0});if(z?.feed)play('snarl',{v:.45,rate:.8,at:.12,wet:.1});if(!calm)S.shake=.22}
  if(t>FEED.dark&&!S.lastB){S.lastB=1;play('whisper',{v:.7,wet:.7,gap:0});play('groan',{v:.8,rate:.5,at:.2,wet:.3,gap:0})}}
{const skip=()=>{if(mode==='play'&&S&&S.down&&S.hor&&S.downT>1)S.downT=99};addEventListener('pointerdown',skip,true);addEventListener('keydown',e=>{if(!e.repeat)skip()},true)}
function gore(z,o){ // dead""")
r("if(S.downT>1.3)S.out=9;const z=S.kl;if(z){z.near=1.35;const h=z.head.getWorldPosition(V()),a=Math.atan2(P.pos.x-h.x,P.pos.z-h.z),e=((a-P.yaw)%6.2832+9.4248)%6.2832-3.1416,k=Math.min(1,dt*7);P.yaw+=e*k;P.pitch+=(Math.atan2(h.y-.04-P.pos.y,Math.max(.3,Math.hypot(h.x-P.pos.x,h.z-P.pos.z)))-P.pitch)*k;z.jo=1}}P.pos.y=P.fy+Math.max(S.hor?1.05:.35,EYE-S.downT*1.6);if(S.downT>2.2)","stepDeath(dt)}P.pos.y=P.fy+Math.max(S.hor?.34:.35,S.hor?EYE-S.downT*S.downT*5:EYE-S.downT*1.6);if(S.downT>(S.hor?FEED.end:2.2))")
r("S.down?Math.min(.5,S.downT*.5):0)","S.down?Math.min(S.hor?.16:.5,S.downT*.5):0)")
r("  if(z.wake>0)return standing(z,dt);","  if(z.feed&&S.down){feeding(z,dt);return true}if(z.wake>0)return standing(z,dt);")
r("function recoil(z,dt){if(z.wake>0||","function recoil(z,dt){if(z.feed&&!z.crawl||z.wake>0||")
r("z.lost=false;z.crawl=0;","z.lost=false;z.feed=null;z.crawl=0;")
r("b.toggle('slowed',S","b.toggle('dying',!!(S.down&&S.hor));b.toggle('slowed',S")
r("#touch [data-k=strike]{right:196px;",".dying #hud,.dying #touch,.dying #toast,.dying .banner{opacity:0!important;transition:opacity .25s}\n#touch [data-k=strike]{right:196px;")
r("window.gravewick={","window.gravewick={FEED,hitPlayer,get wallK(){return wallK},")
# a drop right in front of your eye is a drop, not a boulder
r("O.scale.set(g.s,g.s*(1+Math.min(4,l*.45)),g.s)}O.updateMatrix()","O.scale.set(g.s,g.s*(1+Math.min(4,l*.45)),g.s)}O.scale.multiplyScalar(clamp(g.p.distanceTo(cam.position)*.62,g.meat?.25:.1,1));O.updateMatrix()")
r("const L=zeds.filter(z=>!z.dead&&!z.air&&z.type!=='wraith'),n=L.length;","const L=zeds.filter(z=>!z.dead&&!z.air&&z.type!=='wraith'&&!(z.feed&&S.down)),n=L.length;")
