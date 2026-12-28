# ================= THE FIRST ABBOT, AGAIN =================
# an iron halo nailed round his head. it breaks when he is half dead, and so does he
r("z.halo.position.set(0,1.95,-.3);for(const a of z.arms)","""z.halo.position.set(0,1.95,-.33);
    z.ring=[-1,1].map(s=>{const o=[[new T.TorusGeometry(.7,.03,6,20,Math.PI),'#7d6238',0,0,0,0,0,-s*Math.PI/2],[new T.TorusGeometry(.56,.012,5,18,Math.PI),'#4a3a26',0,0,0,0,0,-s*Math.PI/2]];for(let i=0;i<8;i++){const a=(i+.5)/8*Math.PI,l=i%2?.2:.36,x=s*Math.sin(a),y=Math.cos(a);o.push([cyl(.004,.026,l,5),i%2?'#5a4630':'#8d7040',x*(.7+l/2),y*(.7+l/2),0,0,0,-Math.atan2(x,y)],[cyl(.012,.012,.16,4),'#4a3a26',x*.63,y*.63,0,0,0,-Math.atan2(x,y)]);if(!(i%2))o.push([ball,'#cfc3a8',x*.7,y*.7,.03,0,0,0,.055,.065,.05],[ball,'#0c0705',x*.7-.02,y*.7+.005,.075,0,0,0,.014],[ball,'#0c0705',x*.7+.02,y*.7+.005,.075,0,0,0,.014])}
      const m=addM(bake(o),ironM,z.body);m.position.set(0,1.95,-.3);return m});
    {const o=[[ball,'#b81c06',0,0,0,0,0,0,.1,.27,.05],[ball,'#ff5414',0,.02,.03,0,0,0,.045,.16,.035]];for(let i=0;i<5;i++)for(const s of[-1,1])o.push([cyl(.013,.007,.2,5),'#140504',s*.085,.17-i*.085,.045,.25,0,s*(1.05+i*.06)]);z.core=addM(bake(o),new T.MeshBasicMaterial({vertexColors:true}),z.body,false);z.core.position.set(0,1.17,.325);z.coreG=glow(0xff5a14,1.5,z.core,.5)}
    for(const a of z.arms)""")
