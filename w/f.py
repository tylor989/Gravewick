# ================= THE ABBEY'S OWN HUNTERS: a gargoyle that flies and a wraith that ignores walls =================
r("const eyeB=new T.IcosahedronGeometry(","""// ---- the Abbey's gargoyle: carved stone, hunched, with bat wings; and the wraith: a hood and a torn shroud ----
const GS=col('#6f6d74'),GS2=col('#8f8c90'),MOSS=col('#56613f');
const ggB=(x,y,z)=>{const X=Math.abs(x),c=mixc(GS,MOSS,sst(.52,.72,vn(x*9+40,y*9+z*7+40)));add(ell(X,y,z,0,1.2,-.02,.27,.3,.23),c);add(ell(X,y,z,.1,1.3,.13,.13,.12,.09),GS2,.04);add(cap(X,y,z,0,1.36,-.04,.25,1.42,-.02,.15,.12),c,.07);add(cap(X,y,z,0,1.42,0,0,1.56,.14,.13,.1),c,.06);add(ell(X,y,z,0,.86,0,.2,.2,.17),c,.09);
  for(let i=0;i<4;i++)add(cap(X,y,z,0,1.12-i*.075,.2-i*.012,.12,1.1-i*.075,.17-i*.012,.026,.02),GS2,.02);add(cap(X,y,z,.09,.8,0,.13,.55,.12,.105,.075),c,.05);for(let i=0;i<6;i++)add(cap(x,y,z,0,1.46-i*.12,-.2+Math.abs(i-2)*.02,0,1.5-i*.12,-.34+Math.abs(i-2)*.03,.032,.004),GS2,.015);
  add(chain(x,y,z,[[0,.8,-.12],[0,.62,-.34],[.04,.5,-.6],[.08,.62,-.8]],.055,.02),c,.04);add(cap(x,y,z,.08,.62,-.8,.1,.78,-.88,.05,.004),GS2,.01)};
const ggH=(x,y,z)=>{const X=Math.abs(x);add(ell(X,y,z,0,.03,0,.135,.13,.15),GS);add(cap(X,y,z,0,-.03,.08,0,-.06,.25,.09,.062),GS,.04);add(cap(X,y,z,0,.085,.13,.12,.12,.07,.035,.025),GS2,.025);cut(sph(X,y,z,.066,.035,.145,.03),PIT,.01);cut(ell(X,y,z,0,-.1,.23,.07,.026,.09),PIT,.01);add(cap(X,y,z,0,-.1,.02,0,-.15,.2,.065,.045),GS,.03);
  for(let i=0;i<4;i++)add(cap(X,y,z,.018+i*.014,-.07,.29-i*.035,.018+i*.014,-.125,.29-i*.035,.011,.002),BONE,.003);add(chain(X,y,z,[[.09,.12,-.02],[.17,.26,-.06],[.2,.4,.0],[.15,.48,.08]],.045,.006),GS2,.015);add(cap(X,y,z,.12,.03,-.04,.3,.12,-.12,.045,.005),GS,.02)};
const ggU=(x,y,z)=>{add(cap(x,y,z,0,0,0,0,-.35,0,.095,.062),GS);add(ell(x,y,z,.01,-.13,.02,.09,.13,.08),GS2,.04);add(cap(x,y,z,0,-.34,-.03,0,-.3,-.16,.04,.004),GS2,.015)};
// one wing, spread to the right; the left one is its mirror
const ggW=(x,y,z)=>{const tip=[[1.62,.5],[1.5,-.25],[1.08,-.55],[.62,-.6],[.14,-.5]],top=x<.62?.02+x*.92:.59-(x-.62)*.09;let low=-9;for(let i=0;i<4;i++){const a=tip[i],b=tip[i+1];if(x<=a[0]&&x>=b[0]){const t=(x-b[0])/(a[0]-b[0]);low=b[1]+(a[1]-b[1])*t+.2*Math.sin(t*3.14)}}
  if(x>1.62||x<.02)low=9;add(Math.max(Math.abs(z+.04)-.026,y-top,low-y,.02-x,x-1.62)*.8,mixc(col('#4a3d42'),GS,.35+.3*vn(x*12+50,y*12+50)),.01);add(cap(x,y,z,0,0,0,.62,.57,0,.075,.05),GS,.03);add(cap(x,y,z,.62,.57,0,.66,.78,.06,.04,.004),BONE,.01);for(const[a,b]of tip.slice(0,4))add(cap(x,y,z,.62,.57,0,a,b,0,.042,.016),GS2,.02)};
const gargG={body:await lod(ggB,[-.44,.38,-.96],[.44,1.72,.42],.0205),head:await lod(ggH,[-.34,-.22,-.22],[.34,.54,.36],.0135),up:await lod(ggU,[-.13,-.45,-.22],[.13,.13,.14],.0145),fore:foreG[1],leg:legG,wing:await lod(ggW,[-.1,-.68,-.13],[1.72,.86,.13],.0195)};
const SHR=col('#8fb8b4'),SHR2=col('#2e4f52');
const wrB=(x,y,z)=>{const a=Math.atan2(x,z),t=clamp((1.55-y)/1.45,0,1),rr=.13+.17*Math.sin(Math.min(1,t*1.7)*1.57)+.07*t+.028*Math.sin(a*7+y*5)*t,hem=.18+.3*vn(a*2.1+20,30)+.16*Math.abs(Math.sin(a*4.5));add(Math.max(Math.abs(Math.hypot(x*.85,z*1.1)-rr)-.026,hem-y,y-1.56)*.7,mixc(SHR,SHR2,sst(.9,.2,y)),.01);add(cap(Math.abs(x),y,z,0,1.5,-.02,.22,1.42,0,.11,.09),SHR,.07);for(let i=0;i<5;i++)add(cap(x,y,z,0,1.3-i*.1,.05,(i%2?1:-1)*.12,1.27-i*.1,.09,.016,.01),BONE,.01)};
const wrH=(x,y,z)=>{const X=Math.abs(x);add(Math.max(ell(X,y,z,0,.05,-.03,.2,.25,.22),z-.13+y*.12)*.9,SHR);add(cap(X,y,z,0,.24,-.06,0,.3,-.26,.07,.01),SHR,.05);cut(ell(X,y,z,0,.02,.1,.135,.18,.16),SHR2,.015);add(ell(X,y,z,0,.02,.02,.085,.12,.08),PIT,.01);add(cap(X,y,z,.1,-.12,-.02,.19,-.28,-.03,.07,.05),SHR,.05)};
const wrU=(x,y,z)=>{const q=Math.hypot(x,z),w=.075-y*.28;add(Math.max(Math.abs(q-w)-.022,y-.02,-.42-y+.09*Math.sin(Math.atan2(x,z)*5))*.75,mixc(SHR,SHR2,sst(-.1,-.4,y)*.7),.01);add(cap(x,y,z,0,0,0,0,-.4,0,.045,.035),BONE,.01)};
const wraithG={body:await lod(wrB,[-.5,.05,-.42],[.5,1.68,.42],.022,hang),head:await lod(wrH,[-.3,-.36,-.32],[.3,.36,.24],.0135),up:await lod(wrU,[-.24,-.56,-.24],[.24,.09,.24],.0165),fore:foreG[0],leg:legG};
const eyeB=new T.IcosahedronGeometry(""")
r("type==='wolf'?wolfG:houndG,m=zedMat()","type==='garg'?gargG:type==='wraith'?wraithG:type==='wolf'?wolfG:houndG,m=zedMat()")
r("  const hd=dog,ex=hd","""  if(type==='garg'){m.color.setRGB(1.5,1.62,1.85);z.body.position.set(0,0,0);z.head.position.set(0,1.62,.24);z.wings=[-1,1].map(a=>{const q=put(G.wing,a*.12,1.38,-.2,z.body);q.scale.x=a;return q})}
  if(type==='wraith'){z.legs.forEach(l=>{l.visible=false});m.transparent=true;m.opacity=.62;m.emissive.setHex(0x1c8f86);m.emissiveIntensity=.55;z.gl=glow(0x5ff0d8,2.6,z.body,.3);z.gl.position.set(0,1.1,0)}
  const hd=dog,ex=hd""")
