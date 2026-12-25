# ================= HORROR: BLOOD AND GCAP. NOTHING HERE RUNS IN SURVIVAL =================
r("Expect jump scares and sudden noises.'","Expect a lot of blood, jump scares and sudden noises.'")
r("const chunkG=new T.IcosahedronGeometry(1,0)","""const uGore={value:0};
const GCAP={spray:isTouch?150:300,ring:isTouch?70:150,old:isTouch?34:52,limbs:isTouch?8:16,meat:isTouch?34:80,lie:isTouch?5:10};
const goreK={},goreG=new T.Group();goreG.visible=false;scene.add(goreG);
{ // three stains, drawn once: a pool, a burst and a smear
  const dot=(g,x,y,r,s=1,a=0)=>{g.beginPath();g.ellipse(x,y,r*s,r,a,0,7);g.fill()},N=192,H=N/2;
  const art={pool(g){for(let i=0;i<34;i++){const a=rnd(6.283),d=Math.sqrt(Math.random())*H*.5;dot(g,H+Math.cos(a)*d,H+Math.sin(a)*d,rnd(H*.14,H*.36))}for(let i=0;i<9;i++){const a=rnd(6.283),d=rnd(H*.7,H*.93);dot(g,H+Math.cos(a)*d,H+Math.sin(a)*d,rnd(1.5,5))}},
    splat(g){for(let i=0;i<9;i++){const a=rnd(6.283),d=rnd(H*.18);dot(g,H+Math.cos(a)*d,H+Math.sin(a)*d,rnd(H*.1,H*.24))}for(let i=0;i<30;i++){const a=rnd(6.283),d=H*rnd(.25,.92),r=rnd(1.2,7)*(1.15-d/H);dot(g,H+Math.cos(a)*d,H+Math.sin(a)*d,r,rnd(1.2,3.6),a);if(i<11){g.lineWidth=rnd(1.5,6);g.lineCap='round';g.beginPath();g.moveTo(H,H);g.lineTo(H+Math.cos(a)*d*.8,H+Math.sin(a)*d*.8);g.stroke()}}},
    smear(g){g.lineCap='round';for(let i=0;i<26;i++){const x=rnd(H*.55,H*1.45),y=rnd(4,N*.3),l=rnd(N*.25,N*.66);g.globalAlpha=rnd(.35,1);g.lineWidth=rnd(1,9);g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+rnd(-7,7),y+l*.5,x+rnd(-5,5),y+l);g.stroke()}g.globalAlpha=1}};
  const pg=new T.PlaneGeometry(1,1);for(const k in art){const n=GCAP.old+GCAP.ring,m=new T.InstancedMesh(pg,new T.MeshPhongMaterial({map:tex(N,N,g=>{g.fillStyle=g.strokeStyle='#fff';art[k](g);const d=g.getImageData(0,0,N,N),A=new Uint8Array(N*N);for(let i=0;i<N*N;i++)A[i]=d.data[i*4+3];for(let y=0,i=0;y<N;y++)for(let x=0;x<N;x++,i++)if(A[i]){let e=0;for(const[a,b]of[[5,0],[-5,0],[0,5],[0,-5]]){const u=x+a,v=y+b;if(u<0||v<0||u>=N||v>=N||A[u+v*N]<90)e++}const f=fbm(x/17,y/17,64,3),k=clamp((e?.84:.7)+(f-.5)*.9,.3,1.1)*215;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=Math.min(255,k);d.data[i*4+3]=A[i]*clamp(.82+(f-.4)*.7,.55,1)}g.putImageData(d,0,0)}),color:0xffffff,specular:0x2a1414,shininess:38,emissive:0x120001,alphaTest:.05,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3}),n);
    m.frustumCulled=false;m.receiveShadow=!isTouch;m.renderOrder=1;const at=[];O.position.set(0,-99,0);O.rotation.set(0,0,0);O.scale.setScalar(.001);O.updateMatrix();for(let i=0;i<n;i++){m.setMatrixAt(i,O.matrix);m.setColorAt(i,C.setHex(0x6a0406));at.push(null)}goreG.add(m);goreK[k]={m,at,i:0,o:0,k:Object.keys(goreK).length}}}
const FRESH=0xc00c0c,DRY=0x7c0808;
function stamp(k,i){const q=goreK[k],s=q.at[i];O.position.set(s.x,s.y,s.z);O.rotation.set(0,0,0);if(s.n)O.rotation.set(0,Math.atan2(s.n[0],s.n[1]),s.a,'YXZ');else O.rotation.set(-Math.PI/2,0,s.a);O.scale.set(s.w*s.g,s.h*s.g,1);O.updateMatrix();O.rotation.order='XYZ';q.m.setMatrixAt(i,O.matrix);q.m.instanceMatrix.needsUpdate=true}
// lay one stain. n is the way a wall faces; without it the stain lies on the floor. grow is how many seconds it takes to spread
function stain(k,x,y,z,w,o={}){
  if(!o.n){let ok=false;for(let t=0;t<4&&!ok;t++){const e=w*.44,g=groundAt(x,z);ok=!solidAt(x,z)&&Math.abs(g-y)<1.2;if(ok)for(const[a,b]of[[e,0],[-e,0],[0,e],[0,-e],[e*.7,e*.7],[-e*.7,e*.7],[e*.7,-e*.7],[-e*.7,-e*.7]])if(solidAt(x+a,z+b)||Math.abs(groundAt(x+a,z+b)-g)>.02){ok=false;break}if(ok)y=g;else w*=.62}if(!ok)return null}
  const q=goreK[k],i=o.old?q.o++%GCAP.old:GCAP.old+q.i++%GCAP.ring,s=q.at[i]={x,y:o.n?y:y+.014+q.k*.003+(i%24)*.0004,z,w,h:w*(o.long||1),a:o.a??rnd(6.283),n:o.n,g:o.grow?.18:1,r:o.grow?.82/o.grow:0};
  q.m.setColorAt(i,C.setHex(o.old?DRY:FRESH).multiplyScalar(rnd(.75,1.2)));q.m.instanceColor.needsUpdate=true;stamp(k,i);return s}
// where a flying drop crosses into a wall: the face it hits, if that face is wide enough to hold the stain
function wallFace(x0,z0,x1,z1,y,e){
  const a=at(x0),b=at(z0),c=at(x1),d=at(z1),W=(u,v)=>u>=0&&v>=0&&u<GW&&v<GH&&kind[I(u,v)]===WALL&&tall[I(u,v)]>y+e;
  if(a!==c&&W(c,b)){const s=c>a?-1:1,x=(c>a?c:a)*CELL;for(const q of[-e,e])if(!W(c,at(z0+q))||kind[I(a,at(z0+q))]!==FLOOR)return null;return{x:x+s*.022,z:z0,n:[s,0]}}
  if(b!==d&&W(a,d)){const s=d>b?-1:1,z=(d>b?d:b)*CELL;for(const q of[-e,e])if(!W(at(x0+q),d)||kind[I(at(x0+q),b)]!==FLOOR)return null;return{x:x0,z:z+s*.022,n:[0,s]}}
  return null}
function wallSplat(p,dx,dz,w,far=3.6){ // throw blood from a body at whatever wall is behind it
  let x=p.x,z=p.z;for(let t=0;t<far;t+=.2){const u=x+dx*.2,v=z+dz*.2;if(solidAt(u,v)){for(const s of[w,w*.55]){const f=wallFace(x,z,u,v,p.y,s*.45);if(f&&p.y-s*.45>groundAt(x,z)){stain('splat',f.x,p.y,f.z,s,{n:f.n});stain('smear',f.x+f.n[0]*.004,p.y-s*.42,f.z+f.n[1]*.004,s*.7,{n:f.n,a:0,long:1.5,grow:5});return true}}return false}x=u;z=v}return false}
/* ---- drops and torn flesh: one draw call ---- */
const bloodM=new T.MeshPhongMaterial({color:0xffffff,specular:0x6a3a3a,shininess:50,emissive:0x240102}),gN=GCAP.spray+GCAP.meat,gobM=new T.InstancedMesh(new T.IcosahedronGeometry(1,isTouch?0:1),bloodM,gN),gobs=[];let gobI=0,meatI=0,gobTop=0;
gobM.frustumCulled=false;goreG.add(gobM);for(let i=0;i<gN;i++){gobs.push({t:0,p:V(),v:V(),s:0,meat:false,rest:false});gobM.setMatrixAt(i,O.matrix);gobM.setColorAt(i,C.setHex(FRESH))}
const _up=V(0,1,0),_gd=V(),_gz=new T.Matrix4().makeScale(0,0,0);
function gob(p,vx,vy,vz,s,meat){const i=meat?GCAP.spray+meatI++%GCAP.meat:gobI++%GCAP.spray,g=gobs[i];g.p.copy(p);g.v.set(vx,vy,vz);g.s=s;g.meat=meat;g.rest=false;g.t=meat?rnd(16,26):2.5;g.a=rnd(6);g.w=rnd(-12,12);gobM.setColorAt(i,C.setHex(meat?pick([0x5a0a0a,0x7c1512,0x3c0506,0x8d4a3c]):0xc40c0c));gobM.instanceColor.needsUpdate=true}
// n drops from p, thrown along d (a flat direction) at speed sp
function spray(p,d,n,sp=4,up=2,size=.022,wide=.55){if(Q===QUALITY.low)n=Math.ceil(n*.6);for(let i=0;i<n;i++){const k=rnd(.25,1.1)*sp;gob(p,d.x*k+rnd(-wide,wide)*sp*.6,up*rnd(.2,1.3)+rnd(-.5,.5),d.z*k+rnd(-wide,wide)*sp*.6,size*rnd(.55,1.5),false)}}
function meat(p,d,n,sp=3.2){for(let i=0;i<n;i++)gob(p,d.x*sp*rnd(.1,1)+rnd(-1.8,1.8),rnd(1.2,4.4),d.z*sp*rnd(.1,1)+rnd(-1.8,1.8),rnd(.03,.075),true)}
function stepGobs(dt){let wet=0;for(let i=0;i<gN;i++){const g=gobs[i];if(g.t<=0){if(g.s){g.s=0;gobM.setMatrixAt(i,_gz)}continue}g.t-=dt;if(g.rest){if(g.t<1.2){O.position.copy(g.p);O.rotation.set(g.a,g.a*2,0);O.scale.set(g.s,g.s*.55,g.s*1.3).multiplyScalar(Math.max(.01,g.t/1.2));O.updateMatrix();gobM.setMatrixAt(i,O.matrix)}continue}
  const x=g.p.x,z=g.p.z;g.v.y-=13*dt;g.p.addScaledVector(g.v,dt);
  if(solidAt(g.p.x,g.p.z)){const w=g.meat?.3:rnd(.1,.3);if(Math.random()<.5){const f=wallFace(x,z,g.p.x,g.p.z,g.p.y,w*.5);if(f)stain('splat',f.x,g.p.y,f.z,w,{n:f.n})}g.p.x=x;g.p.z=z;if(!g.meat){g.t=0;continue}g.v.x*=-.25;g.v.z*=-.25}
  const f=groundAt(g.p.x,g.p.z);if(g.p.y<=f+.012&&g.v.y<0){if(!g.meat){if(Math.random()<.4)stain('splat',g.p.x,f,g.p.z,rnd(.12,.42));g.t=0;continue}
    g.p.y=f+g.s*.4;if(g.v.y<-2.2){g.v.y*=-.22;g.v.x*=.45;g.v.z*=.45;stain('splat',g.p.x,f,g.p.z,rnd(.22,.5));if(wet++<1)play('squelch',{p:g.p,v:.16})}else g.rest=true}
  O.position.copy(g.p);if(g.meat){g.a+=g.w*dt;O.rotation.set(g.a,g.a*2,0);O.scale.set(g.s,g.s*.55,g.s*1.3)}else{const l=g.v.length();O.quaternion.setFromUnitVectors(_up,_gd.copy(g.v).multiplyScalar(1/(l||1)));O.scale.set(g.s,g.s*(1+Math.min(4,l*.45)),g.s)}O.updateMatrix();gobM.setMatrixAt(i,O.matrix)}
  gobM.instanceMatrix.needsUpdate=true}
/* ---- limbs that come off ---- */
const torn=[];let tornI=0;const fleshM=stuff({rough:.25,scale:6,bump:.006,wear:.5});const stubG=(()=>{const g=new T.IcosahedronGeometry(1,2),p=g.attributes.position,c=[];for(let i=0;i<p.count;i++){const k=1+.16*Math.sin(p.getX(i)*9+p.getZ(i)*7)*Math.cos(p.getY(i)*8);p.setXYZ(i,p.getX(i)*k,p.getY(i)*k,p.getZ(i)*k);const w=Math.random()<.12?1:0;c.push(w?.5:.2,w?.3:.008,w?.22:.007)}g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.computeVertexNormals();return g})();
function piece(geo,fore,src,scale){const i=tornI++%GCAP.limbs;let q=torn[i];if(!q){const m=zedMat();m.side=T.DoubleSide;q=torn[i]={g:new T.Group(),m,v:V(),w:V()};q.a=addM(geo,m,q.g,false);q.b=addM(geo,m,q.g,false);q.b.position.y=-.355;q.c=addM(stubG,fleshM,q.g,false);goreG.add(q.g)}
  q.g.visible=true;q.a.geometry=geo;q.b.visible=!!fore;if(fore)q.b.geometry=fore;if(src){q.m.color.copy(src.c0||src.m.color);q.m.fx.hide.value.copy(src.m.fx.hide.value);q.m.fx.seed.value=src.m.fx.seed.value}q.m.fx.wnd.value=.6;q.m.fx.dis.value=0;q.g.scale.setScalar(scale);q.t=26;q.rest=false;q.n=0;q.dr=0;q.head=false;return q}
function stub(z,i,x,y,zz,s){const l=z.stubs??=[];const m=l[i]??=addM(stubG,fleshM,z.body,false);m.visible=true;m.position.set(x,y,zz);m.scale.set(s,s*.8,s)}
function tear(z,what,d,sp=4){ // what: 'head', 'arm0', 'arm1', 'leg0', 'leg1'
  const i=+what.slice(-1),kind_=what.slice(0,3),m=kind_==='hea'?z.head:(kind_==='arm'?z.arms:z.legs)[i];if(!m||!m.visible||z.dog&&kind_!=='hea')return false;
  const p=m.getWorldPosition(V()),q=piece(m.geometry,kind_==='arm'?m.fore.geometry:null,z,z.scale);m.getWorldQuaternion(q.g.quaternion);m.visible=false;q.g.position.copy(p);q.head=kind_==='hea';q.c.position.set(0,q.head?-.1:.02,0);q.c.scale.setScalar(q.head?.062:kind_==='leg'?.07:.058);
  q.v.set(d.x*sp*rnd(.5,1)+rnd(-1.4,1.4),rnd(2.2,4.6),d.z*sp*rnd(.5,1)+rnd(-1.4,1.4));q.w.set(rnd(-11,11),rnd(-6,6),rnd(-11,11));
  if(q.head)stub(z,0,0,z.dog?.92:1.56,z.dog?.5:.02,.085);else if(kind_==='arm')stub(z,1+i,m.position.x*.86,1.45,0,.085);
  play('crack',{p,v:.55,rate:.8,gap:.05});play('squelch',{p,v:.6,gap:.05});spray(p,d,8,3.4,2.4);return true}
function stepTorn(dt){for(const q of torn){if(!q||!(q.t>0))continue;q.t-=dt;if(q.t<=0){q.g.visible=false;continue}if(q.t<1.5)q.m.fx.dis.value=1.12*(1-q.t/1.5);if(q.rest)continue;const g=q.g,p=g.position;q.v.y-=15*dt;const nx=p.x+q.v.x*dt,nz=p.z+q.v.z*dt;if(solidAt(nx,nz)){if(Math.hypot(q.v.x,q.v.z)>2){play('squelch',{p,v:.4});wallSplat(p,q.v.x/9,q.v.z/9,.5,1)}q.v.x*=-.25;q.v.z*=-.25}else{p.x=nx;p.z=nz}p.y+=q.v.y*dt;
  g.rotateX(q.w.x*dt);g.rotateZ(q.w.z*dt);if((q.dr-=dt)<0){q.dr=.05;spray(p,_gd.set(0,0,0),1,1.4,.3)}
  const f=groundAt(p.x,p.z)+(q.head?.12:.075);if(p.y<f&&q.v.y<0){p.y=f;stain('splat',p.x,f,p.z,rnd(.4,.7));if(q.n++<2&&q.v.y<-2){play('thud',{p,v:.35,rate:1.4});q.v.y*=-.3;q.v.x*=.5;q.v.z*=.5;q.w.multiplyScalar(.45)}else{q.rest=true;g.rotation.set(q.head?rnd(-1,1):Math.PI/2+rnd(-.1,.1),0,q.head?rnd(-1.4,1.4):rnd(6.28),'YXZ');if(!q.head){g.rotation.order='YXZ';g.rotation.set(Math.PI/2+rnd(-.08,.08),rnd(6.28),0)}stain('pool',p.x,f,p.z,rnd(.45,.8),{grow:4})}}}}
/* ---- what a hit and a kill do ---- */
const dryOne=z=>z.type==='garg'||z.type==='wraith',awayFrom=(z,p)=>{const x=z.pos.x-p.x,y=z.pos.z-p.z,l=Math.hypot(x,y)||1;return{x:x/l,z:y/l}};
function bleed(z,dmg,o){ // still standing
  if(dryOne(z)||z.frz>0||S.time-(z.bl??-9)<.09)return;z.bl=S.time;const k=clamp(dmg/z.max,0,1),c=chest(z),d=awayFrom(z,P.pos);if(o.head)c.y+=.6*z.scale;spray(c,d,2+Math.round(k*12),2.5+k*3,1.6);if(k>.2){spray(c,{x:-d.x,z:-d.z},3,2,1.5);if(Math.random()<.5)stain('splat',z.pos.x+rnd(-.4,.4),z.pos.y,z.pos.z+rnd(-.4,.4),rnd(.4,.8));if(Math.random()<.4)wallSplat(c,d.x,d.z,rnd(.5,.9))}
  if(z.type==='zed'&&z.hp>0&&z.hp<z.max*.5&&dmg>z.max*.12&&!z.lost&&Math.random()<.4){z.lost=true;const i=Math.random()*2|0;if(tear(z,'arm'+i,d,3.4))S.spurts.push({z,x:z.arms[i].position.x*.95,y:1.45,t:1.6,n:0})}}
function gore(z,o){ // dead
  if(dryOne(z)||z.type==='boss')return;const h=z.how,c=chest(z),d=awayFrom(z,byP||P.pos),big=z.big||z.type==='bloat';z.lie=undefined;
  if(h==='shatter'){meat(c,d,6,2);spray(c,d,8,3,2.4);stain('splat',z.pos.x,z.pos.y,z.pos.z,1.2);return}
  if(h==='ash'){spray(c,d,5,2,1.5);stain('pool',z.pos.x,z.pos.y,z.pos.z,.9,{grow:1.5});return}
  if(h==='crush'){meat(c,{x:0,z:0},12);spray(c,{x:0,z:0},34,6,3.5,.026,1);stain('splat',z.pos.x,z.pos.y,z.pos.z,2.1);play('gib',{p:c,v:.9});return}
  if(h==='sink'||h==='soul'){spray(c,d,10,2.4,2);stain('pool',z.pos.x,z.pos.y,z.pos.z,1.1,{grow:1.2});return}
  spray(c,d,big?30:16,4.6,2.6);wallSplat(c,d.x,d.z,rnd(1.3,2));
  if(o.head&&!z.big){const p=z.head.getWorldPosition(V());if(Math.random()<.3)tear(z,'head',d,3);else{z.head.visible=false;stub(z,0,0,z.dog?.92:1.56,z.dog?.5:.02,.085);meat(p,d,7);spray(p,d,22,4.4,3.4,.024,.8);play('gib',{p,v:.8,rate:1.15});play('crack',{p,v:.6,rate:.7});wallSplat(p,d.x,d.z,1.3)}S.spurts.push({z,x:0,y:z.dog?.92:1.62,t:1.5,n:0,up:1})}
  if(h==='fling'&&!z.dog&&!z.big){const l=['arm0','arm1','leg0','leg1','head'].sort(()=>Math.random()-.5).slice(0,o.melee?1:pick([2,2,3]));for(const w of l)tear(z,w,d,o.melee?4:6);meat(c,d,o.melee?3:8,5);spray(c,d,16,6,3.4);play('gib',{p:c,v:.75})}
  else if(o.melee)meat(c,d,3);
  if(big&&!z.big){meat(c,d,10,4);stain('splat',z.pos.x,z.pos.y,z.pos.z,2.2)}
  S.pools.push({z,t:h==='fling'?.95:.55,w:rnd(1.6,2.3)*(z.big?1.5:z.dog?.8:1)})}
// bodies lie where they fall, and only so many at once
const LIES={'':.58,fling:.74,jolt:.92,fold:.67};
function lying(z,dt){
  if(!S.hor||z.big||dryOne(z)||z.dead<(LIES[z.how||'']??1e9))return false;
  if(z.lie===undefined){z.lie=rnd(9,14);const l=zeds.filter(q=>q.dead&&q.lie>0);if(l.length>GCAP.lie)l[0].lie=0}
  return(z.lie-=dt)>0}
function bled(d,all){ // your own
  S.gore=Math.min(1,(S.gore||0)+d*.012);const f=fwd(),p=V(P.pos.x,P.pos.y-.35,P.pos.z).addScaledVector(f,.35);spray(p,{x:f.x,z:f.z},all?40:7,all?3:1.8,all?3.4:.9,.016,.8);stain('splat',P.pos.x+rnd(-.5,.5),P.fy,P.pos.z+rnd(-.5,.5),all?1.8:rnd(.4,.8));if(all)stain('pool',P.pos.x,P.fy,P.pos.z,1.9,{grow:2.4})}
function stepGore(dt){
  for(const s of S.spurts){s.t-=dt;if((s.n-=dt)<0&&s.z.g.visible){s.n=.055;const p=s.z.body.localToWorld(V(s.x,s.y,.02)),k=.55+.45*Math.sin(s.t*15);spray(p,_gd.set(rnd(-1,1),0,rnd(-1,1)),3,.9*k,s.up?3.6*k:1.2,.019,.4)}}
  S.spurts=S.spurts.filter(s=>s.t>0);
  for(const q of S.pools){q.t-=dt;if(q.t<=0&&q.z.dead){const z=q.z,a=z.yaw,s=(z.how===''||!z.how)?(z.fall||-1):z.how==='fling'?-1:1,l=z.dog?0:.95*z.scale;stain('pool',z.pos.x+Math.sin(a)*l*s,z.pos.y,z.pos.z+Math.cos(a)*l*s,q.w,{grow:4});if(Math.random()<.5)play('drip',{p:z.pos,v:.3,at:.8})}}
  S.pools=S.pools.filter(q=>q.t>0);
  for(const k in goreK){const l=goreK[k].at;for(let i=0;i<l.length;i++){const s=l[i];if(s&&s.r&&s.g<1){s.g=Math.min(1,s.g+s.r*dt*(1.6-s.g));stamp(k,i)}}}
  stepGobs(dt);stepTorn(dt);
  let near=0;for(const z of zeds)if(z.dead&&z.dead<.1&&!dryOne(z)&&z.pos.distanceTo(P.pos)<3.4)near=1;S.gore=clamp((S.gore||0)+(near?dt*2.2:-dt*.012),0,1);uGore.value=S.gore}
function cleanGore(){ // nothing left from the last run
  for(const k in goreK){const q=goreK[k];q.i=q.o=0;for(let i=0;i<q.at.length;i++){q.at[i]=null;q.m.setMatrixAt(i,_gz)}q.m.instanceMatrix.needsUpdate=true}
  gobs.forEach((g,i)=>{g.t=0;g.s=0;gobM.setMatrixAt(i,_gz)});gobM.instanceMatrix.needsUpdate=true;torn.forEach(q=>{q.t=0;q.g.visible=false});uGore.value=0}
// someone was here before you
function dressGore(){
  const c=[],w=[];for(let i=0;i<GW*GH;i++)if(mapAt(i%GW)===mapId&&roomOf[i]>=0&&kind[i]===FLOOR){c.push(i);for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]])if(kind[i+a+b*GW]===WALL)w.push([i,a,b])}
  const X=i=>mid(i%GW),Z=i=>mid(i/GW|0),st=M().start;
  for(let n=0,t=0;n<GCAP.old*.8&&t<500;t++){const i=t<30?c.filter(q=>Math.hypot(X(q)-st[0],Z(q)-st[1])<9)[Math.random()*99|0]??pick(c):pick(c);if(stain('pool',X(i)+rnd(-.6,.6),fh[i],Z(i)+rnd(-.6,.6),rnd(1,2.3),{old:true})){n++;stain('splat',X(i)+rnd(-1,1),fh[i],Z(i)+rnd(-1,1),rnd(.8,1.7),{old:true})}}
  for(let n=0,t=0;n<9&&t<90;t++){const i=pick(c),a=rnd(6.283);let k=0;for(let s=0;s<5;s++)if(stain('smear',X(i)-Math.sin(a)*s*.85,fh[i],Z(i)-Math.cos(a)*s*.85,rnd(.75,.95),{old:true,a:a,long:1.45}))k++;if(k>1)n++}
  for(let n=0,t=0;n<GCAP.old*.4&&t<300;t++){const[i,a,b]=pick(w),y=fh[i]+rnd(1,1.9),e=rnd(1.1,1.9),x=X(i)+(a?0:rnd(-.7,.7)),z=Z(i)+(b?0:rnd(-.7,.7)),f=wallFace(x,z,x+a*1.2,z+b*1.2,y,e*.45);if(!f)continue;n++;stain('splat',f.x,y,f.z,e,{n:f.n,old:true});stain('smear',f.x+f.n[0]*.004,y-e*.42,f.z+f.n[1]*.004,e*.7,{n:f.n,a:0,long:1.6,old:true})}
  const G=mapId?wGeo:zGeo;for(let n=0,t=0;n<Math.min(5,GCAP.limbs-3)&&t<60;t++){const i=pick(c),x=X(i)+rnd(-.6,.6),z=Z(i)+rnd(-.6,.6);if(Math.hypot(x-st[0],z-st[1])>16&&n<2)continue;if(!stain('pool',x,fh[i],z,rnd(.7,1.1),{old:true}))continue;const g=pick(G),arm=Math.random()<.6,q=piece(arm?g.up[1]:g.leg[1],arm?g.fore[1]:null,null,1);q.m.color.setRGB(.7,.62,.6);q.g.position.set(x,fh[i]+.075,z);q.g.rotation.order='YXZ';q.g.rotation.set(Math.PI/2,rnd(6.28),0);q.c.position.set(0,.02,0);q.c.scale.setScalar(.06);q.t=1e9;q.rest=true;n++}}
const chunkG=new T.IcosahedronGeometry(1,0)""")
# hooks
r("z.hp-=dmg;z.fx.hit.value=1;reel(z,dmg);","z.hp-=dmg;z.fx.hit.value=S.hor?.3:1;reel(z,dmg);if(S.hor)bleed(z,dmg,o);")
r("z.fx.wnd.value=clamp(1-z.hp/z.max,0,1);if(dmg","z.fx.wnd.value=S.hor?Math.min(.62,(z.wn0||0)+.45*clamp(1-z.hp/z.max,0,1)):clamp(1-z.hp/z.max,0,1);if(dmg")
r("fell(z,o);gift(z,o);","fell(z,o);if(S.hor)gore(z,o);gift(z,o);")
r("puff(c,z.dog?0x7fe6ff:mapId?0x8fc8ff:0xff6a3a,o.head?30:18,3.5,.12,.7,6,1.5);","if(!S.hor||dryOne(z))puff(c,z.dog?0x7fe6ff:mapId?0x8fc8ff:0xff6a3a,o.head?30:18,3.5,.12,.7,6,1.5);")
r("if(z.dead){z.dead+=dt;","if(z.dead){if(!lying(z,dt))z.dead+=dt;")
r("if(t>.5&&(!h||","if(t>.5&&!S.hor&&(!h||")
r("z.head.visible=true;z.jo=0;","z.head.visible=true;if(!z.dog&&type!=='wraith')for(const m of[...z.arms,...z.legs])m.visible=true;if(z.stubs)for(const m of z.stubs)if(m)m.visible=false;z.lost=false;z.lie=undefined;z.wn0=S.hor&&!dryOne(z)&&type!=='boss'?z.fx.wnd.value=rnd(.12,.42):0;z.jo=0;")
r("return;S.hp-=S.hor?d*1.3:d;S.bareRound=false;","return;S.hp-=S.hor?d*1.3:d;if(S.hor)bled(d);S.bareRound=false;")
r("S.hp=0;S.down=true;S.downT=0;if(S.hor){","S.hp=0;S.down=true;S.downT=0;if(S.hor){bled(60,true);play('gib',{v:.9,rate:.8});")
r("stepRifts(dt);stepFx(dt);separate(dt);","stepRifts(dt);stepFx(dt);if(S.hor)stepGore(dt);separate(dt);")
r("function wipe(){layGhost();","function wipe(){layGhost();cleanGore();goreG.visible=false;")
r("S.dr=rnd(24,34);if(!run)banner(","S.dr=rnd(24,34);S.spurts=[];S.pools=[];S.gore=0;goreG.visible=S.hor;if(S.hor)dressGore();if(!run)banner(")
# blood on your hand and staff
r("vmM=stuff({def:'SCULPT',scale:5.5,bump:.0022,wear:.4,vary:.3,rough:.62})","vmM=stuff({def:'SCULPT GOREY',fx:{gr:uGore},scale:5.5,bump:.0022,wear:.4,vary:.3,rough:.62})")
r("const rodM=stuff({def:'SCULPT',scale:5.5,","const rodM=stuff({def:'SCULPT GOREY',fx:{gr:uGore},scale:5.5,")
r("varying float vMet;varying vec3 vWp;\n#endif\n#ifdef ZED\nuniform float dis","varying float vMet;varying vec3 vWp;\n#endif\n#ifdef GOREY\nuniform float gr;float gW;\n#endif\n#ifdef ZED\nuniform float dis")
r("diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);\n#else","diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);\n#ifdef GOREY\ngW=gr>.01?smoothstep(.86-gr*.46,.9-gr*.46,texture2D(dt,vec2(vOP.x+vOP.z*.8,vOP.y+vOP.z*.5)*2.6).b+.2*dq.r):0.;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.2,.008,.007)*(.5+dq.r),gW*.92);\n#endif\n#else")
r("roughnessFactor=mix(roughnessFactor,.28+dq.r*.3,vMet);\n#endif'","roughnessFactor=mix(roughnessFactor,.28+dq.r*.3,vMet);\n#endif\\n#ifdef GOREY\\nroughnessFactor=mix(roughnessFactor,.18,gW);\\n#endif'") if False else None
r("window.gravewick={","window.gravewick={GCAP,goreK,gobs,torn,stain,uGore,dryOne,")
r("z.ddt=dt;return dying(z)}","z.ddt=dt;const still=dying(z);if(z.lie>0)z.fx.dis.value=0;return still}")