r("  if(type==='boss'&&!mapId){z.m.color.setRGB(1.5,.62,.45);","  if(type==='boss'&&!mapId){z.gone=0;z.van=0;z.crk=0;z.lit_=0;z.pr0=0;z.m.color.setRGB(1.5,.62,.45);")
r("""function bossMind(z,dt,dx,dz,dist){""","""function abbotLook(z,dt){
  const k=z.rage?1:0,on=z.cast>0?1:0,t=z.t;z.crk+=(k-z.crk)*Math.min(1,dt*3.5);z.lit_+=(on-z.lit_)*Math.min(1,dt*6);const c=z.crk;
  z.ring.forEach((m,i)=>{const s=i?1:-1;m.visible=!(z.dead>.6);m.rotation.set(-.1*c,s*.35*c,-s*(.52*c+.02*Math.sin(t*(3+i))*c));m.position.set(s*.13*c,1.95-(i?.2:.05)*c+.012*Math.sin(t*1.6),-.3)});
  z.halo.visible=!(z.dead>.3);z.halo.material.opacity=(.28+.72*z.lit_)*(1-.55*c)*(1-.45*gloom);z.halo.rotation.z+=dt*(.25+4*z.lit_);z.halo.scale.setScalar(.92+.12*z.lit_);
  const h=c*(.85+.15*Math.sin(t*7));z.core.visible=c>.03&&!(z.dead>.9);z.core.scale.set(Math.max(.01,h*1.12),Math.max(.01,h*1.12),1);z.core.material.color.setScalar(.95+.3*Math.sin(t*7)+z.lit_*.5);z.coreG.material.opacity=c*(.32+.14*Math.sin(t*7))*(1-.4*gloom);
  const kneel=!z.dead&&(z.stag>0||z.cast>0&&z.what==='pray')?1:0;z.kn_=(z.kn_||0)+(kneel-(z.kn_||0))*Math.min(1,dt*5);z.lift=-.95*z.kn_;
  if(c>.5&&!z.dead&&Math.random()<dt*16)puff(V(z.pos.x+rnd(-.4,.4),z.pos.y+rnd(1.6,3.2),z.pos.z+rnd(-.4,.4)),0xff6a20,1,1,.1,1,-1.5)}
// gone, and every light with him. then a bell, somewhere else in the room
function vanish(z,first){z.van++;z.cast=0;z.atk=0;z.stag=z.stun=0;z.gone=first?.05:1.9;const c=chest(z);if(!first){smoke(c,9,0x0c0808,2.6,1.6,.85);puff(c,0xff6a20,50,6,.2,1.1,-1);play('gust',{p:c,v:1,rate:.6,wet:.6});play('whisper',{p:behindAt(P.yaw+Math.PI,.9),v:1.1,at:.7,wet:.5,gap:0});if(S.hor){S.out=1.75;S.outA=false}}
  z.g.visible=false;z.pos.y=-60;z.g.position.y=-60}
function stepGone(z,dt){z.t+=dt;z.stun=Math.max(0,z.stun-dt);if((z.gone-=dt)>0)return true;let s=null;for(let i=0;i<16&&!s;i++){s=spotAt(P.yaw+(i<10?Math.PI*(Math.random()<.5?1:-1)*rnd(.5,1):rnd(-3,3)),6,10,i>7);if(s){const w=flow[I(at(s[0]),at(s[1]))];if(!(w>=0&&w<9))s=null}}const p=s?{x:s[0],z:s[1]}:openCell();
  z.gone=0;z.pos.set(p.x,groundAt(p.x,p.z),p.z);z.g.position.copy(z.pos);z.g.visible=true;z.yaw=Math.atan2(P.pos.x-p.x,P.pos.z-p.z);z.kn_=1;z.what='pray';z.cast=3.1;z.pr0=z.hp;z.direct=false;SND.bell();play('bell',{p:z.pos,v:1.2,rate:.7,wet:.5,gap:0});play('chant',{p:z.pos,v:1.3,rate:.8,wet:.5,gap:0});play('chant',{p:z.pos,v:1.1,rate:.6,at:1.2,wet:.5,gap:0});smoke(V(p.x,z.pos.y+.6,p.z),6,0x0c0808,1.8,1.4,.7);prayMark(z);banner('He is praying','Find him and hit him before he finishes');return true}
function prayMark(z){const T0=z.cast,m=sigil(0xff5a1a,6,null,1.7);m.rotation.x=-Math.PI/2;m.position.set(z.pos.x,z.pos.y+.07,z.pos.z);fxAdd(m,T0,(q,f)=>{m.rotation.z-=q*(1+4*(1-f.t/T0));m.scale.setScalar(.35+.65*(1-f.t/T0));m.material.opacity=z.what==='pray'&&z.cast>0?1:0},()=>m.material.dispose())}
// burnt hands come up out of the floor in a line, and the line follows you
let handM=null;function reachFor(z,turn){if(!handM){handM=zedMat();handM.side=T.DoubleSide;handM.color.setRGB(.5,.16,.1)}
  const g=new T.Group(),H=[];let x=z.pos.x,q=z.pos.z,a=Math.atan2(P.pos.x-x,P.pos.z-q)+turn,step=0,done=false,snd=0;const y=z.pos.y,geo=abbotG.fore,hd=glow(0xff5a1a,1.1,g,.55);x+=Math.sin(a)*1.2;q+=Math.cos(a)*1.2;
  const hand=(X,Z,k)=>{const Y=groundAt(X,Z);const m=new T.Mesh(geo[Math.min(1,geo.length-1)],handM);m.rotation.set(Math.PI+rnd(-.35,.35),rnd(6.28),rnd(-.35,.35));m.scale.setScalar(k);m.userData={y:Y,t:0,k,r:rnd(6)};m.position.set(X,Y-1,Z);m.castShadow=false;g.add(m);H.push(m);puff(V(X,Y+.1,Z),0x5a2a1a,5,2.4,.13,.5,7);puff(V(X,Y+.15,Z),0xff7a2a,3,2.6,.08,.5,5)};
  fxAdd(g,5.2,(dt,f)=>{const t=5.2-f.t;for(const m of H){const u=m.userData;u.t+=dt;const k=u.t<.16?u.t/.16:u.t>.95?Math.max(0,1-(u.t-.95)/.35):1;m.position.y=u.y+(-.62+.95*k)*u.k-.1;m.rotation.y+=Math.sin(u.t*17+u.r)*dt*2.4}
    if(!done&&t<3.3){const dx=P.pos.x-x,dz=P.pos.z-q,d=Math.hypot(dx,dz)||1,w=((Math.atan2(dx,dz)-a)%6.2832+9.4248)%6.2832-3.1416;a+=clamp(w,-.85*dt,.85*dt);const v=(z.rage?6.1:5.3)*dt,X=x+Math.sin(a)*v,Z=q+Math.cos(a)*v;if(solidAt(X,Z,y)||Math.abs(groundAt(X,Z)-groundAt(x,q))>.7)done=true;else{x=X;q=Z}hd.position.set(x,groundAt(x,q)+.3,q);
      if((step+=v)>.62){step=0;hand(x+rnd(-.22,.22),q+rnd(-.22,.22),rnd(.95,1.3))}if((snd-=dt)<0){snd=.17;play('dirt',{p:hd.position,v:.75,rate:rnd(.8,1.1),gap:0});if(Math.random()<.4)play('crack',{p:hd.position,v:.4,rate:.8})}
      if(d<.75&&!S.down&&Math.abs(P.fy-groundAt(x,q))<1.2){done=true;for(let i=0;i<6;i++)hand(P.pos.x+Math.sin(i*1.05)*.75,P.pos.z+Math.cos(i*1.05)*.75,1.35);hitPlayer(30,{pos:V(x,0,q)});S.chill=Math.max(S.chill,1.3);play('squelch',{v:.9,gap:0});play('croak',{v:.8,gap:0})}}
    else hd.visible=false},()=>{})}
// the shockwave is a ring of fire now
function fireRing(x,y,q,Rof){const n=72,pl=new T.PlaneGeometry(1,1),g=new T.InstancedBufferGeometry(),at=new Float32Array(n*4),ti=new Float32Array(n*3);g.index=pl.index;g.attributes.position=pl.attributes.position;g.attributes.uv=pl.attributes.uv;for(let i=0;i<n;i++){ti[i*3]=1;ti[i*3+1]=.3;ti[i*3+2]=.05}const A_=new T.InstancedBufferAttribute(at,4);g.setAttribute('at',A_);g.setAttribute('tint',new T.InstancedBufferAttribute(ti,3));const m=new T.Mesh(g,flameM);m.frustumCulled=false;
  fxAdd(m,1.5,(dt,f)=>{const R=Rof(),k=Math.min(1,f.t*2.2)*Math.min(1,(1.5-f.t)*8);for(let i=0;i<n;i++){const a=i/n*6.2832+(i%2)*.04,X=x+Math.sin(a)*R,Z=q+Math.cos(a)*R,s=(1.05+.4*((i*7)%5)/5)*k,ok=!solidAt(X,Z,y);at[i*4]=X;at[i*4+1]=y+s*.3;at[i*4+2]=Z;at[i*4+3]=ok?s:0}A_.needsUpdate=true},()=>g.dispose())}
function bossMind(z,dt,dx,dz,dist){""")
r("  if(z.type==='boss'){const k=z.stag>0;z.bud=","  if(z.type==='boss'&&z.ring){if(z.gone>0)return stepGone(z,dt);abbotLook(z,dt)}\n  if(z.type==='boss'){const k=z.stag>0;z.bud=")
r("  if(z.dead)return;if(z.fiend)return fiendHurt(z,dmg,o);","  if(z.dead||z.gone>0)return;if(z.fiend)return fiendHurt(z,dmg,o);")
# what he does, and when
r("""  z.cool-=dt;const angry=z.hp<z.max*.5;
  if(z.cast>0){z.cast-=dt;if(z.cast>0)return{mv:0};z.cool=angry?rnd(2.2,3.4):rnd(3.4,5);""","""  z.cool-=dt;const angry=z.hp<z.max*.5;
  if(!z.van){vanish(z,true);return{mv:0}}
  if(angry&&!z.rage){z.rage=true;z.cast=0;z.stun=1.5;z.cool=1.6;S.shake=.4;const c=chest(z);play('shatter',{p:c,v:1.3,rate:.6,gap:0});play('roar',{p:c,v:1.3,rate:.8,wet:.7,gap:0});play('screech',{p:c,v:.9,rate:.6,at:.35,wet:.6,gap:0});puff(c,0xffa040,90,10,.22,1.1,5,2);ring(z.pos,0xff5a1a,9,.8);flash(c,0xff6a20,6);banner('His halo breaks','He is burning from the inside');if(S.hor)spray(c,awayFrom(z,P.pos),40,6,4,.034,.9);return{mv:0}}
  if((z.van<2&&z.hp<z.max*.68||z.van<3&&z.hp<z.max*.3)&&!(z.cast>0)){vanish(z);return{mv:0}}
  if(z.cast>0&&z.what==='pray'&&z.pr0-z.hp>z.max*.022){z.cast=0;z.stag=z.stun=3;z.cool=.8;S.shake=.4;const c=chest(z);play('shatter',{p:c,v:1,rate:.8,gap:0});play('roar',{p:c,v:1,rate:1.15,wet:.5,gap:0});puff(c,0xffc070,70,8,.2,.9,5,2);banner('He falters','Hit him now, he takes far more damage');return{mv:0}}
  if(z.cast>0){z.cast-=dt;if(z.cast>0)return{mv:0};z.cool=angry?rnd(1.9,3):rnd(3,4.4);""")