r("type==='bloat'?1.14:rnd(.94,1.08);","type==='bloat'?1.14:type==='garg'?1.16:type==='wraith'?1.12:rnd(.94,1.08);")
r("caster:.85,bloat:1.9}","caster:.85,bloat:1.9,garg:1.5,wraith:.8}")
r("type==='caster'?2.6:Math.random()","type==='caster'?2.6:type==='garg'?3.4:type==='wraith'?2.2+Math.min(.8,r*.05):Math.random()")
r("lift:0,rise:0,","lift:0,air:0,rise:0,")
r("  if(win){z.state='walk';const s=","  if(type==='garg'||type==='wraith'){z.state='chase';(type==='garg'?perch:haunt)(z)}else if(win){z.state='walk';const s=")
r("spawnZed(k,k==='wolf'?undefined:pickWin())","spawnZed(k,k==='wolf'||k==='garg'||k==='wraith'?undefined:pickWin())")
r("if(mapId&&r>=8&&n>.5&&n<.56","if(!mapId&&r>=5&&n>.3&&n<.32+Math.min(.07,r*.005)&&!below()&&liveOf('garg')<(r<9?1:r<16?2:3))return'garg';if(!mapId&&r>=7&&n>.5&&n<.52+Math.min(.06,r*.004)&&liveOf('wraith')<(r<11?1:2))return'wraith';if(mapId&&r>=8&&n>.5&&n<.56")
# bodies hang differently when flying
r("function spheres(z){const s=z.scale,p=z.g.position,a=z.yaw,out=[];","function spheres(z){const s=z.scale,p=z.g.position,a=z.yaw,out=[];if(z.type==='garg'){const f=z.body.rotation.x,k=Math.sin(f),c=Math.cos(f),at_=(h,q,r,hd)=>{const e=q*c+h*k;out.push([p.x+Math.sin(a)*e*s,p.y+(h*c-q*k)*s,p.z+Math.cos(a)*e*s,r*s,hd])};at_(1.68,.28,.3,1);at_(1.2,0,.5,0);at_(.7,0,.4,0);return out}")
r("  const sp=z.speed*(z.stun>0?0:z.slow>0?","  if(z.type==='wraith')return stepWraith(z,dt);if(z.type==='garg'){if(z.air)return stepGarg(z,dt);foldWings(z,dt);if(!(z.stun>0)&&!below()&&!S.down&&(z.cool-=dt)<0&&!(z.atk>0)){z.air=1;z.cool=rnd(1.6,3);z.gy=z.pos.y;flap(z)}}\n  const sp=z.speed*(z.stun>0?0:z.slow>0?")
r("function wolfMind(z,dt,dx,dz,dist,sp){","""const below=()=>!mapId&&roomOf[I(clamp(at(P.pos.x),0,GW-1),clamp(at(P.pos.z),0,GH-1))]===CRYPT;
const flap=z=>{const[a,v]=place(z.g.position);hiss(260,120,.22,.4*v,.9,a,'lowpass')},screech=z=>{const[a,v]=place(z.g.position);tone(1500,520,.5,.13*v,'sawtooth',a);hiss(2600,900,.45,.3*v,3,a)};
function foldWings(z,dt){z.wings.forEach((w,i)=>{const s=i?1:-1,k=Math.min(1,dt*6);w.rotation.y+=(s*1.15-w.rotation.y)*k;w.rotation.z+=(s*-.35-w.rotation.z)*k})}
// it waits on top of a wall as plain stone, then wakes
function perch(z){const o=[];for(let i=0;i<kind.length;i++){const x=i%GW;if(x>=OX||kind[i]!==WALL||tall[i]<4)continue;const d=Math.hypot(mid(x)-P.pos.x,mid(i/GW|0)-P.pos.z);if(d>7&&d<17&&tall[i]-P.fy<9)o.push(i)}
  const i=o.length?pick(o):-1;if(i<0){const c=openCell();z.pos=V(c.x,groundAt(c.x,c.z)+6,c.z)}else z.pos=V(mid(i%GW),tall[i]+.2,mid(i/GW|0));z.air=2;z.wake=1.8;z.cool=rnd(.6,1.4);z.gy=z.pos.y;z.yaw=Math.atan2(P.pos.x-z.pos.x,P.pos.z-z.pos.z);const[a,v]=place(z.pos);hiss(400,160,.9,.5*v,1,a);tip1('garg','Gargoyles perch on the walls. When one screeches it is about to dive: step aside with a wall behind you and it will hit the stone')}
function crash(z){z.air=0;z.dive=0;z.stun=2.8;z.cool=rnd(.4,1);SND.boom(z.g.position);S.shake=Math.max(S.shake,.2);puff(z.g.position,0xb9b4b8,50,6,.22,.8,8);smoke(z.g.position,5,0x6a666c,1.1,1.2,.5);S.crashes=(S.crashes||0)+1;if(S.crashes>=3)chal('stone');pushOut(z.pos,.45)
  if(solidAt(z.pos.x,z.pos.z)){let b=null,bd=1e9;for(let i=0;i<flow.length;i++)if(flow[i]>=0){const d=Math.hypot(mid(i%GW)-z.pos.x,mid(i/GW|0)-z.pos.z);if(d<bd){bd=d;b=i}}if(b!==null){z.pos.x=mid(b%GW);z.pos.z=mid(b/GW|0)}}z.pos.y=z.gy}
function stepGarg(z,dt){ // z.gy is how high it is; it circles, screeches, then dives in a straight line
  const g=z.g,px=P.pos.x,pz=P.pos.z,dx=px-z.pos.x,dz=pz-z.pos.z,dist=Math.hypot(dx,dz)||.01;let pitch=.35,beat=9,yaw=Math.atan2(dx,dz),spread=1;
  if(z.stun>.9&&z.air===1){z.air=0;z.dive=0;z.pos.y=z.gy;if(solidAt(z.pos.x,z.pos.z))crash(z);return true} // stunned out of the sky
  if(z.air===2){z.wake-=dt;const k=clamp(z.wake/1.8,0,1);pitch=.5;beat=0;spread=1-k;z.fx.hit.value=Math.max(z.fx.hit.value,z.wake<.7?.25*Math.abs(Math.sin(z.wake*22)):0);if(z.wake<.7&&Math.random()<dt*40)puff(V(z.pos.x+rnd(-.5,.5),z.gy+rnd(1.5),z.pos.z+rnd(-.5,.5)),0xa8a4a8,1,1,.12,.7,9);if(z.wake<=0){z.air=1;screech(z)}}
  else if(z.dive>0){z.dive-=dt;const v=(z.slow>0?9:15.5)*dt,q=z.dv,nx=z.pos.x+q.x*v,ny=z.gy+q.y*v,nz=z.pos.z+q.z*v;pitch=1.25;beat=0;spread=.55;yaw=Math.atan2(q.x,q.z);
    if(Math.random()<dt*40)puff(V(z.pos.x,z.gy+1,z.pos.z),0x9a969c,1,.6,.12,.35);
    if(!z.struck&&Math.hypot(px-nx,pz-nz)<1.25&&Math.abs(P.fy-ny)<1.6){z.struck=true;hitPlayer(30,z);P.vx+=q.x*9;P.vz+=q.z*9;z.dive=Math.min(z.dive,.12)}
    if(blocksShot(nx+q.x*.5,ny+.9,nz+q.z*.5)){crash(z);return true}
    z.pos.x=nx;z.pos.z=nz;const f=groundAt(nx,nz)+.15;z.gy=Math.max(f,ny);if(ny<=f&&!z.skim){z.skim=1;z.dv.y=0;z.dv.normalize();z.dive=Math.min(z.dive,.55)}
    if(z.dive<=0){z.dive=0;z.cool=rnd(2.6,4.4)-Math.min(1,S.round*.05)}}
  else if(z.cast>0){z.cast-=dt;pitch=-.25;beat=16;if(z.cast<=0){const t=Math.max(.2,Math.hypot(dist,z.gy-P.fy)/15.5)*.55;z.dv=V(dx+P.vx*t,P.fy+.1-z.gy,dz+P.vz*t).normalize();z.dive=1.6;z.struck=false;z.skim=0;hiss(900,200,.6,.45*place(g.position)[1],1.2,place(g.position)[0])}}
  else if(below()||S.down){ // it cannot fly under the earth, so it lands by the way in and follows on foot
    if(z.lt===undefined||z.lt===null){let b=-1,bv=1e9;for(let i=0;i<flow.length;i++)if(flow[i]>=0&&roomOf[i]!==CRYPT&&kind[i]===FLOOR&&!gx[i]&&!gz[i]){const v=flow[i]*2+Math.hypot(mid(i%GW)-z.pos.x,mid(i/GW|0)-z.pos.z);if(v<bv){bv=v;b=i}}z.lt=b<0?null:b}
    if(z.lt!==null&&z.lt!==undefined){const tx=mid(z.lt%GW)-z.pos.x,tz=mid(z.lt/GW|0)-z.pos.z,l=Math.hypot(tx,tz);yaw=Math.atan2(tx,tz);const h=groundAt(z.pos.x+tx,z.pos.z+tz);if(l>.4){z.pos.x+=tx/l*Math.min(l,7*dt);z.pos.z+=tz/l*Math.min(l,7*dt);z.gy+=clamp(Math.max(h+4,over(z.pos.x,z.pos.z))-z.gy,-5*dt,7*dt)}else{z.gy-=5*dt;if(z.gy<=h+.05){z.air=0;z.pos.y=h;z.lift=0;z.lt=null;z.cool=1;return true}}}}
  else{z.lt=null;z.cool-=dt*(z.slow>0?.4:1);z.orb_=(z.orb_||rnd(6.28))+dt*z.side*.75;const R=z.cool>0?7.5:Math.max(3,7.5+z.cool*1.2),tx=px+Math.sin(z.orb_)*R-z.pos.x,tz=pz+Math.cos(z.orb_)*R-z.pos.z,l=Math.hypot(tx,tz)||1,v=Math.min(l*1.6,(z.slow>0?2.4:6.6)*(z.stun>0?.2:1));z.pos.x+=tx/l*v*dt;z.pos.z+=tz/l*v*dt;
    z.gy+=clamp(Math.max(P.fy+4.6+Math.sin(z.t*1.3)*.5,over(z.pos.x,z.pos.z))-z.gy,-4*dt,8*dt);yaw=dist<9?yaw:Math.atan2(tx,tz);
    if(z.cool<=0&&dist<13){const o=V(z.pos.x,z.gy+1,z.pos.z),q=V(px,P.fy+1,pz).sub(o),d=q.length();if(wallDist(o,q.divideScalar(d),d)>=d-.4&&!zeds.some(k=>k!==z&&!k.dead&&k.type==='garg'&&(k.cast>0||k.dive>0))){z.cast=.85;screech(z)}}}
  z.pos.y=z.gy;z.lift=0;{let e=(yaw-z.yaw+Math.PI*5)%(Math.PI*2)-Math.PI;z.yaw+=e*Math.min(1,dt*(z.dive>0?20:5))}
  g.position.set(z.pos.x,z.gy,z.pos.z);g.rotation.y=z.yaw;z.body.rotation.x+=(pitch-z.body.rotation.x)*Math.min(1,dt*8);z.body.rotation.z=0;z.head.rotation.set(-z.body.rotation.x*.8,0,0);const o0=z.ph;z.ph+=dt*beat;if(beat&&Math.floor(z.ph/6.283)>Math.floor(o0/6.283))flap(z);
  const f=beat?Math.sin(z.ph)*.65:z.dive>0?.35:0;z.wings.forEach((w,i)=>{const s=i?1:-1;w.rotation.y=s*(1.15-1.05*spread);w.rotation.z=s*(f*spread-.35*(1-spread))});
  z.arms.forEach((a,i)=>{a.rotation.set(z.dive>0?-2.4:-.7,0,i?.25:-.25);a.fore.rotation.x=z.dive>0?-.2:-1.1});z.legs.forEach((l,i)=>{const k=Math.sin(z.body.rotation.x);l.rotation.x=.5+z.body.rotation.x*.7+Math.sin(z.t*3+i)*.08;l.position.set(i?.13:-.13,.62*Math.cos(z.body.rotation.x),.62*k)});return true}
const over=(x,z)=>{const i=I(clamp(at(x),0,GW-1),clamp(at(z),0,GH-1));return kind[i]===WALL||kind[i]===DOOR||kind[i]===WIN?tall[i]+.7:groundAt(x,z)+1.2};
// the wraith goes straight for you through stone, earth and floors, and takes mana instead of flesh
function haunt(z){let a=rnd(6.28);const d=rnd(13,18);z.pos=V(P.pos.x+Math.sin(a)*d,P.fy,P.pos.z+Math.cos(a)*d);z.in=1;z.fade=0;const[q,v]=place(z.pos);tone(520,130,1.6,.12*Math.max(.35,v),'sine',q);tone(547,138,1.6,.1*Math.max(.35,v),'sine',q);tip1('wraith','A wraith walks through walls and drinks your mana. Boards will not stop it, so shoot it as it steps out of the stone')}
function stepWraith(z,dt){const t=z.lu=lure&&Math.hypot(lure.x-z.pos.x,lure.z-z.pos.z)<15?lure:null,tx=(t?t.x:P.pos.x)-z.pos.x,tz=(t?t.z:P.pos.z)-z.pos.z,ty=P.fy-z.pos.y,d=Math.hypot(tx,tz)||.01,sp=z.speed*(z.stun>0?0:z.slow>0?.35:1),g=z.g;
  z.fade=Math.min(1,(z.fade||0)+dt*.8);const w=blocksShot(z.pos.x,z.pos.y+1.1,z.pos.z);if(z.in&&!w&&d<12){const p=V(z.pos.x,z.pos.y+1.2,z.pos.z);puff(p,0x8ff5e2,30,3,.18,.8,-1);const[a,v]=place(p);hiss(1800,300,.7,.3*v,2,a)}z.in=w;
  if(d>1.1&&sp){z.pos.x+=tx/d*sp*dt;z.pos.z+=tz/d*sp*dt}z.pos.y+=clamp(ty,-2.4*dt,2.4*dt);
  if(!t&&d<1.35&&Math.abs(ty)<1.3&&!S.down&&!(z.stun>0)&&!(S.safe>S.time)){const p=V(P.pos.x,P.fy+1.2,P.pos.z);hitPlayer(12,z);S.mana=Math.max(0,S.mana-45);puff(p,0x5ff0d8,60,4,.2,.9,-1);SND.no();z.fade=0;const a=Math.atan2(-tx,-tz)+rnd(-.7,.7);z.pos.x=P.pos.x+Math.sin(a)*10;z.pos.z=P.pos.z+Math.cos(a)*10;z.pos.y=P.fy;z.in=blocksShot(z.pos.x,z.pos.y+1.1,z.pos.z)}
  z.m.opacity=.66*z.fade;z.gl.material.opacity=.3*z.fade;const a=Math.atan2(tx,tz),e=(a-z.yaw+Math.PI*5)%(Math.PI*2)-Math.PI;z.yaw+=e*Math.min(1,dt*6);g.position.set(z.pos.x,z.pos.y+.22+Math.sin(z.t*2.1)*.1,z.pos.z);g.rotation.set(0,z.yaw,Math.sin(z.t*1.3)*.06);z.body.rotation.x=.22;z.head.rotation.set(.1+Math.sin(z.t*1.1)*.1,Math.sin(z.t*.7)*.25,0);
  const k=clamp((5-d)/3,0,1);z.arms.forEach((q,i)=>{q.rotation.set(-.5-1.0*k+Math.sin(z.t*1.7+i*2)*.15,0,i?.3-.2*k:-.3+.2*k);q.fore.rotation.x=-.5+.3*k});if(Math.random()<dt*9)puff(V(z.pos.x+rnd(-.3,.3),z.pos.y+rnd(.2,1),z.pos.z+rnd(-.3,.3)),0x5ff0d8,1,.3,.12,.9,-.3);return true}
function wolfMind(z,dt,dx,dz,dist,sp){""")
r("  const act=z.stun>0?null:z.type==='caster'","  const act=z.stun>0?null:z.type==='caster'") if False else None
r("  bomb:{name:'Well Thrown'","  stone:{name:'Stonebreaker',say:'Make three gargoyles crash into the walls in one run in the Abbey',pay:20},\n  bomb:{name:'Well Thrown'")
r("a magic take" if False else "ropeR:0,sarc:0,","ropeR:0,sarc:0,crashes:0,")
r("window.gravewick={","window.gravewick={below,chest,rayZeds,")
r("const L=zeds.filter(z=>!z.dead),n=L.length;","const L=zeds.filter(z=>!z.dead&&!z.air&&z.type!=='wraith'),n=L.length;")
r("lift:0,air:0,rise:0,","lift:0,air:0,dive:0,lt:null,rise:0,")
r("z.dead+=dt;if(z.arm&&z.dead>.7)","z.dead+=dt;if(z.type==='garg'){const h=groundAt(z.pos.x,z.pos.z);z.gv=z.dead<.05?0:(z.gv||0)+20*dt;z.pos.y=Math.max(h,z.pos.y-z.gv*dt)}if(z.arm&&z.dead>.7)")
r("function foldWings(z,dt){","function foldWings(z,dt){z.legs.forEach((l,i)=>l.position.set(i?.095:-.095,.62,0));")
r("const SOLID={zed:[[0,.42]],","const SOLID={zed:[[0,.42]],garg:[[0,.46]],wraith:[[0,.4]],")
r("{startToll();if(flamesUp.length)S.ropeR=S.round}","""{startToll();if(flamesUp.length){S.ropeR=S.round;const p=V(P.pos.x,P.fy+1,P.pos.z);SND.toll();ring(p,0xffd37a,12,.7);ring(p,0xffffff,7,.4);flash(p,0xffd37a,7);puff(p,0xffd37a,90,12,.26,.9,0,2);S.shake=.35; // the great bell throws back whoever is climbing toward you
      for(const z of zeds)if(!z.dead){const x=z.pos.x-p.x,q=z.pos.z-p.z,d=Math.hypot(x,q);if(d<12&&Math.abs(z.pos.y-P.fy)<4){z.stun=Math.max(z.stun,z.big?1.2:3.2);shove(z,V(x,0,q),13)}}}}""")
r("Calls the soul flames now, once each round","Throws back the dead around you and calls the soul flames, once each round")
r("P.fy<-3||w.yard&&yardOpen();","P.fy<-3?Math.random()<.5:w.yard&&yardOpen();")
