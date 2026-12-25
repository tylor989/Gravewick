# ================= HORROR: THE OPENING, AND THE HOUNDS =================
# somebody is standing at the far end of the room. the light fails, and it is nearer. it fails again, and it is gone
r("S.gap=9;S.dr=3.2;S.drL='hang'}","S.gap=9;S.dr=3.2;S.drL='hang';if(!run&&(!store.get('met',0)||Math.random()<.45)){S.opn=1.4;S.opk=0;S.dr=15}}")
r("function stepDread(dt){\n","""function stepOpen(dt){ // 1: it stands there. 2: dark, and it moves. 3: dark, and it is gone
  S.blk=Math.max(0,(S.blk||0)-dt);if(S.opk===undefined||S.opk>4||(S.opn-=dt)>0)return;const k=S.opk++;
  if(k===0){let s=null;for(const[lo,A]of[[6.5,[0,.09,.18,-.09,.27]],[4.6,[0,.09,.18,-.09,.27,.35,.42,.5]]])for(const a of A)for(let d=10;d>=lo&&!s;d-=.5){const x=P.pos.x-Math.sin(P.yaw+a)*d,z=P.pos.z-Math.cos(P.yaw+a)*d;if(!solidAt(x,z,P.fy)&&Math.abs(groundAt(x,z)-P.fy)<.7&&clearLine(x,z,P.pos.x,P.pos.z)&&openView(x,z))s=[x,z]}if(!s){S.opk=9;S.dr=1;return}raiseGhost(...s,'figure',12);S.opG=ghost;store.set('met',1);S.hush=8;play('creak',{v:.6,rate:.5,wet:.8});S.opn=2.1;return}
  if(!ghost||ghost!==S.opG||ghost.end){S.opk=9;return}const z=ghost.z,dx=z.pos.x-P.pos.x,dz=z.pos.z-P.pos.z,d=Math.hypot(dx,dz)||1;
  if(k===1){if(!calm)S.blk=.75;play('ember',{v:.35,rate:.7,gap:0});S.opn=.4}
  else if(k===2){for(let q=3.1;q<d;q+=.5){const x=P.pos.x+dx/d*q,y=P.pos.z+dz/d*q;if(!solidAt(x,y,P.fy)&&Math.abs(groundAt(x,y)-P.fy)<.5){z.pos.x=x;z.pos.z=y;z.pos.y=groundAt(x,y);break}}ghost.kind='near';for(let i=0;i<3;i++)play(mapId?'snow':'stone',{p:z.pos,v:.9,rate:1.1,at:i*.09,gap:0});S.opn=1.5}
  else if(k===3){if(!calm)S.blk=.9;play('ember',{v:.35,rate:.7,gap:0});S.opn=.4}
  else{layGhost();play('whisper',{p:behindAt(P.yaw+Math.PI,.7),v:1.2,wet:.4,gap:0});play('heart',{v:.9,wet:0,at:.4,gap:0})}}
function stepDread(dt){
""")
r("stepLamp(dt);if(!S.down){stepTurn(dt)","stepOpen(dt);stepLamp(dt);if(!S.down){stepTurn(dt)")
r("beamF+=(f-beamF)*Math.min(1,dt*30)}else beamF=1;","beamF+=((S.blk>0?0:f)-beamF)*Math.min(1,dt*30)}else beamF=1;")
# hounds go round you where the light ends, and come when you look away
r("z.type==='wolf'?wolfMind(z,dt,dx,dz,dist,sp):null;","z.type==='wolf'?wolfMind(z,dt,dx,dz,dist,sp):S.hor&&z.type==='hound'?houndMind(z,dt,dx,dz,dist,sp):null;")
r("function wolfMind(","""function houndMind(z,dt,dx,dz,dist,sp){
  z.near=1.3;if(z.went||z.lu||S.down||!z.direct||dist>9.5||Math.abs(P.fy-z.pos.y)>1.4)return null;
  if(z.lurk===undefined){z.lurk=rnd(1.6,3.6);z.side=Math.random()<.5?-1:1;play('growl',{p:z.pos,v:.8,rate:.75,wet:.4})}
  const seen=inSight(z.pos.x,z.pos.z);z.lurk-=dt*(seen?1:2.4);if(z.lurk<=0||dist<3.2||z.hp<z.max){z.went=1;z.jo=1;play('growl',{p:z.pos,v:1.1,rate:1.15,gap:0});return null}
  const R=6.4+(z.ph%1)*1.6,q=clamp((dist-R)*.7,-1,1),ux=dx/dist,uz=dz/dist,mx=ux*q-uz*z.side,mz=uz*q+ux*z.side,l=Math.hypot(mx,mz)||1,k=sp*.5,x0=z.pos.x,z0=z.pos.z;
  z.pos.x+=mx/l*k*dt;z.pos.z+=mz/l*k*dt;if(solidAt(z.pos.x+mx/l*.5,z.pos.z+mz/l*.5,z.pos.y)){z.pos.x=x0;z.pos.z=z0;z.side*=-1}return{mv:k}}
function wolfMind(""")
r("z.head.rotation.x=-hit*.6;if(z.type==='wolf')","z.head.rotation.x=-hit*.6;if(S.hor&&z.type==='hound'&&z.atk>0){const q=Math.sin(clamp((.95-z.atk)/.8,0,1)*3.1416);z.lift=Math.max(z.lift,.5*q);z.body.rotation.x-=.38*q;z.head.rotation.x+=.3*q;z.fx.jaw.value=Math.max(z.fx.jaw.value,q)}if(z.type==='wolf')")
r("z.legR=z.armR=z.nt=0;","z.went=0;z.lurk=undefined;z.legR=z.armR=z.nt=0;")