r("""    if(z.what==='volley'){const n=angry?7:5,o=chest(z);o.x+=dx/dist*1.4;o.z+=dz/dist*1.4;const a=aimAt(o);for(let i=0;i<n;i++)curse(o,a.clone().applyAxisAngle(UP,(i-(n-1)/2)*.2),11,28,0xff8a2a,1.3);SND.fire()}
    if(z.what==='call'){SND.bell();for(let i=0;i<(angry?5:3);i++)spawnZed('zed')}return{mv:0}}""","""    if(z.what==='volley'){const go=(n,h)=>{if(z.dead||z.gone>0)return;const o=chest(z),l=Math.hypot(P.pos.x-o.x,P.pos.z-o.z)||1;o.x+=(P.pos.x-o.x)/l*1.4;o.z+=(P.pos.z-o.z)/l*1.4;const a=aimAt(o);for(let i=0;i<n;i++)curse(o,a.clone().applyAxisAngle(UP,(i-(n-1)/2)*.23),11,28,0xff8a2a,1.15);SND.fire();play('ember',{p:o,v:.8,rate:.7,gap:0})};go(5);if(angry)later(.62,()=>go(4))}
    if(z.what==='reach')for(const a of angry?[-.55,.55]:[0])reachFor(z,a);
    if(z.what==='pray'){SND.bell();play('roar',{p:z.pos,v:1,rate:.6,wet:.7,gap:0});for(let i=0;i<(angry?4:3);i++)spawnZed('zed')}return{mv:0}}""")
