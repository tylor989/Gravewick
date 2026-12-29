# ================= WEIGHT =================
# the staff and hand used to share one small kick. now they have mass: they trail your turn, tuck in when you run, sink when you land, and every kind of spell is thrown its own way
r("addM(sculpt(handF,[-.24,-.32,-.17],[.13,.11,.5],.0064*k),vmM,hand,false);","""{const hm=stuff({def:'SCULPT GOREY',fx:{gr:uGore},scale:5.5,bump:.0022,wear:.4,vary:.3,rough:.62});hm.side=T.DoubleSide;hm.morphTargets=hm.morphNormals=true;const g=sculpt(handF,[-.24,-.32,-.17],[.13,.11,.5],.0064*k),A=g.attributes.position,N=g.attributes.normal,nk=N.array instanceof Int8Array?127:N.array instanceof Int16Array?32767:1;
    // two shapes for the fingers: closed round something, and fanned open. each knuckle turns what lies beyond it
    const bend=(k1,k2,th)=>{const dp=new Float32Array(A.count*3),dn=new Float32Array(A.count*3),X=V(1,0,0),o=V(),n=V();for(let i=0;i<A.count;i++){const x=A.getX(i),y=A.getY(i),z=A.getZ(i);o.set(x,y,z);n.set(N.getX(i)/nk,N.getY(i)/nk,N.getZ(i)/nk);
      if(x<-.053&&z<.03&&y>-.03){const w=sst(.028,-.03,z)*th;const c=V(-.034,0,.02);o.sub(c).applyAxisAngle(Y_,-w).add(c);n.applyAxisAngle(Y_,-w);o.y+=.018*w}
      else{const w2=k2*sst(-.082,-.108,z-.35*Math.max(0,y-.02)),w1=k1*sst(-.046,-.064,z),c2=V(0,.022,-.096),c1=V(0,.002,-.054);if(w2){o.sub(c2).applyAxisAngle(X,w2).add(c2);n.applyAxisAngle(X,w2)}if(w1){o.sub(c1).applyAxisAngle(X,w1).add(c1);n.applyAxisAngle(X,w1)}}
      dp.set([o.x-x,o.y-y,o.z-z],i*3);dn.set([n.x-N.getX(i)/nk,n.y-N.getY(i)/nk,n.z-N.getZ(i)/nk],i*3)}return[new T.Float32BufferAttribute(dp,3),new T.Float32BufferAttribute(dn,3)]},Y_=V(0,1,0),[a,b]=bend(1.15,.75,.75),[c,d]=bend(-.42,-.5,-.45);
    g.morphAttributes.position=[a,c];g.morphAttributes.normal=[b,d];g.morphTargetsRelative=true;hand.sk=addM(g,hm,hand,false);hand.sk.morphTargetInfluences=[0,0];hand.sk.frustumCulled=false}
  {const f=hand.flask=new T.Group(),gl=new T.LatheGeometry([[0,0],[.021,.001],[.027,.014],[.025,.034],[.012,.052],[.0085,.062],[.0085,.078],[.0115,.081]].map(a=>new T.Vector2(...a)),18),lq=new T.LatheGeometry([[0,.002],[.019,.003],[.0245,.015],[.0225,.033],[.014,.044],[0,.044]].map(a=>new T.Vector2(...a)),16);f.lq=new T.Mesh(lq,new T.MeshBasicMaterial());f.add(f.lq,new T.Mesh(gl,new T.MeshPhongMaterial({color:0x8fa8a4,specular:0xffffff,shininess:90,transparent:true,opacity:.16,depthWrite:false})));f.position.set(0,.03,-.045);f.scale.setScalar(1.75);f.visible=false;hand.add(f)}
""")
r("function ready(d,left){","""// ---- how they move ----
const VM={sx:0,sy:0,vx:0,vy:0,rz:0,ry:0,run:0,ly:0,lv:0,yaw:0,pitch:0,pv:0,ct:9,ck:'jab',side:1,lt:9,sw:9,dr:9,re:9,fl:0,fv:0,curl:0,open:0,roll:0};
const CASTK={bolt:'jab',hex:'jab',needle:'jab',chain:'jab',ember:'jab',spear:'jab',beam:'flow',barrage:'flow',wyrm:'flow'};
function viewCast(left){if(left){VM.lt=0;return}VM.ck=CASTK[spell().id]||(way()==='both'?'slam':'throw');VM.ct=0;VM.side=-VM.side}
const viewDrink=c=>{VM.dr=0;hand.flask.lq.material.color.set(c);hand.flask.lq.material.color.multiply(C.copy(hand.flask.lq.material.color)).multiplyScalar(.8)},viewReach=()=>{if(VM.re>.3)VM.re=0},viewFlinch=k=>{VM.fv+=(Math.random()<.5?-1:1)*k;VM.lv-=k*.35};
const VE=new T.Euler(),VQ=new T.Quaternion(),bell_=(t,a,b,c)=>t<=0||t>=c?0:t<a?sst(0,a,t):t<b?1:1-sst(b,c,t);
function stepView(dt){const v=VM,q=calm?.25:1;dt=Math.max(dt,.0001);for(const k of['ct','lt','sw','dr','re'])v[k]+=dt;
  // turning: the staff is heavier than the hand, so it lags and swings past
  const wy=clamp((((P.yaw-v.yaw)%6.2832+9.4248)%6.2832-3.1416)/dt,-9,9),wp=clamp((P.pitch-v.pitch)/dt,-6,6);v.yaw=P.yaw;v.pitch=P.pitch;const h=Math.min(dt,.05)/2;
  for(let i=0;i<2;i++){v.vx+=((wy*.0095*q-v.sx)*150-v.vx*15)*h;v.sx+=v.vx*h;v.vy+=((-wp*.0085*q-v.sy)*150-v.vy*15)*h;v.sy+=v.vy*h;v.lv+=(-v.ly*190-v.lv*17)*h;v.ly+=v.lv*h;v.fv+=(-v.fl*210-v.fv*16)*h;v.fl+=v.fv*h}
  if(v.pv<-3&&P.vy===0)v.lv-=Math.min(1.5,-v.pv*.13);v.pv=P.vy;
  const sp=Math.hypot(P.vx,P.vz),c=Math.cos(P.yaw),s=Math.sin(P.yaw),side=(P.vx*c-P.vz*s)/6,on=S.time,g=S.grab||S.down;
  const run=!g&&!casting&&!lefting&&sp>5.35&&v.ct>.35&&v.dr>1.2&&S.melee<.3&&(-P.vx*s-P.vz*c)>3?1:0;v.run+=(run-v.run)*Math.min(1,dt*(run?6:13));v.roll+=(side-v.roll)*Math.min(1,dt*6);
  const R_=v.run*q,b=P.bob||0,br=Math.sin(on*1.35)*.0045*(1-R_);let X=v.sx,Y=v.sy+v.ly*.5+br,Z=0,A=v.sy*1.7+v.ly*.7,B=v.sx*1.5,C=-v.sx*1.3-v.roll*.07+v.fl*.5,hx=v.sx*.7,hy=v.sy*.7+v.ly*.42-br*1.3,hz=0,ha=v.ly*.5,hb=0,hc=-v.sx-v.roll*.05+v.fl*.4,curl=.1+.07*Math.sin(on*.9),open=0;
  X+=R_*(.05+Math.cos(b)*.026);Y+=R_*(-.075+Math.abs(Math.sin(b))*.03);Z+=R_*.05;C-=R_*.42;A-=R_*(.2+Math.sin(b)*.07);hy+=R_*(.015+Math.sin(b)*.05);hz+=R_*Math.cos(b)*.07;hx+=R_*.03;hc+=R_*.35;curl=Math.max(curl,v.run*.95);
  const t=v.ct;if(v.ck==='jab'){const k=Math.exp(-t*11)*(1-Math.exp(-t*110));Z+=.075*k;Y+=.022*k;A+=.3*k;C+=v.side*.075*k;B+=v.side*.05*k}
  else if(v.ck==='throw'){const e=bell_(t,.055,.09,.36),o=bell_(t-.26,.09,.1,.34);A-=.62*e-.13*o;Z-=.11*e;Y-=.055*e-.012*o;X-=.05*e;C+=.14*e;hz+=.05*e;hy-=.03*e;curl=Math.max(curl,.6*e)}
  else if(v.ck==='slam'){const e=bell_(t,.07,.16,.62),o=bell_(t-.5,.12,.14,.45);A-=.52*e-.16*o;Y-=.07*e-.02*o;Z-=.13*e;X-=.06*e;hz-=.17*e;hy+=.07*e-.02*o;hx+=.05*e;ha+=.95*e;open=Math.max(open,e);curl*=1-e}
  else if(casting&&t<.2&&!g){const k=.55+.45*Math.sin(on*38);Z+=.02+.008*k;A+=.05+.022*k;C+=Math.sin(on*31)*.012}
  {const e=bell_(v.lt,.04,.06,.24);hz-=.07*e;ha+=.35*e;open=Math.max(open,e*.8)}
  if(S.hold>.02&&v.ck!=='slam')open=Math.max(open,S.hold*.7);
  if(keys.KeyR&&S.mana<maxMana()&&!g){curl=.35+.3*Math.sin(on*7);hc+=Math.sin(on*3.5)*.12}
  // a new spell: the hand passes over the crystal and the staff dips to meet it
  {const e=bell_(v.sw,.1,.13,.38);Y-=.13*e;A-=.16*e;C+=.2*e;hx+=.4*e;hy+=.015*e;hz-=.03*e;hc-=.5*e;open=Math.max(open,e*.7);staff.gl.scale.multiplyScalar(1+e*1.6);staff.orbit.rotation.y+=e*3}
  {const e=bell_(v.re,.09,.13,.42);hz-=.17*e;hy+=.12*e;hx+=.1*e;ha+=.7*e;open=Math.max(open,e);curl*=1-e}
  // a draught: up from below, tipped back, thrown away
  const d=v.dr,dk=d<1.15&&!g;hand.flask.visible=dk&&d<.98;if(dk){const e=bell_(d,.24,.84,1.12),k=bell_(d-.32,.14,.44,.62);hy-=.2*(1-sst(0,.2,d))*(d<.2?1:0);hx+=.17*e;hy+=.1*e;hz+=.1*e;ha+=.25*e+.75*k;hb+=.95*e;hc+=.12*e;curl=.72;open=0;hand.flask.lq.scale.y=1-.92*sst(.42,.8,d);if(d>.96){hx-=.16*sst(.96,1.05,d);curl=.2}}else hand.flask.lq.scale.y=1;
  if(S.melee>.3)curl=.95;if(S.hp<maxHp()*.35&&!g){const k=.0035*q;hx+=Math.sin(on*43)*k;hy+=Math.sin(on*37+1)*k}
  staff.position.x+=X;staff.position.y+=Y;staff.position.z+=Z;staff.rotation.x+=A;staff.rotation.y+=B;staff.rotation.z+=C;hand.position.x+=hx;hand.position.y+=hy;hand.position.z+=hz;hand.rotation.x+=ha;hand.rotation.y+=hb;hand.rotation.z+=hc;if(hand.flask.visible){hand.updateMatrix();hand.flask.quaternion.setFromEuler(VE.set(.12+1.75*bell_(d-.32,.14,.44,.62),0,-.12)).premultiply(VQ.copy(hand.quaternion).invert())}
  const kc=Math.min(1,dt*20);v.curl+=(curl-v.curl)*kc;v.open+=(open-v.open)*kc;if(hand.sk){hand.sk.morphTargetInfluences[0]=v.curl*(1-v.open);hand.sk.morphTargetInfluences[1]=v.open}
  {const vis=dk?0:1-v.run*.75;hand.sig.visible=!dk;hand.sig.scale.multiplyScalar(vis);hand.gl.scale.multiplyScalar(.3+.7*vis)}
  if(!calm&&!S.down){cam.rotation.z-=v.roll*.011;cam.rotation.z+=v.fl*.09;cam.position.y+=clamp(v.ly*.55,-.16,.03);if(dk)cam.rotation.x+=.05*bell_(d-.32,.14,.44,.62);const z=1-.05*v.run;if(Math.abs(cam.zoom-z)>.0008){cam.zoom=z;cam.updateProjectionMatrix()}}else if(cam.zoom!==1){cam.zoom=1;cam.updateProjectionMatrix()}}
function ready(d,left){""")
r("if(left){S.lcd=r;S.lk=1}else{S.cd=r;S.kick=1;","viewCast(left);if(left){S.lcd=r;S.lk=1}else{S.cd=r;S.kick=1;")
r("vmL.intensity=(1.1+S.kick*2.4)*lit;","vmL.intensity=(1.1+S.kick*2.4)*lit;stepView(dt);")
r("S.kick=1.4;tintStaff();hud()}","VM.sw=0;tintStaff();hud()}")
r("if(u.type==='perk'&&pay(PERKS[u.id].cost)){","if(u.type==='perk'&&pay(PERKS[u.id].cost)){viewDrink(PERKS[u.id].col);")
r("const u=near;if(!u||S.down||S.grab)return;","const u=near;if(!u||S.down||S.grab)return;if(u.type!=='perk')viewReach();")
r("w.fix=0;w.planks++;","w.fix=0;VM.re=0;w.planks++;")
r("S.hurtT=0;S.shake=.35;SND.hurt();","S.hurtT=0;S.shake=.35;viewFlinch(clamp(d*.075,.8,2.6));SND.hurt();")
r("const th=Math.tan(cam.fov*Math.PI/360),r=((P.yaw-beamY)","const th=Math.tan(cam.fov*Math.PI/360)/cam.zoom,r=((P.yaw-beamY)")
r("window.gravewick={","window.gravewick={VM,viewDrink,viewReach,staff,hand,")
# a door you buy is torn apart: it strains against the seal, then the boards go, away from you
r("addM(bake(c),crysM,d.mesh);const l=glow(0x6fc8ff,4.5","d.bits=c;addM(bake(c),crysM,d.mesh);const l=glow(0x6fc8ff,4.5")
r("}else{addM(bake(w),woodM,d.mesh);","}else{d.bits=w;d.iron=g.filter(q=>q[0]===box);addM(bake(w),woodM,d.mesh);")
r("if(!quiet&&d.m){puff(d.pos,0xcdeaff,90,8,.26,1,8,2);smoke(d.pos,6,0xb4c8dc,2,1.2,.5);play('shatter',{v:.7});tone(2400,500,.4,.12,'triangle');SND.boom(d.pos)}else if(!quiet){puff(d.pos,0xff5a45,50,5,.26,.9,3);SND.wood(d.pos);SND.boom(d.pos)}}","""if(!quiet)tearDoor(d)}
function tearDoor(d){const g=new T.Group(),L=[],c=Math.cos(d.az?Math.PI/2:0),s=Math.sin(d.az?Math.PI/2:0),side=((P.pos.x-d.pos.x)*s+(P.pos.z-d.pos.z)*c)>0?-1:1;g.position.copy(d.mesh.position);g.rotation.copy(d.mesh.rotation);
  const add=(q,M)=>{const m=new T.Mesh(bake([[q[0],q[1],0,0,0,0,0,0,q[8]??1,q[9]??q[8]??1,q[10]??q[8]??1]]),M);m.position.set(q[2]||0,q[3]||0,q[4]||0);m.rotation.set(q[5]||0,q[6]||0,q[7]||0);m.castShadow=true;g.add(m);const k=(q[3]||0)/4;L.push({m,p:m.position.clone(),x0:m.rotation.x,z0:m.rotation.z,v:V((q[2]||0)*rnd(.9,1.9)+rnd(-.6,.6),rnd(1.5,4.6)*(d.m?.5:1),side*rnd(2.6,6.2)*(d.m?.7:1)),r:V(rnd(-7,7),rnd(-3,3),rnd(-6,6)),t:.34+(d.m?rnd(.1):Math.abs(q[2]||0)*.05+rnd(.05))-k*.02})};
  for(const q of d.bits)add(q,d.m?crysM:woodM);if(!d.m)for(const q of d.iron)add(q,ironM);
  const sg=d.seals.map(q=>{const m=new T.Mesh(q.geometry,q.material.clone());m.position.copy(q.position);g.add(m);return m});let burst=0;
  if(d.m){play('crack',{p:d.pos,v:.8,rate:.6});tone(300,1500,.32,.08,'triangle')}else{play('creak',{p:d.pos,v:1,rate:.55});play('chains',{p:d.pos,v:.7,rate:1.2});tone(90,420,.32,.1,'sawtooth')}
  fxAdd(g,1.75,(dt,f)=>{const t=1.75-f.t;sg.forEach((m,i)=>{const k=Math.min(1,t/.34);m.rotation.z=(i?-1:1)*k*k*2.6;m.scale.setScalar(1+k*.12+Math.max(0,t-.34)*4);m.material.opacity=t<.34?1:Math.max(0,1-(t-.34)*4.5)});
    if(!burst&&t>=.34){burst=1;const p=V(d.pos.x,d.pos.y+.4,d.pos.z);if(d.m){puff(p,0xcdeaff,90,8,.26,1,8,2);smoke(p,6,0xb4c8dc,2,1.2,.5);play('shatter',{v:.8});tone(2400,500,.4,.12,'triangle')}else{puff(p,0xff5a45,50,6,.26,.9,3);puff(p,0x8a5a3a,50,6,.12,1.1,9);smoke(p,6,0x3a2a24,2.2,1.4,.5);SND.wood(p);play('smash',{p,v:.9,rate:.7})}SND.boom(p);flash(p,d.m?0x8fe0ff:0xff5a45,5);if(!calm){S.shake=Math.max(S.shake,.22);VM.lv-=.5}}
    for(const o of L){const a=t-o.t;if(a<0){const k=Math.min(1,t/.34)**2*.05;o.m.position.set(o.p.x+rnd(-k,k),o.p.y+rnd(-k,k),o.p.z-side*k*1.2+rnd(-k,k));o.m.rotation.z=o.z0+rnd(-k,k)*.5}else{const y=Math.max(.12,o.p.y+o.v.y*a-8.5*a*a),dn=y<=.12;o.m.position.set(o.p.x+o.v.x*a,y,o.p.z+o.v.z*a);if(!dn){o.m.rotation.x=o.x0+o.r.x*a;o.m.rotation.y+=o.r.y*dt;o.m.rotation.z=o.z0+o.r.z*a}o.m.scale.setScalar(clamp((1.35-a)*3,.001,1))}}},()=>{for(const o of L)o.m.geometry.dispose()})}""")
