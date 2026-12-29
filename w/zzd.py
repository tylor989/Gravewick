# ---- THE STORM: in Horror the sky flashes, and for a blink you see everything standing in the room ----
r("function stepDread(dt){",r"""const BOLT={t:9,on:-1,k:0,cd:22,n:0,who:4,rol:0,c:new T.Color(),f:new T.Color(),d:0,near:0,crowd:[],spots:[]};
const upright=(G,reach)=>{const g=poseBody(G,true,reach);g.rotateX(1.5);g.computeBoundingBox();g.translate(0,-g.boundingBox.min.y,0);return g};
function* raiseCrowd(){const m=zedMat();m.fx.wnd.value=.3;for(const[set,l]of[[0,zGeo],[1,wGeo]])for(let i=0;i<2;i++){const G=l[(i*2+1)%l.length],a=upright(G,false);yield;const b=upright(G,true);yield;for(let k=0;k<4;k++){const o=new T.Mesh(a,m);o.a=a;o.b=b;o.set=set;o.visible=false;o.castShadow=k<2;o.receiveShadow=true;scene.add(o);BOLT.crowd.push(o)}}}
function crowdSpots(){const l=[];for(let i=0;i<60&&l.length<8;i++){const a=P.yaw+rnd(-.75,.75),d=rnd(7,14),x=P.pos.x-Math.sin(a)*d,z=P.pos.z-Math.cos(a)*d;if(solidAt(x,z)||solidAt(x+.4,z)||solidAt(x-.4,z)||Math.abs(groundAt(x,z)-P.fy)>.6||!clearLine(P.pos.x,P.pos.z,x,z)||l.some(q=>Math.hypot(q[0]-x,q[1]-z)<1.2)||zeds.some(q=>!q.dead&&Math.hypot(q.pos.x-x,q.pos.z-z)<1.3))continue;l.push([x,z,rnd(-.25,.25),rnd(.94,1.08)])}return l}
function placeCrowd(k){let i=0;for(const o of BOLT.crowd){if(o.set!==(wint()?1:0)){o.visible=false;continue}const q=BOLT.spots[i++];o.visible=!!q&&k>0;if(!o.visible)continue;let x=q[0],z=q[1];if(k>1){const d=Math.hypot(x-P.pos.x,z-P.pos.z),e=Math.max(3.1,d*.5)/d,X=P.pos.x+(x-P.pos.x)*e,Z=P.pos.z+(z-P.pos.z)*e;if(!solidAt(X,Z)){x=X;z=Z}}o.geometry=k>1&&i%3?o.b:o.a;o.position.set(x,groundAt(x,z),z);o.rotation.set(k>1?.12:.05,Math.atan2(P.pos.x-x,P.pos.z-z)+q[2]*(k>1?.3:1),q[2]*.35);o.scale.setScalar(q[3])}}
function strikeSky(who){const b=BOLT;b.on=0;b.n++;b.c.copy(moon.color);b.f.copy(scene.fog.color);b.d=scene.fog.density;b.near=Math.random()<.35?1:0;b.rol=b.near?rnd(.25,.5):rnd(1.1,2.6);b.spots=who?crowdSpots():[];if(b.spots.length<4)b.spots=[];else b.who=b.n+(3+Math.random()*2|0);if(b.near)play('crack',{v:.5,rate:.5,wet:.8,gap:0})}
function stepBolt(dt){const b=BOLT,ok=mode==='play'&&S&&S.hor&&!S.arena&&!S.down&&!pitOn;b.k=0;
  if(!ok){if(b.on>=0)endBolt();return}
  if(b.on<0){if(S.round>0&&S.event!=='still'&&!S.grab&&deep<.1&&(b.cd-=dt)<0){b.cd=rnd(30,58);strikeSky(b.n>=b.who-1&&!S.fin&&zeds.filter(z=>!z.dead&&z.pos.distanceTo(P.pos)<7).length<2)}}
  else{const t=b.on+=dt;if(calm)b.k=.45*Math.sin(clamp(t/.7,0,1)*3.1416);else b.k=t<.1?1:t<.2?.12:t<.52?Math.pow(1-(t-.2)/.32,.6):0;placeCrowd(b.spots.length?calm?(t<.7?1:0):t<.15?1:t<.5?2:0:0);if(t>(calm?.7:.52))endBolt()}
  if(b.rol>0&&(b.rol-=dt)<=0){const v=b.near?1:.6;play('bigboom',{v,rate:b.near?.6:.42,wet:.9,gap:0,vary:0});play('bigboom',{v:v*.6,rate:.3,wet:1,at:.5,gap:0,vary:0});if(b.near&&!calm)S.shake=Math.max(S.shake,.16);if(b.spots.length){play('whisper',{v:.6,rate:.75,wet:.6,at:.2,gap:0});b.spots=[]}}}
function endBolt(){const b=BOLT;b.on=-1;b.k=0;placeCrowd(0);moon.color.copy(b.c);scene.fog.color.copy(b.f);scene.fog.density=b.d}
function lightBolt(){const b=BOLT,k=b.k;if(b.on<0||!k)return;moon.intensity+=(wint()?1.9:2.7)*k;moon.color.copy(b.c).lerp(C.setHex(0xc4dcff),.92);hemi.intensity+=.5*k;dimU[0].setScalar(Math.max(dimU[0].x,.75*k));uDk.value=Math.max(uDk.value,1.9*k);scene.fog.density=b.d*(1-.72*k);scene.fog.color.copy(b.f).lerp(C.setHex(0x2a3946),.8*k)}
function stepDread(dt){""")
r("uDk.value=1-(wint()?.92:.86)*gloom;","uDk.value=1-(wint()?.92:.86)*gloom;stepBolt(dt);")
r("sinkBodies();jailBody();","sinkBodies();jailBody();for(const _ of raiseCrowd());")
r("  moon.target.position.set(c.x,0,c.z);","  lightBolt();moon.target.position.set(c.x,0,c.z);")
r("function wipe(){","function wipe(){if(BOLT.on>=0)endBolt();BOLT.cd=rnd(16,30);BOLT.n=0;BOLT.who=2;BOLT.rol=0;BOLT.spots=[];")
r("window.gravewick={","window.gravewick={BOLT,strikeSky,")
# white, never red: the Abbey's own sky would flash scarlet
r("scene.fog.density=b.d*(1-.72*k);","if(!wint())uWx.value=Math.max(uWx.value,Math.min(1,1.3*k));scene.fog.density=b.d*(1-.72*k);")