r("o=[z.direct&&'volley',dist<16&&'wave',l<9&&'call']","o=[z.direct&&'volley',dist<16&&'wave',Math.abs(P.fy-z.pos.y)<.8&&'reach',l<6&&dist>5&&'pray']")
r("z.what=pick(o);z.cast=z.what==='wave'?1.15:.9;const c=","z.what=pick(o);z.cast=z.what==='pray'?2.9:z.what==='wave'?1.15:.95;z.pr0=z.hp;if(z.what==='pray'){prayMark(z);play('chant',{p:z.pos,v:1.3,rate:.75,wet:.5,gap:0});play('chant',{p:z.pos,v:1.1,rate:.58,at:1.1,wet:.5,gap:0});tip1('pray','When the Abbot kneels to pray, hit him hard to break it');return{mv:0}}const c=")
r("},()=>m.material.dispose());tone(70,210,T0,.35,'sawtooth',place(z.pos)[0]);return{mv:0}}","},()=>m.material.dispose());if(z.what==='wave'){play('roar',{p:z.pos,v:1.05,rate:.72,wet:.6,gap:0});play('gust',{p:z.pos,v:.8,rate:.6,wet:.4})}else if(z.what==='reach'){play('scrape',{p:z.pos,v:1.2,rate:.6,wet:.5,gap:0});play('croak',{p:z.pos,v:1.2,rate:.6,wet:.4,gap:0})}else{play('chant',{p:z.pos,v:1.2,rate:1.1,wet:.5,gap:0});play('ember',{p:z.pos,v:.8,rate:.6})}return{mv:0}}")
r("0x7fe6ff,m=sigil(c,z.what==='wave'?9:5,null,1.6)","0xd02a10,m=sigil(c,z.what==='wave'?9:5,null,1.6)")
r("m.position.set(x,gy+.35,q);let R=1.5,hit=false;","m.position.set(x,gy+.35,q);let R=1.5,hit=false;fireRing(x,gy,q,()=>R);play('bigboom',{p:z.pos,v:.7,rate:.9,gap:0});")
r("m.material.opacity=Math.min(.75,f.t);","m.material.opacity=Math.min(.3,f.t*.4);")
r("wake:'Blink through his shockwaves, or put a pillar between you'","wake:'Hit him while he prays. Blink through his fire, or put a pillar between you'")

# ================= THE WINTER KING, AND WHAT HE THROWS =================
r("const markIce=","iceM.onBeforeCompile=crysM.onBeforeCompile;const markIce=")
r("emissive:0x2a7ac0,emissiveIntensity:.8,roughness:.15,flatShading:true})","emissive:0x2a7ac0,emissiveIntensity:.6,roughness:.15,flatShading:true})")
r("else tone(w==='charge'?60:90,w==='charge'?240:200,T0,.35,'sawtooth',place(z.pos)[0]);","else if(w==='charge'){play('roar',{p:z.pos,v:1.25,rate:.85,wet:.6,gap:0});play('scrape',{p:z.pos,v:.9,rate:.7,wet:.4,gap:0})}else if(w==='cleave'){play('grunt',{p:z.pos,v:1.3,rate:.6,wet:.5,gap:0});play('clang',{p:z.pos,v:.8,rate:.6,wet:.5,at:.15,gap:0})}else{play('roar',{p:z.pos,v:.9,rate:.62,wet:.7,gap:0});play('gust',{p:z.pos,v:1,rate:.7,wet:.4,gap:0})}")
r("window.gravewick={","window.gravewick={reachFor,vanish,")
# whoever a boss called for was lost the moment they came: the list was being rebuilt under them
r("  zeds=zeds.filter(z=>{if(stepZed(z,S.slowT>0?dt*.3:dt)){if(!z.dead)recoil(z,dt);return true}z.g.visible=false;pool[z.pk].push(z);return false});","  {const was=zeds,n=was.length,l=was.filter(z=>{if(stepZed(z,S.slowT>0?dt*.3:dt)){if(!z.dead)recoil(z,dt);return true}z.g.visible=false;pool[z.pk].push(z);return false});if(was===zeds)zeds=l.concat(was.slice(n))}")
# his wolves come now, so there are fewer of them, and falling ice bites a little less
r("for(let i=0;i<2;i++)spawnZed('wolf');return{mv:0}}","spawnZed('wolf');return{mv:0}}")
r("for(let i=0;i<(angry?3:2);i++)spawnZed('wolf')","for(let i=0;i<(angry?2:1);i++)spawnZed('wolf')")
r("y=>iceBurst(x,z,y))","y=>iceBurst(x,z,y,1.6,24))")
r("iceHit(x,y,z,1.5,28)","iceHit(x,y,z,1.4,21)")
r("i<(angry?16:11);i++)","i<(angry?13:9);i++)")
