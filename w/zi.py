# ================= THE ARENA: YOU AND ABADDON, NOTHING ELSE =================
PIT_ART=r"""
/* ============ THE PIT: a round arena over a hole that goes all the way down ============ */
const PX=34,PZ=300,PR=17.5,HOLE=4.1; // it lies far from both maps and uses none of their grid
const PITM={...MAPS[0],name:'The Pit',go:'Go down to him',start:[PX,PZ+13.5],cam:[PX+1.2,2.1,PZ+12.6],boss:'Abaddon',fallen:'He has you now',held:'The pit is quiet',open:'The Pit',fog:0x210a10,dens:.015,moon:0xd8a49a,sky:0x5a4a58,ground:0x2a0c0a,torch:0xff7a36};
let PITG=null,A=null,DV=null,pitRdy=null;const pitT=[],TN=5,TJ=10;
const pillars=[];
const pitD=(x,z)=>Math.hypot(x-PX,z-PZ);
const pitSolid=(x,z)=>{const d=pitD(x,z);if(d>PR||d<HOLE+.3)return true;for(const q of pillars)if(!q.down&&Math.hypot(x-q.x,z-q.z)<q.r)return true;return false};
const pitShot=(x,y,z)=>{const d=pitD(x,z);if(d<HOLE?y<-3:y<.02)return true;if(d>PR+.4&&y<9||d>80||y>60)return true;for(const q of pillars)if(!q.down&&y<q.h&&Math.hypot(x-q.x,z-q.z)<q.r)return true;return false};
function pitPush(p,r){let dx=p.x-PX,dz=p.z-PZ,d=Math.hypot(dx,dz)||.01;if(d<HOLE+.3+r){const k=(HOLE+.3+r)/d;p.x=PX+dx*k;p.z=PZ+dz*k}else if(d>PR-r){const k=(PR-r)/d;p.x=PX+dx*k;p.z=PZ+dz*k}for(const q of pillars)if(!q.down){dx=p.x-q.x;dz=p.z-q.z;d=Math.hypot(dx,dz)||.01;if(d<q.r+r){p.x=q.x+dx/d*(q.r+r);p.z=q.z+dz/d*(q.r+r)}}}
// a horn, a rib, a claw: a tube that tapers along a curve, with rings grown into it
function tusk(pts,r0,r1,hex,o={}){const n=o.n||26,m=o.m||9,cv=new T.CatmullRomCurve3(pts.map(p=>V(...p))),fr=cv.computeFrenetFrames(n,false),P=[],N=[],K=[],ix=[];C.set(hex);const b=[C.r,C.g,C.b];C.set(o.tip||hex);const e=[C.r,C.g,C.b];
  for(let i=0;i<=n;i++){const t=i/n,c=cv.getPoint(t),r=(r0+(r1-r0)*Math.pow(t,o.pow||.85))*(1+(o.ridge||0)*Math.sin(t*(o.rings||34))*(1-t));for(let j=0;j<=m;j++){const a=j/m*6.28318,v=V().addScaledVector(fr.normals[i],Math.cos(a)).addScaledVector(fr.binormals[i],Math.sin(a));P.push(c.x+v.x*r,c.y+v.y*r,c.z+v.z*r);N.push(v.x,v.y,v.z);const k=(.75+.5*vn(i*.7+30,j*1.3+30))*(1+(o.ridge||0)*3*Math.sin(t*(o.rings||34)));for(let q=0;q<3;q++)K.push((b[q]+(e[q]-b[q])*t)*k)}}
  for(let i=0;i<n;i++)for(let j=0;j<m;j++){const a=i*(m+1)+j,c=a+m+1;ix.push(a,a+1,c,c,a+1,c+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('color',new T.Float32BufferAttribute(K,3));g.setIndex(ix);return g.toNonIndexed()}
const joinG=l=>bake(l.map(g=>[g,'#fff'])),keepK=l=>{const g=joinG(l),k=[];for(const q of l)k.push(...q.attributes.color.array);g.setAttribute('color',new T.Float32BufferAttribute(k,3));return g};
const dvS=(x,y,z)=>{const X=Math.abs(x),B=[.42,.34,.25,0];add(ell(X,y,z,0,.05,-.03,.15,.16,.18),B);add(bx(X,y,z,0,-.1,.09,.075,.07,.07,.03),B,.04);cut(ell(X,y,z,.065,.03,.15,.045,.045,.07),[.01,.006,.006,0],.02);cut(ell(X,y,z,0,-.05,.18,.022,.035,.05),[.01,.006,.006,0],.012)};
/* ---- his body, in metres ---- */
const DF=col('#6d1a14',0,1),DD=col('#2c0b0c',0,1),DP=col('#a0534a',0,1),DB=col('#9b8566'),DB2=col('#4c3b2c'),DG=col('#b01208',0,1,1),DK=col('#120405',0,1);
const dRow=(x,y,z,r)=>r*(vn(x*3+40,y*3+z*2+40)-.5);
const dvB=(x,y,z)=>{const X=Math.abs(x),n=dRow(x,y,z,.09),c=mixc(DF,DD,sst(.42,.72,vn(x*1.7+60,y*1.7+z+60)));
  add(ell(X,y,z,0,-.45,0,1.05,.6,.92)+n,c);add(cap(X,y,z,0,-.6,-.08,0,1.1,-.2,.7,.5)+n,c,.25);
  add(ell(X,y,z,0,1.9,-.14,1.12,1.08,.8)+n,c,.2);
  add(cap(X,y,z,.4,2.5,.34,1.2,2.72,.04,.4,.44)+n*.6,c,.12);add(cap(X,y,z,.15,3.1,-.12,1.2,2.86,-.12,.36,.3),c,.15);add(cap(X,y,z,0,2.8,0,0,3.55,.42,.44,.33)+n*.5,c,.15);
  add(ell(X,y,z,1.5,2.62,0,.54,.58,.54)+n*.6,c,.1);add(cap(X,y,z,1,2.3,-.28,.55,.85,-.25,.4,.24)+n,c,.12);
  for(let i=0;i<6;i++)add(cap(X,y,z,.52,2.28-i*.25,.6-i*.035,1.02-i*.05,2.2-i*.25,.12,.07,.055),mixc(DP,DB,.35),.05);
  for(let i=0;i<3;i++)add(ell(X,y,z,.2,.95-i*.32,.4,.19,.14,.14),DP,.08);
  cut(ell(X,y,z,0,1.72,.62,.44,.86,.62),DG,.1);
  for(const s of[-1,1])for(let i=0;i<4;i++)add(cap(x,y,z,s*.42,2.3-i*.33,.5,s*(.16+.09*i),2.12-i*.33,.2,.045,.02),DG,.05); // cords of flesh across the hollow
  for(let i=0;i<8;i++){const Y=3.25-i*.42,Z=-.62-.22*Math.sin(clamp((Y+.2)/3,0,1)*3.14);add(cap(x,y,z,0,Y-.1,Z+.2,0,Y+.28,Z-.5-.12*(i%2),.15,.012),mixc(DB,DB2,i%2*.6),.05)}
  for(let i=0;i<3;i++)add(cap(X,y,z,1.35+i*.2,2.95-i*.12,-.12,1.5+i*.34,3.55-i*.3,-.3-.1*i,.12,.01),DB,.04)};
const dvH=(x,y,z)=>{const X=Math.abs(x),n=dRow(x,y,z,.05),raw=sst(.45,.62,vn(x*3+80,y*3+z*2.4+80)),c=mixc(DB,DF,raw);
  add(ell(X,y,z,0,.36,-.08,.42,.44,.52)+n,c);add(cap(X,y,z,0,.2,.25,0,-.06,.92,.31,.175)+n*.6,c,.12);add(cap(X,y,z,.05,.44,.4,.4,.7,.16,.12,.1),mixc(DB,DD,.4),.06);
  add(cap(X,y,z,.37,.16,.16,.19,-.09,.62,.115,.07),c,.07);add(cap(X,y,z,0,.34,.42,0,.06,.98,.07,.05),DB,.06);
  cut(ell(X,y,z,.215,.36,.43,.145,.115,.22),DK,.04);cut(ell(X,y,z,.075,.0,1.08,.045,.075,.12),DK,.02);cut(ell(X,y,z,0,-.24,.62,.17,.12,.42),DG,.04);
  for(let i=0;i<8;i++){const Z=1-i*.105,w=.055+i*.021,l=i===1?.42:i===3?.27:.17;add(cap(X,y,z,w,-.13,Z,w*1.05,-.13-l,Z+.03,.034,.004),DB,.012)}
  add(cap(X,y,z,.36,.24,-.12,.98,.16,-.34,.13,.015)+Math.abs(z+.12+(X-.36)*.35)*.35,DF,.05);
  for(let i=0;i<5;i++)add(cap(x,y,z,(i-2)*.13,.72,-.02,(i-2)*.19,1.02+.16*(i%2),-.1,.055,.006),DB2,.03)};
const dvJ=(x,y,z)=>{const X=Math.abs(x),n=dRow(x,y,z,.05);add(cap(X,y,z,.33,0,0,.11,-.2,.8,.12,.085)+n,mixc(DB,DF,sst(.4,.6,vn(x*3+20,z*3+20))));add(ell(X,y,z,0,-.22,.82,.15,.1,.13),DB,.06);add(ell(X,y,z,0,-.13,.36,.24,.05,.42),DG,.05);
  for(let i=0;i<8;i++){const Z=.9-i*.1,w=.05+i*.026;add(cap(X,y,z,w,-.13+i*.012,Z,w,.03+(i===0?.16:i%2*.05),Z+.02,.03,.004),DB,.012)}};
const dvU=(x,y,z)=>{const n=dRow(x,y,z,.05),c=mixc(DF,DD,sst(.4,.7,vn(x*2+30,y*2+30)));add(cap(x,y,z,0,.1,0,0,-1.5,0,.33,.22)+n,c);add(ell(x,y,z,.02,-.55,.12,.25,.48,.24),c,.08);add(ell(x,y,z,-.02,-.6,-.14,.22,.42,.2),c,.08);add(cap(x,y,z,0,-1.45,-.1,0,-1.2,-.7,.13,.01),DB,.05);for(let i=0;i<4;i++)add(cap(x,y,z,.02*i,-.1-i*.34,.26,.05,-.35-i*.34,.24,.03,.02),DP,.04)};
const dvF=(x,y,z)=>{const n=dRow(x,y,z,.05),c=mixc(DF,DD,sst(-.4,-2,y));add(cap(x,y,z,0,0,0,0,-1.55,0,.25,.14)+n,c);add(ell(x,y,z,.02,-.45,.05,.24,.45,.22),c,.08);add(ell(x,y,z,0,-1.85,.04,.27,.32,.14),DD,.08);for(let i=0;i<4;i++){const u=(i-1.5)*.155,s=(i-1.5)*.1,l=i===1||i===2?.12:0;add(chain(x,y,z,[[u,-2.02,.04],[u+s*.6,-2.42-l,.2],[u+s,-2.78-l,.12]],.085,.06),DD,.04);add(sph(x,y,z,u+s*.6,-2.42-l,.2,.09),DP,.04);add(chain(x,y,z,[[u+s,-2.74-l,.12],[u+s*1.2,-3.02-l,.0],[u+s*1.25,-3.24-l,-.2]],.06,.012),DB,.02)}
  add(chain(x,y,z,[[-.22,-1.7,.06],[-.46,-1.95,.2],[-.5,-2.2,.18]],.09,.06),DD,.05);add(cap(x,y,z,-.5,-2.18,.18,-.46,-2.5,.02,.055,.008),DB,.02);for(let i=0;i<3;i++)add(cap(x,y,z,.08,-.35-i*.42,-.16,.1,-.2-i*.42,-.52,.075,.008),DB2,.04)};
// one tentacle, carved straight. a shader bends it along ten joints
const TL=5,dvT=(x,y,z)=>{const t=clamp(y/TL,0,1),r=.36*Math.pow(1-t,.8)+.035,X=Math.abs(x),h=hy2(x,z)||.001,b=z/h,c=mixc(mixc(DD,DF,sst(.35,.7,vn(x*2.2+50,y*1.6+50))),DP,sst(.1,.75,b));add(Math.max(h-r*(1+.05*Math.sin(y*11)+.16*(vn(x*4+20,y*3+z*3+20)-.5)),y-TL)*.9,c);
  const s=.125+.12*(1-t),k=Math.round(y/s),cy=k*s;if(cy>.15&&cy<TL-.2){const q=Math.min(r*.33,s*.42),u=r*.42,w=r*.84;add(ell(X,y,z,u,cy,w,q,q,q*.75),DP,.02);cut(ell(X,y,z,u,cy,w+q*.72,q*.6,q*.6,q*.55),DK,.015)}
  const j=Math.round(y/.46),jy=j*.46;if(j>0&&jy<TL-.5)add(cap(x,y,z,0,jy-.04,-r*.75,0,jy+.16,-r*1.72-.04,r*.24,.006),DB,.04)};
const TWIST=`uniform vec3 tJ[10],tF[10];uniform float tR;vec3 twP;mat3 twM;
void tw(vec3 p){float s=clamp(p.y/5.,0.,.9999)*9.,f=fract(s);int i=int(s);vec3 b=tJ[i],c=tJ[i+1],a=i>0?tJ[i-1]:b*2.-c,d=i<8?tJ[i+2]:c*2.-b;vec3 m=(c-a)*.5,n=(d-b)*.5;float g=f*f,h=g*f;
vec3 o=b*(2.*h-3.*g+1.)+m*(h-2.*g+f)+c*(3.*g-2.*h)+n*(h-g);vec3 t=normalize(b*(6.*g-6.*f)+m*(3.*g-4.*f+1.)+c*(6.*f-6.*g)+n*(3.*g-2.*f)+vec3(0.,1e-5,0.));
vec3 N=mix(tF[i],tF[i+1],f);N=normalize(N-t*dot(N,t));vec3 B=cross(t,N);float k=tR*(1.+.07*sin(p.y*5.-uT*6.));twP=o+B*p.x*k+N*p.z*k;twM=mat3(B,t,N);}`;
function patchTent(s){patchStuff.call(this,s);s.uniforms.uT=uT;s.vertexShader=s.vertexShader.replace('void main() {',TWIST+'\nvoid main() {\ntw(position);').replace('#include <morphnormal_vertex>','objectNormal=twM*objectNormal;').replace('#include <morphtarget_vertex>','transformed=twP;')}
const devFx=()=>({hr:{value:0},dis:{value:0},ice:{value:0},hit:{value:0},cold:{value:0},bend:{value:V()},jaw:{value:0},wnd:{value:0},seed:{value:Math.random()},hide:{value:V(1,0,0)}});
const devM=(x={})=>{const m=stuff({def:isTouch?'SCULPT ZED LITE':'SCULPT ZED',fx:{...devFx(),...x},scale:.8,bump:.035,wear:.6,vary:.45,rough:.7});m.side=T.DoubleSide;return m};
let tentG=null;
function makeTent(R=1,par=PITG){const J=Array.from({length:TJ},()=>V()),F=Array.from({length:TJ},()=>V(0,0,1)),u={tJ:{value:J},tF:{value:F},tR:{value:R}},m=devM(u);m.onBeforeCompile=patchTent;const o=new T.Mesh(tentG,m);o.frustumCulled=false;o.receiveShadow=true;o.castShadow=true;par.add(o);
  const d=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking});d.onBeforeCompile=s=>{Object.assign(s.uniforms,u,{uT});s.vertexShader=s.vertexShader.replace('void main() {','uniform float uT;\n'+TWIST+'\nvoid main() {\ntw(position);').replace('#include <morphtarget_vertex>','transformed=twP;')};o.customDepthMaterial=d;return{o,J,F,m,fx:m.fx,u,ph:rnd(9)}}
const _a=V(),_b=V();
function frameT(t,side){ // carry one side of it along the bend, so the suckers do not spin
  const{J,F}=t;let n=_b.copy(side);for(let i=0;i<TJ;i++){_a.subVectors(J[Math.min(TJ-1,i+1)],J[Math.max(0,i-1)]).normalize();n.addScaledVector(_a,-n.dot(_a));if(n.lengthSq()<1e-6)n.set(_a.y,_a.z,_a.x);n.normalize();F[i].copy(n)}}
function curveT(t,K){ // ten joints, evenly along a line of control points
  const n=K.length-1;for(let i=0;i<TJ;i++){const s=i/(TJ-1)*n,k=Math.min(n-1,s|0),f=s-k,a=K[Math.max(0,k-1)],b=K[k],c=K[k+1],d=K[Math.min(n,k+2)],g=f*f,h=g*f;for(const q of['x','y','z'])t.J[i][q]=.5*(2*b[q]+(c[q]-a[q])*f+(2*a[q]-5*b[q]+4*c[q]-d[q])*g+(3*b[q]-a[q]-3*c[q]+d[q])*h)}}
const lavaM=new T.ShaderMaterial({uniforms:{uT,dt:{value:noiseT},k:{value:1}},vertexShader:'varying vec3 w;void main(){w=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 w;uniform float uT,k;uniform sampler2D dt;void main(){float r=length(w.xy);vec2 q=w.xy*.09;float a=texture2D(dt,q+vec2(uT*.013,-uT*.009)).b,b=texture2D(dt,q*2.3-vec2(uT*.021,uT*.017)+a*.3).b;float c=smoothstep(.42,.62,a*.55+b*.5);gl_FragColor=vec4((mix(vec3(2.6,.42,.05),vec3(.09,.008,.004),c)+vec3(1.6,.7,.15)*pow(max(0.,1.-abs(c-.35)*5.),2.))*k,1.);}'});
const breathM=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{uT,dt:{value:noiseT},k:{value:0}},vertexShader:'varying vec2 q;varying vec3 n,e;void main(){q=uv;n=normalize(normalMatrix*normal);vec4 m=modelViewMatrix*vec4(position,1.);e=normalize(-m.xyz);gl_Position=projectionMatrix*m;}',fragmentShader:'varying vec2 q;varying vec3 n,e;uniform float uT,k;uniform sampler2D dt;void main(){float a=texture2D(dt,vec2(q.x*2.,q.y*.9+uT*1.9)).b,b=texture2D(dt,vec2(q.x*4.+a*.4,q.y*2.1+uT*3.1)).b;float f=smoothstep(.44,.72,a*.55+b*.5-.1*q.y);f*=smoothstep(0.,.12,q.y)*(.35+.65*pow(abs(dot(n,e)),1.4));gl_FragColor=vec4(mix(vec3(.75,.07,.008),vec3(1.35,.5,.1),f*f)*f*k*(1.-.45*q.y),1.);}'});
function*pitBuild(){ // drawn the first time you choose the arena, so nobody waits for it who does not want it
  const q=isTouch?1.3:1,cv=function*(fn,lo,hi,st){const g=sculptG(fn,lo,hi,st*q);let r;do{r=g.next();if(!r.done)yield}while(!r.done);return r.value};
  const G=PITG=new T.Group();G.visible=false;scene.add(G);const was=world;world=G;
  tentG=yield*cv(dvT,[-.62,-.1,-.72],[.62,5.12,.56],.046);
  const body=yield*cv(dvB,[-2.25,-1.4,-1.75],[2.25,3.95,1.2],.066),head=yield*cv(dvH,[-1.1,-.7,-.75],[1.1,1.35,1.25],.036),jaw=yield*cv(dvJ,[-.55,-.45,-.2],[.55,.3,1.15],.034),up=yield*cv(dvU,[-.45,-1.75,-.8],[.45,.5,.5],.046),fore=yield*cv(dvF,[-.75,-3.5,-.65],[.75,.35,.5],.042);
  /* the place */
  const fl=new T.RingGeometry(HOLE,PR+1.4,72,8);fl.rotateX(-Math.PI/2);{const p=fl.attributes.position;for(let i=0;i<p.count;i++){const d=Math.hypot(p.getX(i),p.getZ(i));if(d<HOLE+.1){const a=Math.atan2(p.getZ(i),p.getX(i)),k=1+.05*Math.sin(a*7)+.04*Math.sin(a*13+1);p.setX(i,p.getX(i)*k);p.setZ(i,p.getZ(i)*k)}}}
  const fM=worldM(floorT,1);fM.color.setRGB(.5,.42,.42);const floor=new T.Mesh(fl,fM);floor.position.set(PX,0,PZ);floor.receiveShadow=true;G.add(floor);
  const wM=worldM(wallT);wM.color.setRGB(.55,.48,.5);{const l=[];for(let i=0;i<30;i++){const a=i/30*6.28318;l.push([PX+Math.sin(a)*(PR+1),3.6,PZ+Math.cos(a)*(PR+1),0,a,0,4.1,7.2+(i%3)*.5,1.2])}inst(box,wM,l)}yield;
  const inner=new T.Mesh(new T.CylinderGeometry(HOLE+.12,HOLE-.5,7,40,6,true),wM);inner.material=worldM(wallT);inner.material.side=T.BackSide;inner.material.color.setRGB(.5,.2,.16);inner.position.set(PX,-3.52,PZ);G.add(inner);
  const lava=new T.Mesh(new T.CircleGeometry(HOLE,40),lavaM);lava.rotation.x=-Math.PI/2;lava.position.set(PX,-2.6,PZ);G.add(lava);
  {const l=[];for(let i=0;i<34;i++){const a=i/34*6.283+rnd(-.06,.06),r=HOLE+rnd(.15,.5);l.push([PX+Math.sin(a)*r,rnd(-.05,.09),PZ+Math.cos(a)*r,rnd(-.25,.25),a+rnd(-.4,.4),rnd(-.2,.2),rnd(.5,.95),rnd(.22,.5),rnd(.4,.8)])}inst(box,wM,l)}
  // ribs of something larger than he is, leaning in over the wall
  const ribs=[];for(let i=0;i<13;i++){const a=(i+.5)/13*6.283,s=Math.sin(a),c=Math.cos(a),R=PR+.6,w=rnd(-.03,.03),H=rnd(8.5,10.5);ribs.push(tusk([[PX+s*(R+.7),-.5,PZ+c*(R+.7)],[PX+s*(R+.9),H*.35,PZ+c*(R+.9)],[PX+Math.sin(a+w)*(R-.6),H*.72,PZ+Math.cos(a+w)*(R-.6)],[PX+Math.sin(a+w*2)*(R-4),H,PZ+Math.cos(a+w*2)*(R-4)]],.62,.05,'#8a7258',{ridge:.05,rings:22,tip:'#4a3528',n:22,m:10}))}
  addM(keepK(ribs),mat,G);yield;
  {const l=[],h=yield*cv(dvS,[-.2,-.22,-.24],[.2,.24,.26],.05),pm=stuff({scale:2,bump:.012,wear:.8,def:'SCULPT'});for(let i=0;i<(isTouch?90:170);i++){const a=rnd(6.283),r=PR-rnd(0,1)*rnd(0,1)*1.6+.25;l.push([PX+Math.sin(a)*r,.12+Math.max(0,r-PR+.7)*rnd(.1,.7),PZ+Math.cos(a)*r,rnd(-.7,.5),a+3.14+rnd(-1.4,1.4),rnd(-.7,.7),rnd(.95,1.25)])}for(const k of l)k[9]=C.setRGB(.75,.62,.5).clone();inst(h,pm,l,false)}
  {const l=[];for(let i=0;i<16;i++){const a=rnd(6.283),r=rnd(2,PR-1),H=13;for(let j=0;j<14;j++)l.push([PX+Math.sin(a)*r,H-j*.36,PZ+Math.cos(a)*r,0,j%2*1.57,0,1])}inst(new T.TorusGeometry(.13,.034,5,9).scale(.7,1.5,1),ironM,l,false)}
  for(let i=0;i<5;i++){const a=(i+.5)/5*6.283+.2,x=PX+Math.sin(a)*10.8,z=PZ+Math.cos(a)*10.8,g=new T.Group();g.position.set(x,0,z);g.rotation.y=a;
    const m=addM(bake([[box,'#4a3a3c',0,.22,0,0,0,0,2,.5,2],[box,'#5b474a',0,1.7,0,0,0,0,1.45,2.7,1.45],[box,'#54403f',.05,3.35,0,0,.1,0,1.25,1,1.25],[box,'#3f3032',-.1,4.05,.05,.06,.3,.08,.9,.7,.95],...[0,1,2,3].map(k=>[ball,'#8a7258',(k%2-.5)*.7,2.2+(k>>1)*.75,.74,rnd(.5),0,rnd(-.4,.4),.2,.25,.16])]),mat,g);g.add(m);G.add(g);
    const l=[];for(let k=0;k<9;k++)l.push([box,'#4a3a3c',rnd(-1,1),rnd(.12,.3),rnd(-1,1),rnd(3),rnd(3),rnd(3),rnd(.4,.9),rnd(.3,.6),rnd(.4,.8)]);const rub=addM(bake(l),mat,g);rub.visible=false;pillars.push({x,z,r:1,h:4.3,hp:2,down:false,g,m,rub})}
  const fl_=[];for(let i=0;i<8;i++){const a=i/8*6.283+.39,x=PX+Math.sin(a)*(PR-.35),z=PZ+Math.cos(a)*(PR-.35),s=glow(0xff6a2a,2.6,G,.3);s.position.set(x,2.75,z);addM(bake([[cyl(.05,.09,2.3),'#2f2628',x,1.15,z],[cyl(.42,.2,.32,9),'#3a2e2e',x,2.35,z]]),ironM,G);fl_.push([x,2.45,z,1.25,0xff7a34]);pitT.push({p:s.position,s,k:2.6,ph:rnd(9)})}
  {const g=new T.InstancedBufferGeometry(),pl=new T.PlaneGeometry(1,1);g.index=pl.index;g.attributes.position=pl.attributes.position;g.attributes.uv=pl.attributes.uv;const at_=[],ti=[];for(const f of fl_){at_.push(f[0],f[1]+f[3]*.28,f[2],f[3]);C.setHex(f[4]);ti.push(C.r,C.g,C.b)}g.setAttribute('at',new T.InstancedBufferAttribute(new Float32Array(at_),4));g.setAttribute('tint',new T.InstancedBufferAttribute(new Float32Array(ti),3));const m=new T.Mesh(g,flameM);m.frustumCulled=false;G.add(m)}
  const sig=sigil(0xb01a0c,33,G,1);sig.rotation.x=-Math.PI/2;sig.position.set(PX,.03,PZ);sig.material.opacity=.3;yield;
  /* and him */
  const g=new T.Group(),tor=new T.Group(),fx=devFx(),bm=devM(),D=DV={g,tor,m:bm,fx:bm.fx,sig,lava,eyes:[],tents:[],back:[],H:-7,h:-7,jaw_:0,open_:0,pose:'rest',ar:[[-.5,.5,-.9],[-.5,.5,-.9]],hy:0,hp_:0,lean:0,tw:0};
  g.position.set(PX,0,PZ);g.add(tor);G.add(g);tor.scale.setScalar(1.2);const wg=devM();wg.color.setRGB(.42,.13,.12);const put=(geo,p,x=0,y=0,z=0,m=bm)=>{const o=addM(geo,m,p);o.position.set(x,y,z);return o};
  put(body,tor);D.neck=new T.Group();D.neck.position.set(0,3.5,.42);tor.add(D.neck);D.neck.scale.setScalar(1.22);put(head,D.neck);D.jawG=new T.Group();D.jawG.position.set(0,-.08,.12);D.neck.add(D.jawG);put(jaw,D.jawG);
  const hn=[];for(const s of[-1,1]){hn.push(tusk([[s*.24,.6,.0],[s*.62,1,-.3],[s*1.15,1.22,-.46],[s*1.62,1.72,-.22],[s*1.6,2.35,.2],[s*1.32,2.72,.55]],.2,.012,'#3a2c26',{ridge:.07,rings:60,tip:'#8c7458',n:40,m:10}));hn.push(tusk([[s*.32,.48,-.22],[s*.74,.5,-.58],[s*1.05,.2,-.55],[s*1.02,-.2,-.15],[s*.8,-.3,.2]],.15,.01,'#2c211d',{ridge:.08,rings:52,tip:'#7a6248',n:30}))}put(keepK(hn),D.neck,0,0,0,mat);
  const bd=[];for(let i=0;i<11;i++){const u=(i-5)/5,z=.82-Math.abs(u)*.62,x=u*.3,l=rnd(.7,1.25)*(1-.35*Math.abs(u));bd.push(tusk([[x,-.24,z],[x*1.2,-.24-l*.35,z+.1],[x*1.35+rnd(-.1,.1),-.24-l*.7,z-.02],[x*1.5+rnd(-.2,.2),-.24-l,z+rnd(-.1,.2)]],.06,.008,'#4a1210',{ridge:.09,rings:40,tip:'#8a4038',n:14,m:7}))}D.beard=new T.Group();D.jawG.add(D.beard);put(keepK(bd),D.beard,0,0,0,mat);
  D.ribs=[-1,1].map(s=>{const l=[];for(let i=0;i<6;i++){const y=.82-i*.3,w=.5+.06*Math.sin(i);l.push(tusk([[0,y,0],[-s*.16,y+.02,.3],[-s*w*.8,y-.05,.4],[-s*w,y-.14,.3]],.075,.012,'#a08a68',{n:14,m:7,tip:'#c9b48c'}))}const o=put(keepK(l),tor,s*.5,1.72,.56,mat);o.s=s;return o});
  D.heart=new T.Mesh(orbG,orbM(0xff3a10));D.heart.scale.setScalar(.3);D.heart.position.set(0,1.72,.42);tor.add(D.heart);D.hg=glow(0xff4a18,3.2,tor,.35);D.hg.position.set(0,1.72,.75);
  D.mg=glow(0xff5a1a,2.2,D.neck,0);D.mg.position.set(0,-.2,.7);for(const s of[-1,1]){const e=new T.Mesh(ball,basic(0xffb02a,7));e.scale.set(.062,.03,.03);e.rotation.z=s*.42;e.position.set(s*.2,.36,.52);D.neck.add(e);const l=glow(0xff5a14,.75,D.neck,.55);l.position.set(s*.2,.36,.6);D.eyes.push(e,l)}
  D.arms=[-1,1].map(s=>{const u=put(up,tor,s*1.55,2.55,.02);u.scale.x=s;u.f=put(fore,u,0,-1.46,0);u.s=s;return u});
  D.wings=[-1,1].map(s=>{const o=put(gargG.wing[0],tor,s*.55,2.55,-.62,wg);o.scale.set(s*2.7,2.7,2.7);o.s=s;return o});
  for(let i=0;i<8;i++){const t=makeTent(1.12);t.a=(i+.5)/8*6.283;t.f=V();t.f0=V();t.st=1;D.tents.push(t)}for(let i=0;i<4;i++){const t=makeTent(.62);D.back.push(t)}
  D.strike=Array.from({length:TN},()=>{const t=makeTent(1.05);t.o.visible=false;return t});
  const cg=new T.CylinderGeometry(1.5,.16,1,22,14,true);cg.translate(0,.5,0);cg.rotateX(Math.PI/2);D.br=new T.Mesh(cg,breathM);D.br.visible=false;D.br.frustumCulled=false;D.br2=new T.Mesh(cg,breathM);D.br2.scale.set(.55,.55,.9);D.br.add(D.br2);G.add(D.br);
  pitT.push({p:V(PX,.6,PZ),s:glow(0xff4a14,9,G,.22),k:9,ph:1});pitT[pitT.length-1].s.position.set(PX,-.6,PZ);
  world=was}
"""
PIT_FIGHT=r"""
/* ---- how he holds himself ---- */
const POSE={rest:[[-.55,.62,-.95],[-.55,.62,-.95]],roar:[[-.9,1.5,-.5],[-.9,1.5,-.5]],breathe:[[.35,.95,-.9],[.35,.95,-.9]],up0:[[-2.75,.45,-.5],[-.4,.8,-1]],up1:[[-.4,.8,-1],[-2.75,.45,-.5]],hit0:[[-1.05,.0,-.1],[-.3,.9,-1]],hit1:[[-.3,.9,-1],[-1.05,.0,-.1]],call:[[-2.5,.75,-.7],[-2.5,.75,-.7]],climb:[[-1.5,.75,-.7],[-1.5,.75,-.7]],reach:[[-1.5,.35,-.25],[-1.5,.35,-.25]],broken:[[.1,.35,-.4],[.1,.35,-.4]]};
const ease1=(a,b,k)=>a+(b-a)*k;
function poseDevil(dt,t){
  const D=DV,g=D.g,k=1-Math.exp(-dt*5),kf=1-Math.exp(-dt*(D.quick||7)),px=g.position.x,pz=g.position.z,free=D.free||0,br=calm?0:1;
  D.h+=(D.H-D.h)*(1-Math.exp(-dt*(D.hv||2.4)));g.rotation.y=D.yaw||0;D.tor.position.y=D.h+Math.sin(t*1.3)*.05;D.tor.rotation.set((D.lean_=ease1(D.lean_||0,D.lean||0,k))+Math.sin(t*1.3)*.02,Math.sin(t*.7)*.05+(D.tw_=ease1(D.tw_||0,D.tw||0,kf)),Math.sin(t*.9)*.03);
  D.jaw_+=((D.gape||0)-D.jaw_)*(1-Math.exp(-dt*11));D.jawG.rotation.x=.06+D.jaw_*.85+Math.sin(t*2.1)*.02+(D.jaw_>.5?Math.sin(t*37)*.03*br:0);
  D.neck.rotation.set((D.nod_=ease1(D.nod_||0,(D.nod||0),k))-D.jaw_*.28+Math.sin(t*1.1)*.04,(D.look_=ease1(D.look_||0,D.look||0,k)),Math.sin(t*.63)*.09+(D.tilt_=ease1(D.tilt_||0,D.tilt||0,k)));
  D.open_+=((D.open||0)-D.open_)*(1-Math.exp(-dt*6));for(const r of D.ribs)r.rotation.y=r.s*(D.open_*1.35)+r.s*Math.sin(t*1.3)*.02;const beat=Math.pow(Math.max(0,Math.sin(t*(2.6+D.open_*3.4))),6);
  D.heart.scale.setScalar(.27+.05*beat+.09*D.open_);D.hg.material.opacity=D.dead_?0:(.16+.12*beat+.3*D.open_)*(1-.35*uHr.value);D.hg.scale.setScalar(2.4+1.6*D.open_+.5*beat);D.mg.material.opacity=.42*D.jaw_*(D.fire||.4);D.mg.scale.setScalar(1.3+1.4*(D.fire||0));
  const bl=Math.sin(t*.9)>.985?0:1;for(let i=0;i<4;i++)D.eyes[i].visible=!D.dead_&&bl>0&&D.h>-6;
  const P0=POSE[D.pose]||POSE.rest;D.arms.forEach((a,i)=>{const q=D.ar[i],p=P0[i];for(let j=0;j<3;j++)q[j]+=(p[j]-q[j])*kf;const w=Math.sin(t*1.7+i*2)*.05;a.rotation.set(q[0]+w,0,a.s*(q[1]+w*.5));a.f.rotation.set(q[2]+Math.sin(t*2.3+i)*.06,0,a.s*-.1)});
  for(const w of D.wings){const s=(D.wide_=ease1(D.wide_||0,D.wide||0,k*.5));w.rotation.set(-.1+Math.sin(t*1.1)*.05,-w.s*(.95-.75*s)+w.s*Math.sin(t*(1.2+s*3))*(.06+.12*s),w.s*(.12+.3*s))}
  D.neck.scale.setScalar(1.22);D.beard.rotation.set(Math.sin(t*1.9)*.07+.05,0,Math.sin(t*1.4)*.08);D.sig.rotation.z=t*.02;D.sig.material.opacity=(.07+.04*Math.sin(t*1.2)+(D.glow||0)*.4)*(1-.5*uHr.value);lavaM.uniforms.k.value=(1+.25*Math.sin(t*2.2)*Math.sin(t*3.7))*(D.glow?1.5:1)*Math.max(.25,lit);
  g.updateMatrixWorld(true);
  // what he stands on
  const c=Math.cos(D.yaw||0),s=Math.sin(D.yaw||0),vx=(px-(D.lx??px))/Math.max(dt,.001),vz=(pz-(D.lz??pz))/Math.max(dt,.001);D.lx=px;D.lz=pz;let step=0;for(const q of D.tents)if(q.st<1)step++;const deep_=clamp((-1.2-D.h)/3,0,1);
  D.tents.forEach((q,i)=>{const a=q.a+(D.yaw||0)*free,sa=Math.sin(a),ca=Math.cos(a),R=ease1(5.4+.7*Math.sin(i*2.4),3.1+.5*Math.sin(i*1.9),free),tx=px+sa*R+vx*.32*free,tz=pz+ca*R+vz*.32*free;
    if(!q.set||Math.hypot(tx-q.f.x,tz-q.f.z)>6){q.set=1;q.f.set(tx,0,tz);q.st=1}if(q.st>=1&&Math.hypot(tx-q.f.x,tz-q.f.z)>1.25&&step<4){q.f0.copy(q.f);q.st=0;step++}
    let fx=q.f.x,fy=0,fz=q.f.z;if(q.st<1){q.st=Math.min(1,q.st+dt/.3);const e=sst(0,1,q.st);fx=ease1(q.f0.x,tx,e);fz=ease1(q.f0.z,tz,e);fy=Math.sin(e*3.14)*1.1;if(q.st>=1){q.f.set(tx,0,tz);if(mode==='play'&&i%2===0)play('thud',{p:q.f,v:.55,rate:.62+rnd(.12),gap:.09});if(mode==='play'&&i%3===0)play('squelch',{p:q.f,v:.3,rate:.7,gap:.12})}}
    const w=Math.sin(t*1.5+q.ph)*.2,ox=Math.sin(a+w*.6),oz=Math.cos(a+w*.6),dn=-6.5*deep_,ry=D.h-.5,hx=px+sa*.85,hz=pz+ca*.85,over=D.dead_?0:(1-free)*(.75)+free*1.25,cu=Math.sin(q.ph+i)*.9;
    const K=q.K||(q.K=[V(),V(),V(),V(),V(),V()]);K[0].set(hx,ry,hz);K[1].set(ease1(hx,fx,.33),Math.max(ry+.2,.5)+over*(.8-free*.85*Math.max(0,Math.cos(q.a)))+dn,ease1(hz,fz,.33));K[2].set(ease1(hx,fx,.72),.95-free*.3*Math.max(0,Math.cos(q.a))+over*.45+dn+fy*.6,ease1(hz,fz,.72));K[3].set(fx,.24+fy+dn,fz);K[4].set(fx+ox*1.1+oz*w*2,.16+fy*1.2+dn+Math.max(0,w)*1.6*(1-free),fz+oz*1.1-ox*w*2);K[5].set(fx+ox*1.7+oz*cu,.12+fy+dn+(w+.2)*2.2*(1-free*.5),fz+oz*1.7-ox*cu);
    curveT(q,K);frameT(q,_a.set(-ox*.25,-1,-oz*.25))});
  D.back.forEach((q,i)=>{const sd=i<2?-1:1,u=i%2,K=q.K||(q.K=[V(),V(),V(),V(),V()]),m=D.tor.matrixWorld,w=t*(1.1+u*.3)+q.ph,l=1+(D.wide_||0)*.35;K[0].set(sd*(.35+u*.3),2.6-u*.8,-.55).applyMatrix4(m);K[1].set(sd*(1.2+u*.5),3.4-u*1.1+Math.sin(w)*.25,-1.5).applyMatrix4(m);K[2].set(sd*(2.3+u*.7)*l,4.3-u*1.6+Math.sin(w+1)*.5,-1.1+Math.cos(w)*.4).applyMatrix4(m);K[3].set(sd*(2.9+u*.6)*l+Math.sin(w*.8)*.4,4.7-u*1.9+Math.sin(w+2)*.8,.2+Math.cos(w+.7)*.6).applyMatrix4(m);K[4].set(sd*(2.4+u*.9)*l+Math.sin(w*.8+1)*.7,4.1-u*2+Math.sin(w+3)*1,1.2+Math.cos(w+1.4)*.7).applyMatrix4(m);curveT(q,K);frameT(q,_a.set(-sd,.2,.3))});
}
const devAt=(x,y,z)=>V(x,y,z).applyMatrix4(DV.tor.matrixWorld),mouthAt=()=>V(0,-.15,1).applyMatrix4(DV.neck.matrixWorld);
/* ---- one that comes up through the floor ---- */
function sprout(x,z,why){const i=DV.strike.findIndex(q=>!q.o.visible&&!q.busy);if(i<0)return null;const q=DV.strike[i],g=new T.Object3D();g.position.set(x,0,z);scene.add(g);q.busy=true;q.fx.dis.value=0;q.u.tR.value=1.05;
  const e={type:'tent',fiend:1,pk:'fiend',big:true,state:'chase',g,head:new T.Object3D(),pos:V(x,0,z),scale:1.5,q,why,st:'crack',T:why==='grab'?1.5:.95,u:0,a:0,la:0,hp:A.tentHp,max:A.tentHp,atk:0,stun:0,frz:0,slow:0,burn:0,bd:0,bk:0,kvx:0,kvz:0,vo:.6,dead:0,n:0,yaw:0,th:0,gl0:0,ph:rnd(9),pt:0,arms:[],legs:[],parts:[],fx:q.fx,m:q.m,lift:0,x0:x,z0:z,step:stepTent};
  zeds.push(e);play('drag',{p:e.pos,v:.9,rate:.55,gap:0});play('crack',{p:e.pos,v:.55,rate:.5,gap:0});const m=sigil(0xff3010,2.7,null,1.5);m.rotation.x=-Math.PI/2;m.position.set(x,.05,z);const T0=e.T;e.mark=m;fxAdd(m,T0,(dt,f)=>{x=e.x0;z=e.z0;m.position.x=x;m.position.z=z;m.rotation.z+=dt*3;m.scale.setScalar(.45+.55*(1-f.t/T0));if(Math.random()<dt*24)puff(V(x+rnd(-.7,.7),.1,z+rnd(-.7,.7)),0xff5a20,1,1.4,.12,.5,3,2);if(Math.random()<dt*14)puff(V(x+rnd(-.9,.9),.1,z+rnd(-.9,.9)),0x5a3a34,2,1.6,.16,.6,7,1.5)},()=>m.material.dispose());return e}
function limbTo(e,dt,want,lat){ // want: how far each joint has turned over, from straight up
  const{q}=e,J=q.J;if(!e.b){e.b=new Float32Array(TJ);e.c=new Float32Array(TJ)}const k=1-Math.exp(-dt*(e.fast||6)),L=TL/(TJ-1)*1.06;let x=e.x0,y=-1.1+1.1*Math.min(1,e.u*1.4),z=e.z0;const up=Math.max(.02,e.u);
  for(let i=0;i<TJ;i++){J[i].set(x,y,z);e.b[i]+=(want(i/(TJ-1))-e.b[i])*k;e.c[i]+=(lat(i/(TJ-1))-e.c[i])*k;const b=e.b[i],a=e.a+e.c[i];x+=Math.sin(b)*Math.sin(a)*L*up;z+=Math.sin(b)*Math.cos(a)*L*up;y=Math.max(e.u>.9?.2:-2,y+Math.cos(b)*L*up)}
  frameT(q,_a.set(Math.sin(e.a),.15,Math.cos(e.a)))}
function endTent(e){e.q.o.visible=false;e.q.busy=false;scene.remove(e.g);if(e.mark)e.mark=null}
function stepTent(e,dt){
  const q=e.q,t=S.time,dx=P.pos.x-e.x0,dz=P.pos.z-e.z0,d=Math.hypot(dx,dz)||.1;e.pos.set(e.x0,0,e.z0);e.kvx=e.kvz=0;fiendBurn(e,dt);e.fx.hit.value=Math.max(0,e.fx.hit.value-dt*6);e.fx.ice.value+=((e.slow>0||e.frz>0?.8:0)-e.fx.ice.value)*Math.min(1,dt*7);e.slow-=dt;e.frz-=dt;const sl=e.frz>0?.25:e.slow>0?.6:1;e.stun=Math.max(0,e.stun-dt);
  if(e.dead){e.dead+=dt;e.fast=e.dead<1?16:4;const f=Math.max(0,1-e.dead/1.6);limbTo(e,dt,s=>Math.min(1.57,.5+s*2.4)+Math.sin(t*30+s*14)*.5*f,s=>Math.sin(t*23+s*9)*.9*f);if(e.dead<1.4&&Math.random()<dt*26)limbBlood(q.J[2],2);e.fx.dis.value=sst(1.5,3,e.dead)*1.1;if(e.dead>3.1){endTent(e);return false}return true}
  if(e.st==='crack'){if(e.why==='grab'&&e.T>.42&&d>.3){const v=Math.min(d,5.2*dt);const p=_b.set(e.x0+dx/d*v,0,e.z0+dz/d*v);pitPush(p,.8);e.x0=p.x;e.z0=p.z;if(Math.random()<dt*9)scorch(V(e.x0,0,e.z0),.8)}if((e.T-=dt)<=0){e.st='up';e.T=.32;q.o.visible=true;e.u=0;e.a=Math.atan2(dx,dz);if(e.b){e.b.fill(0);e.c.fill(0)}play('boom',{p:e.pos,v:.8,rate:.8,gap:0});play('xwet',{p:e.pos,v:.9,rate:.7,gap:0});puff(V(e.x0,.3,e.z0),0x6a4a40,26,6,.24,.8,9,3);smoke(V(e.x0,.4,e.z0),4,0x2a1614,1.4,1.2,.6);S.shake=Math.max(S.shake,.16*Math.max(.2,1-d/12));
      if(e.why==='grab'&&d<2.1&&!S.down&&!S.grab&&!(S.safe>S.time)){coil(e);return true}if(d<1.25){hitPlayer(20,e);P.vx+=dx/d*9;P.vz+=dz/d*9}}return true}
  if(S.grab&&S.grab.z===e){holding(e,dt);return true}
  const turnTo=r=>{const a=Math.atan2(dx,dz);e.a+=clamp(((a-e.a)%6.2832+9.4248)%6.2832-3.1416,-r*dt,r*dt)};
  if(e.st==='up'){e.u=Math.min(1,e.u+dt/.3);e.fast=12;limbTo(e,dt,s=>Math.sin(t*9+s*6)*.16,s=>0);if((e.T-=dt)<=0){e.st='sway';e.T=rnd(.95,1.35)}}
  else if(e.st==='sway'){e.fast=6;turnTo(3.4*sl);limbTo(e,dt,s=>-.62*Math.sin(s*2.6)+1.9*sst(.62,1,s)+Math.sin(t*3+e.ph+s*4)*.1,s=>Math.sin(t*2.2+s*5+e.ph)*.35*s);if((e.T-=dt*sl)<=0&&!(e.stun>0)){e.st='aim';e.T=.42;play('xsnarl',{p:e.pos,v:.35,rate:.55});e.fx.hit.value=.6}}
  else if(e.st==='aim'){e.fast=8;limbTo(e,dt,s=>-.85*Math.sin(s*2.2)+.5*sst(.7,1,s),s=>0);if((e.T-=dt*sl)<=0){e.st='slam';e.T=.2;play('swing',{p:e.pos,v:.9,rate:.5,gap:0})}}
  else if(e.st==='slam'){e.fast=22;limbTo(e,dt,s=>Math.min(1.57,.75+s*4),s=>0);if((e.T-=dt)<=0){e.st='lie';e.T=1.15;const sx=Math.sin(e.a),sz=Math.cos(e.a),al=dx*sx+dz*sz,of=Math.abs(dx*sz-dz*sx);play('boom',{p:e.pos,v:.75,rate:.9,gap:0});play('slam',{p:e.pos,v:.8,rate:.75,gap:0});S.shake=Math.max(S.shake,.26*Math.max(.2,1-d/14));for(let i=1;i<6;i++){const p=V(e.x0+sx*i*.95,.1,e.z0+sz*i*.95);puff(p,0x6a4a40,6,3.4,.18,.5,7,1.5)}if(al>-.4&&al<5.4&&of<.85&&!S.down){hitPlayer(26,e);const o=dx*sz-dz*sx>0?1:-1;P.vx+=sz*o*6;P.vz-=sx*o*6}}}
  else if(e.st==='lie'){e.fast=9;limbTo(e,dt,s=>Math.min(1.57,.75+s*4),s=>Math.sin(t*7+s*7)*.18*s);if((e.T-=dt)<=0){if(++e.n>=2||A.st==='out'||A.over)e.st='down';else{e.st='sway';e.T=rnd(.8,1.2)}e.fast=5}}
  else{e.fast=5;e.u-=dt/.55;limbTo(e,dt,s=>Math.sin(t*5+s*5)*.3,s=>0);if(e.u<=0){smoke(e.pos,2,0x2a1614,1,1,.5);endTent(e);return false}}
  if(e.u>.3&&!S.grab&&!S.down){const r=1.02;if(d<r){P.pos.x=e.x0+dx/d*r;P.pos.z=e.z0+dz/d*r;pitPush(P.pos,.5)}}
  const h=q.J[6];e.g.position.set(h.x,Math.max(.1,h.y-1.6),h.z);return true}
const limbBlood=(p,n)=>{puff(p,0x9a0c08,n*2,3,.12,.5,9,2);if(S.hor)spray(p,{x:rnd(-1,1),z:rnd(-1,1)},n,3,2)};
/* ---- it has you ---- */
function coil(e){e.st='hold';e.a=Math.atan2(P.pos.x-e.x0,P.pos.z-e.z0);S.grab={z:e,t:0,n:0,b:0,last:-1,coil:1};S.wind=0;P.vx=P.vz=0;casting=lefting=false;S.hurtT=.05;S.coils=(S.coils||0)+1;sting(.9);play('screech',{v:.95,rate:.8,wet:.4,gap:0});play('xwet',{v:.9,rate:.6,gap:0});play('xroar',{p:DV.g.position,v:.9,rate:.55,wet:.7,at:.25,gap:0});if(!calm)S.shake=.5;scene.add(e.head)}
function holding(e,dt){const G=S.grab,q=e.q,h=mouthAt(),t=S.time,J=q.J,cx=P.pos.x,cz=P.pos.z,dx=DV.g.position.x-cx,dz=DV.g.position.z-cz,d=Math.hypot(dx,dz)||1,near_=A.phase===1?5.3:3.2;
  if(d>near_){P.pos.x+=dx/d*1.9*dt;P.pos.z+=dz/d*1.9*dt}P.fy+=(Math.min(1.7,Math.max(0,h.y-2.4))-P.fy)*Math.min(1,dt*1.6);P.vy=0;P.pos.y=EYE+P.fy+Math.sin(t*9)*.03;e.head.position.copy(DV.neck.getWorldPosition(V()).lerp(h,.4));e.head.updateMatrixWorld(true);
  e.u=1;const y=P.pos.y,a0=Math.atan2(dx,dz);J[0].set(e.x0,-.6,e.z0);J[1].set(ease1(e.x0,cx,.4),Math.max(.6,y*.4),ease1(e.z0,cz,.4));for(let i=2;i<TJ;i++){const k=(i-2)/(TJ-3),a=a0+3.6-k*7.4+Math.sin(t*2)*.1,r=ease1(.62,.78,k)-.03*Math.sin(t*12);J[i].set(cx+Math.sin(a)*r,y-1.15+k*.62+(k>.95?.25:0),cz+Math.cos(a)*r)}frameT(q,_a.set(0,1,0));e.g.position.set(cx,P.fy,cz);e.pos.copy(DV.g.position);
  DV.gape=.75+.25*Math.sin(t*3);DV.nod=.25;if(G.t>GRAB.max-.06&&!A.bit){A.bit=1;S.safe=0;S.mercy=0;hitPlayer(24,A.z);play('gib',{v:1,rate:.7,gap:0});play('crack',{v:.8,rate:.6,gap:0});throwYou()}}
function throwYou(){const d=pitD(P.pos.x,P.pos.z)||1;P.vx=(P.pos.x-PX)/d*9;P.vz=(P.pos.z-PZ)/d*9}
/* ---- wounds ---- */
function fiendBurn(e,dt){if(e.burn>0){e.burn-=dt;if((e.bk-=dt)<0){e.bk=.35;fiendHurt(e,(e.bd||10)*.35,{quiet:true})}}}
function fiendHurt(z,dmg,o){
  if(!A||A.over||z.st==='crack')return;const c=chest(z);if(z.type==='devil'&&A.guard){if(S.time-z.pt>.2){z.pt=S.time;puff(c,0xff7a3a,4,3,.12,.3)}return}
  if(S.insta>0)dmg*=3;if(o.head)dmg*=2;if(z.frz>0)dmg*=1.25;if(z.type==='devil'){dmg*=A.open>0?1.15:.6;dmg=Math.min(dmg,z.bud);z.bud-=dmg;A.dealt+=dmg;if(A.floor)dmg=Math.min(dmg,Math.max(0,z.hp-A.floor))}
  if(z.type==='tent'){const n=S.time;z.bud=Math.min(z.max*.45,(z.bud??z.max*.45)+z.max*.7*(n-(z.bt0??n)));z.bt0=n;dmg=Math.min(dmg,z.bud);z.bud-=dmg}z.hp-=dmg;z.fx.hit.value=S.hor?.22:.55;const cr=$('cross');cr.className='cross '+(o.head?'crit':'hit');S.hitT=.09;
  if(S.time-z.pt>.11){z.pt=S.time;if(!o.quiet)SND[o.head?'crit':'hit'](z);if(S.hor&&!(z.frz>0))spray(c,awayFrom(z,P.pos),3,3,1.6,.03);else puff(c,0xc01a10,5,3,.12,.45,8)}
  if(z.hp<=0){if(z.type==='tent')sever(z);else fall_()}}
function sever(e){const p=e.q.J[3].clone();e.dead=.001;e.st='dead';A.cut++;if(S.grab&&S.grab.z===e)letGo(true);play('gib',{p,v:1,rate:.75,gap:0});play('xpain',{p:DV.g.position,v:.9,rate:.5,wet:.5});play('screech',{p,v:.55,rate:1.25});limbBlood(p,10);if(S.hor){stain('splat',e.x0,0,e.z0,2);stain('pool',e.x0,0,e.z0,1.5,{grow:3});meat(p,{x:0,z:0},7,3)}
  S.hp=Math.min(maxHp(),S.hp+10);S.mana=Math.min(maxMana(),S.mana+35);if(A.cut%2===0)S.runes=Math.min(4,S.runes+1);pop('Severed');tip1('sever','Every tentacle you cut gives back health and mana');const z=A.z;if(!A.guard){z.hp=Math.max(A.floor||1,z.hp-z.max*.012);A.flinch=.5}}
/* ---- his mind ---- */
const say=(n,v,r,o={})=>play(n,{p:DV.g.position,v,rate:r,wet:.6,gap:0,roll:.05,...o});
const bellow=(v=1)=>{say('xroar',v,.5);say('scream',v*.55,.42,{at:.12});say('bigboom',v*.5,.6);say('xgroan',v*.7,.4,{at:.5})};
function doing(st,t){A.st=st;A.T=A.T0=t}
function rest(k=1){const D=DV;D.pose='rest';D.gape=0;D.fire=0;D.lean=0;D.tw=0;D.wide=A.phase>1?.35:.1;D.quick=6;doing('rest',(A.phase===1?rnd(1.2,1.9):A.phase===2?rnd(.9,1.5):rnd(.6,1.1))*(S.hor?1.12:1)*k)}
function heartOpen(t){A.open=t;DV.open=1;DV.pose='broken';DV.gape=.35;DV.lean=.18;doing('open',t);say('xpain',.9,.5);tip1('heart','His ribs are open. Shoot the heart')}
function pickMove(){const D=pitD(P.pos.x,P.pos.z),z=A.z,d=Math.hypot(P.pos.x-z.pos.x,P.pos.z-z.pos.z),l=['tents','breath','rain'];if(A.phase===1){if(d<9.2)l.push('smash','smash');l.push('grab')}else l.push('charge','charge','grab');if(A.phase===3)l.push('dive');let m=pick(l.filter(k=>k!==A.last&&k!==A.last2));if(A.n===0)m='tents';if(A.n===1)m='breath';A.last2=A.last;A.last=m;A.n++;return m}
function begin(m){const D=DV,z=A.z,dx=P.pos.x-z.pos.x,dz=P.pos.z-z.pos.z,a=Math.atan2(dx,dz),live=zeds.filter(q=>q.type==='tent'&&!q.dead).length;
  if(m==='tents'){tip1('tents','Step off the cracks. When a tentacle lies flat, hit it');D.pose='call';D.gape=.5;D.glow=1;say('chant',.7,.6);say('xgroan',.9,.45);doing('tents',1.5);const n=Math.min(TN-live,A.phase+1);for(let i=0;i<n;i++)later(.25+i*.45,()=>{const w=i?rnd(-1,1):0,x=P.pos.x+P.vx*.45+w*3,q=P.pos.z+P.vz*.45+(i?rnd(-3,3):0),v=V(x,0,q);pitPush(v,1.4);sprout(v.x,v.z,'slam')})}
  else if(m==='grab'){D.pose='reach';say('whisper',.9,.6);play('whisper',{v:.8,rate:.55,wet:.4,pan:rnd(-.8,.8),gap:0});doing('grab',2.1);A.bit=0;later(.2,()=>{const v=V(P.pos.x+Math.sin(P.yaw)*1,0,P.pos.z+Math.cos(P.yaw)*1);v.x+=Math.sin(P.yaw)*4;v.z+=Math.cos(P.yaw)*4;pitPush(v,.8);sprout(v.x,v.z,'grab')})}
  else if(m==='breath'){tip1('fire','Fire is coming. Get behind a stone pillar, or blink through it');D.pose='breathe';D.lean=-.22;D.gape=.25;D.fire=.5;A.side=Math.random()<.5?-1:1;doing('inhale',1.45);say('gust',1,.5);say('xgroan',.8,.5);D.glow=1}
  else if(m==='rain'){D.pose='call';D.gape=1;D.wide=1;bellow(.8);doing('rain',2);const n=A.phase===1?6:A.phase===2?8:10;for(let i=0;i<n;i++)later(.35+i*.27,()=>{const k=i%2?rnd(1.5,5):0,b=rnd(6.283),v=V(P.pos.x+P.vx*.5+Math.sin(b)*k,0,P.pos.z+P.vz*.5+Math.cos(b)*k);pitPush(v,.4);brimstone(v.x,v.z)})}
  else if(m==='smash'){A.arm=(D.yaw!==undefined&&Math.sin(a-D.yaw)>0)?1:0;D.pose='up'+A.arm;D.lean=.05;D.quick=6;doing('smash',1.05);say('xsnarl',1,.5);const r=Math.min(9.6,Math.hypot(dx,dz)),x=z.pos.x+dx/Math.hypot(dx,dz)*r,q=z.pos.z+dz/Math.hypot(dx,dz)*r;A.sx=x;A.sz=q;warnRing(x,q,2.5,1.02)}
  else if(m==='charge'){D.pose='reach';D.gape=1;D.lean=.3;D.wide=1;doing('wind',.95);bellow(.7);A.ca=a}
  else if(m==='dive'){D.pose='rest';doing('sink',1.3);say('xgroan',1,.4)}}
function warnRing(x,z,R,T0){const m=sigil(0xff3818,3.6,null,1.7);m.rotation.x=-Math.PI/2;m.position.set(x,.06,z);const k=R/1.8;fxAdd(m,T0,(dt,f)=>{m.rotation.z+=dt*4;m.scale.setScalar(k*(.5+.5*(1-f.t/T0)))},()=>m.material.dispose());if(A){(A.warn=(A.warn||[]).filter(w=>w.t>S.time)).push({x,z,R,t:S.time+T0,t0:S.time})}return m}
const pitHit=(x,z,R,dmg,push=6)=>{const dx=P.pos.x-x,dz=P.pos.z-z,d=Math.hypot(dx,dz)||.1;if(d<R&&!S.down&&!S.grab){hitPlayer(dmg,{pos:V(x,0,z)});P.vx+=dx/d*push;P.vz+=dz/d*push}};
const brimG=new T.IcosahedronGeometry(.55,1),brimM=basic(0xff6a20,2.2);
function brimstone(x,z){const T0=1.15;warnRing(x,z,1.75,T0);const m=new T.Mesh(brimG,brimM);glow(0xff5a1a,3.4,m,.5);m.position.set(x+3,17,z+2);fxAdd(m,T0,(dt,f)=>{const k=f.t/T0;m.position.set(x+3*k,.4+17*k,z+2*k);m.rotation.x+=dt*7;if(Math.random()<dt*30)puff(m.position,0xff6a20,1,.6,.24,.5,-1)},()=>{const p=V(x,.4,z);flash(p,0xff6a20,3);puff(p,0xff7a2a,24,6,.22,.6,6,3);smoke(p,3,0x2a1410,1.2,1.1,.6);scorch(p,1.6);play('boom',{p,v:.75,rate:1.05,gap:.04});S.shake=Math.max(S.shake,.14*Math.max(.2,1-p.distanceTo(P.pos)/10));pitHit(x,z,1.75,20,5)})}
function crumble(q){if(q.down)return;q.down=true;q.m.visible=false;q.rub.visible=true;const p=V(q.x,1.4,q.z);puff(p,0x6a5250,60,7,.34,1.1,10,3);smoke(p,8,0x3a2a2a,2.2,1.8,.7);play('smash',{p,v:1,rate:.6,gap:0});play('boom',{p,v:.9,gap:0});S.shake=Math.max(S.shake,.3)}
const shield=(ax,az,bx,bz)=>{let b=null,m=1e9;const dx=bx-ax,dz=bz-az,l=Math.hypot(dx,dz)||1;for(const q of pillars)if(!q.down){const t=((q.x-ax)*dx+(q.z-az)*dz)/l;if(t<0||t>l)continue;const o=Math.abs((q.x-ax)*dz-(q.z-az)*dx)/l;if(o<q.r+.12&&t<m){m=t;b=q}}return b};
function stepDevil(z,dt){
  const D=DV,t=S.time,dx=P.pos.x-z.pos.x,dz=P.pos.z-z.pos.z,d=Math.hypot(dx,dz)||.1,want=Math.atan2(dx,dz),off=((want-(D.yaw||0))%6.2832+9.4248)%6.2832-3.1416;z.t+=dt;z.x??=PX;z.z??=PZ;z.kvx=z.kvz=0;fiendBurn(z,dt);z.stun=0;z.bud=Math.min(z.max*(A.open>0?.035:.015),z.bud+z.max*(A.open>0?.0155:.0048)*dt);z.fx.hit.value=Math.max(0,z.fx.hit.value-dt*6);z.slow-=dt;z.frz-=dt;z.fx.ice.value+=((z.slow>0||z.frz>0?.35:0)-z.fx.ice.value)*Math.min(1,dt*5);z.fx.wnd.value=.62*clamp(1-z.hp/z.max,0,1);A.T-=dt;A.flinch=Math.max(0,(A.flinch||0)-dt);
  const turn=(r,o=0)=>{D.yaw=(D.yaw||0)+clamp(off+o,-r*dt,r*dt)};D.look=clamp(off,-.7,.7);if(!S.grab)D.nod=clamp((D.h+3.6-P.pos.y)/Math.max(4,d),0,1)*.75-(D.lean_||0);D.tilt=Math.sin(t*.4)*.12;D.glow=Math.max(0,(D.glow||0)-dt*.5);
  let mv=0;const go=(sp,a)=>{const k=z.slow>0?.75:1;z.x+=Math.sin(a)*sp*k*dt;z.z+=Math.cos(a)*sp*k*dt;const r=pitD(z.x,z.z);if(r>14.4){z.x=PX+(z.x-PX)*14.4/r;z.z=PZ+(z.z-PZ)*14.4/r}};
  const frac=z.hp/z.max;
  if(A.st==='intro'){const e=A.T0-A.T;D.H=e<2.6?-7:e<4.2?-1.9:.75;D.hv=1.7;D.gape=e>4.9&&e<7?1:0;D.pose=e>4.3?(e<6.6?'roar':'rest'):'climb';D.wide=e>4.6?1:0;turn(.8);if(e>.6&&!A.i1){A.i1=1;say('xgroan',1,.35);say('drag',.9,.5)}if(e>2.5&&!A.i2){A.i2=1;say('xwet',1,.5);say('drag',1,.45);S.shake=Math.max(S.shake,.2);puff(V(PX,.2,PZ),0xff5a20,50,7,.2,1,5,6)}if(e>4.7&&!A.i3){A.i3=1;bellow(1.1);S.shake=.55;sting(.8);A.up=true;banner('Abaddon','');for(let i=0;i<4;i++)smoke(V(PX+rnd(-4,4),.6,PZ+rnd(-4,4)),3,0x3a1410,2.4,1.8,.5)}A.guard=e<5.4;if(A.T<=0){A.guard=false;D.hv=2.4;rest(.6)}}
  else if(S.grab&&S.grab.coil){turn(2.4);D.pose='reach';D.lean=.25;if(A.T<.3)A.T=.3}
  else{
    if(A.phase===1&&frac<=.64&&A.st!=='inhale'&&A.st!=='breath'){A.phase=2;A.floor=z.max*.3;A.guard=true;A.open=0;D.open=0;D.br.visible=false;for(const q of zeds)if(q.type==='tent'&&!q.dead&&q.st!=='crack')q.st='down';doing('climb',4.2);D.pose='climb';D.lean=.5;D.gape=.8;bellow(1);S.shake=.45;banner('He is climbing out','');D.gl=0}
    else if(A.phase===2&&frac<=.31&&(A.st==='rest'||A.st==='open'||A.st==='walk')){A.phase=3;A.floor=0;A.open=0;D.open=0;A.guard=true;bellow(1);doing('sink',1.5);A.dark=1}
    switch(A.st){
    case'rest':turn(A.phase===1?1.5:2.2);if(A.phase>1&&d>4.3)go(mv=(A.phase===2?2.7:3.3)*(S.hor?.95:1),D.yaw);if(A.phase>1&&d<5&&Math.abs(off)<.9&&A.T<A.T0-.35){swipeStart(z);break}if(A.T<=0&&!S.down)begin(A.phase>1&&d<5.2&&Math.random()<.45?'swipe':pickMove());if(A.st==='rest'&&A.T<=0&&!S.down)swipeStart(z);break;
    case'swipe':if(!(z.atk>0)&&!z.struck2){if(z.struck&&A.T>.3){heartOpen(2.4);break}}z.atk-=dt;turn(z.atk>.5?2.4:.4);if(z.atk>.5&&d>3.6)go(3.4,D.yaw);if(z.atk<.45&&!z.struck2){z.struck=z.struck2=true;D.pose='hit'+A.arm;D.quick=22;D.tw=A.arm?-.55:.55;play('swing',{p:z.pos,v:1,rate:.45,gap:0});say('xsnarl',.8,.6);if(d<5.4&&Math.abs(off)<1.15&&!S.down){hitPlayer(30,z);P.vx+=dx/d*7;P.vz+=dz/d*7;S.shake=.4}}if(A.T<=0){z.atk=0;rest(.7)}break;
    case'tents':case'grab':turn(1.6);if(A.T<=0)rest();break;
    case'rain':turn(1);if(A.T<=0){A.k=(A.k||0)+1;rest(1.1)}break;
    case'inhale':turn(2);if(Math.random()<dt*50){const m=mouthAt(),v=V(rnd(-1,1),rnd(-1,1),rnd(-1,1)).normalize();puff(m.clone().addScaledVector(v,2.6),0xff7a2a,1,.01,.16,.42,0);pv[pi].copy(v).multiplyScalar(-6)}if(A.T<=0){D.lean=.3;D.gape=1;D.fire=1;D.wide=.6;A.ba=want-A.side*.95;doing('breath',2.35);say('wyrm',1,.5);say('xroar',1,.45);say('gale',.8,.5);A.bh=0;A.used=null}break;
    case'breath':{const sp=A.phase===3?1.02:.86;A.ba+=A.side*sp*dt;const o=((A.ba-(D.yaw||0))%6.2832+9.4248)%6.2832-3.1416;D.yaw=(D.yaw||0)+clamp(o,-3*dt,3*dt);const m=mouthAt(),sx=Math.sin(A.ba),sz=Math.cos(A.ba);let L=17;const q=shield(m.x,m.z,m.x+sx*22,m.z+sz*22);if(q){L=Math.max(2,Math.hypot(q.x-m.x,q.z-m.z)-.6);if(A.used!==q){A.used=q;q.hp--}}const e=V(m.x+sx*L,.5,m.z+sz*L);D.br.visible=true;D.br.position.copy(m);D.br.lookAt(e);const fl=m.distanceTo(e);D.br.scale.set(1+.1*Math.sin(t*31),1+.1*Math.sin(t*27),fl);breathM.uniforms.k.value=Math.min(1,(A.T0-A.T)*5,A.T*5)*(1-.3*uHr.value);const dr=V().subVectors(e,m).normalize();jet(m,dr,19,Math.random()<.5?0xff6a20:0xff9a3a,isTouch?2:4,.3,.75,3);if(Math.random()<dt*16){flash(e,0xff6a20,2.2);scorch(e,1.5);puff(e,0xff7a2a,8,4,.22,.5,-1,2)}
      if((A.bh-=dt)<0&&!S.down&&!S.grab){const px=P.pos.x-m.x,pz=P.pos.z-m.z,al=px*sx+pz*sz,of=Math.abs(px*sz-pz*sx);if(al>0&&al<L+.4&&of<.55+al*.06&&!shield(m.x,m.z,P.pos.x,P.pos.z)){A.bh=.34;hitPlayer(17,{pos:m});puff(P.pos,0xff6a20,8,2,.12,.4,-1)}}
      if(A.T<=0){D.br.visible=false;for(const q of pillars)if(!q.down&&q.hp<=0)crumble(q);heartOpen(A.phase===3?2.6:3.4)}break}
    case'open':D.lean=.18+.05*Math.sin(t*9);if((A.open-=dt)<=0||A.T<=0){A.open=0;D.open=0;say('xsnarl',.9,.5);rest(.7)}break;
    case'smash':if(A.T<.2&&!A.hit){A.hit=1;D.pose='hit'+A.arm;D.quick=20;D.lean=.55;D.tw=0}if(A.T<=0){A.hit=0;const p=V(A.sx,.1,A.sz);play('boom',{p,v:1,rate:.7,gap:0});play('slam',{p,v:.9,rate:.6,gap:0});S.shake=Math.max(S.shake,.4);puff(p,0x6a4a40,40,7,.26,.8,9,2);ring(p,0xff5a20,3,.4);smoke(p,4,0x2a1614,1.6,1.3,.6);pitHit(A.sx,A.sz,2.5,32,8);doing('after',.55)}break;
    case'after':if(A.T<=0)rest();break;
    case'wind':{const o=((want-A.ca)%6.2832+9.4248)%6.2832-3.1416;if(A.T>.32)A.ca+=clamp(o,-3*dt,3*dt);turn(4);if(Math.random()<dt*30)puff(V(z.x+rnd(-1.5,1.5),.2,z.z+rnd(-1.5,1.5)),0xff5a20,1,2,.16,.5,3,3);if(A.T<=0){doing('charge',1.1);A.ch=0;say('scream',.9,.5);play('gust',{p:z.pos,v:.9,rate:.6})}break}
    case'charge':{D.yaw=A.ca;go(mv=13,A.ca);for(const q of pillars)if(!q.down&&Math.hypot(q.x-z.x,q.z-z.z)<2.3){crumble(q);D.gape=.6;heartOpen(3.6);A.st='open';banner('','Stunned');break}if(A.st!=='charge')break;const nx=P.pos.x-z.x,nz=P.pos.z-z.z,n=Math.hypot(nx,nz)||.1;if(!A.ch&&n<2.6&&!S.down){A.ch=1;hitPlayer(34,z);const s=nx*Math.cos(A.ca)-nz*Math.sin(A.ca)>0?1:-1;P.vx+=Math.cos(A.ca)*s*12;P.vz-=Math.sin(A.ca)*s*12;S.shake=.5}if(A.T<=0||pitD(z.x,z.z)>14.2&&A.T<.9){S.shake=Math.max(S.shake,.3);play('boom',{p:z.pos,v:.9,rate:.7,gap:0});rest(1.2)}break}
    case'climb':{const e=A.T0-A.T;D.quick=5;D.H=e<1.2?.2:e<2.4?1.4:2.35;D.free=sst(1.4,3.2,e);D.lean=e<2.8?.45:0;if(e>1.2){const w=want;turn(.9);if(d>6.5)go(1.9,D.yaw)}if(e>3&&!A.c1){A.c1=1;D.pose='roar';D.gape=1;D.wide=1;bellow(1.1);S.shake=.5}if(Math.floor(e*2)!==Math.floor((e-dt)*2)){play('boom',{p:z.pos,v:.7,rate:.6});S.shake=Math.max(S.shake,.22)}if(A.T<=0){A.guard=false;rest(.5)}break}
    case'sink':A.guard=true;D.pose='climb';D.gape=0;D.H=-7;D.hv=2.1;D.wide=0;if(Math.random()<dt*40)puff(V(z.x+rnd(-2,2),.1,z.z+rnd(-2,2)),0x5a3a34,2,2,.2,.7,7,2);if(A.T<=0){doing('out',A.dark?3.1:1.9);S.out=A.dark?2.4:1.2;play('gust',{v:.9,rate:.55,wet:.6,gap:0});play('heart',{v:1,wet:0,gap:0});play('heart',{v:1,wet:0,gap:0,at:.9});play('whisper',{v:1,rate:.5,wet:.5,at:.8,gap:0});if(A.dark){banner('','He put out the lights');A.dark=0}}break;
    case'out':if(A.T<1.15&&!A.o1){A.o1=1;const v=V(P.pos.x+P.vx*.25,0,P.pos.z+P.vz*.25);pitPush(v,1.6);A.sx=v.x;A.sz=v.z;warnRing(v.x,v.z,3,1.12);play('drag',{p:v,v:1,rate:.45,gap:0});play('crack',{p:v,v:.8,rate:.45,gap:0});S.shake=Math.max(S.shake,.2)}if(A.o1&&Math.random()<dt*50)puff(V(A.sx+rnd(-1.6,1.6),.1,A.sz+rnd(-1.6,1.6)),0xff4a18,1,2,.16,.5,4,3);if(A.T<=0){A.o1=0;z.x=A.sx;z.z=A.sz;D.lx=z.x;D.lz=z.z;for(const q of D.tents)q.set=0;D.h=-3;D.H=2.35;D.hv=7;D.free=1;D.yaw=want;pitHit(z.x,z.z,3,34,13);for(const q of pillars)if(!q.down&&Math.hypot(q.x-z.x,q.z-z.z)<2.6)crumble(q);bellow(1.1);sting(.7);S.shake=.6;D.gape=1;D.pose='roar';D.wide=1;const p=V(z.x,.3,z.z);puff(p,0xff6a20,60,9,.28,.9,8,6);puff(p,0x6a4a40,50,8,.34,1,9,5);smoke(p,8,0x2a1410,2.4,1.6,.7);A.guard=false;S.out=0;doing('after',1.1)}break;
    case'die':break;
    default:if(A.T<=0)rest()}
  }
  if(!(D.h<-3)&&A.phase>1&&A.st!=='climb'){for(const q of pillars)if(!q.down){const ax=z.x-q.x,az=z.z-q.z,l=Math.hypot(ax,az)||1;if(l<2.4){z.x=q.x+ax/l*2.4;z.z=q.z+az/l*2.4}}const r=pitD(z.x,z.z)}
  const n=Math.hypot(P.pos.x-z.x,P.pos.z-z.z);if(A.phase>1&&D.h>0&&n<2.5&&!S.grab&&A.st!=='charge'){const k=2.5/(n||1);P.pos.x=z.x+(P.pos.x-z.x)*k;P.pos.z=z.z+(P.pos.z-z.z)*k;pitPush(P.pos,.5)}
  z.pos.set(z.x,0,z.z);D.g.position.set(z.x,0,z.z);z.yaw=D.yaw||0;poseDevil(dt,t);z.up=A.up;return true}
function swipeStart(z){A.arm=Math.random()<.5?0:1;DV.pose='up'+A.arm;DV.quick=8;DV.gape=.6;DV.lean=.12;z.atk=1.25;z.struck=z.struck2=false;z.gl0=0;doing('swipe',1.6);say('xsnarl',1,.55)}
/* ---- the end of him ---- */
function fall_(){const z=A.z,D=DV;A.over='won';A.T=6.5;S.won=true;z.hp=0;z.dead=.001;S.safe=1e9;S.out=0;D.br.visible=false;if(S.grab)letGo(false);for(const q of zeds)if(q.type==='tent'&&!q.dead){q.dead=.001;q.st='dead'}D.pose='roar';D.gape=1;D.open=1;D.wide=1;D.lean=-.25;bellow(1.2);say('scream',1,.34,{at:.8});play('gib',{v:1,rate:.5,gap:0});S.shake=.7;SND.bell();banner('Abaddon falls','')}
function stepEnd(dt){const D=DV,z=A.z,e=6.5-(A.T-=dt),t=S.time;z.g.visible=true;
  if(e<3){if(Math.random()<dt*9){const p=devAt(rnd(-1,1),rnd(.4,3),.6);limbBlood(p,6);flash(p,0xff5a20,2.4);play('gib',{p,v:.8,rate:rnd(.6,.9)});if(S.hor&&Math.random()<.5)meat(p,{x:rnd(-1,1),z:rnd(-1,1)},4,4);S.shake=Math.max(S.shake,.2)}}
  if(e>3&&!A.e1){A.e1=1;const p=devAt(0,1.72,.6);flash(p,0xff7a30,7);puff(p,0xff6a20,130,12,.32,1.4,5,4);ring(V(z.x,.3,z.z),0xff5a20,13,1);SND.big(p);play('bigboom',{v:1,rate:.6,gap:0});S.shake=.8;D.dead_=1;D.heart.visible=false;D.pose='broken';D.gape=.8;D.lean=.7;D.wide=0;D.H=A.phase>1?.3:-.6;D.hv=1.6;for(const q of pillars)crumble(q);if(S.hor){stain('pool',z.x+rnd(-1,1),0,z.z+4,3,{grow:3});for(let i=0;i<5;i++)stain('splat',z.x+rnd(-5,5),0,z.z+rnd(-5,5),rnd(1,2.4))}}
  if(e>4.3){D.H=-7;D.hv=1.1;if(!A.e2){A.e2=1;say('drag',1,.4);say('xgroan',1,.3)}}
  D.fire=0;D.fx.hit.value=Math.max(0,D.fx.hit.value-dt*4);poseDevil(dt,t);for(const m of[D.fx])m.dis.value=0;if(A.T<=0&&A.over==='won'){A.over='done';gameOver()}}
function stepArena(dt){ // takes the place of the rounds
  if(!A)return;S.gap=0;S.toSpawn=0;S.dr=S.turnT=S.jump=S.tollT=S.stormT=1e9;S.oddT=S.oddT??6;if(!S.hor)S.out=Math.max(0,(S.out||0)-dt);
  if(!A.over)A.t+=dt;if(S.down)return;const b=A.z;
  if((A.hb=(A.hb||0)-dt)<0&&!A.over){const q=A.phase===3?.62:A.phase===2?.85:1.15,v=+$('mus').value/100;A.hb=q;if(v){play('drum',{rate:.55,v:.5*v,bus:musG,wet:.2,gap:0});play('drum',{rate:.5,v:.3*v,bus:musG,wet:.2,gap:0,at:q*.28});if((A.hn=(A.hn||0)+1)%8===1)play('chant',{rate:A.phase===3?.62:.5,v:.34*v,bus:musG,wet:.3,gap:0});if(A.hn%8===5)play('cello',{rate:.42,v:.34*v,bus:musG,wet:.2,gap:0})}}
  if((A.wh=(A.wh??14)-dt)<0){A.wh=rnd(9,18);play(pick(['whisper','sob','croak']),{v:S.hor?.5:.25,rate:rnd(.5,.7),pan:rnd(-.9,.9),wet:.7})}
  if(Math.random()<dt*10){const a=rnd(6.28),r=Math.sqrt(Math.random())*3.6;puff(V(PX+Math.sin(a)*r,-1.8,PZ+Math.cos(a)*r),0xff6a20,1,.5,.12,2.2,-1.5,1.6)}}
/* ---- choosing what to carry, and starting ---- */
const KITS={hunter:{name:'The Hunter',col:'#c06bff',say:'Hexbolt and Arcane Lance. Hard, exact shots, and quick feet',slots:['hex','bolt'],perks:['swift','quick']},pyre:{name:'The Pyre',col:'#ff8a3a',say:'Fireball and Wyrmfire. Twice the health, so you can stand close',slots:['fire','wyrm'],perks:['stone','quick']},leech:{name:'The Leech',col:'#ff5a5a',say:'Bone and Blood, and Chain Lightning. The left hand drinks his health',slots:['bone','chain'],perks:['well','stone']}};
function newFight(){const D=DV,z={type:'devil',fiend:1,pk:'fiend',big:true,state:'chase',g:D.g,head:D.neck,pos:V(PX,0,PZ),scale:2.3,t:0,atk:0,stun:0,frz:0,slow:0,burn:0,bd:0,bk:0,kvx:0,kvz:0,vo:.55,dead:0,yaw:0,th:0,gl0:0,pt:0,arms:[],legs:[],parts:[],fx:D.fx,m:D.m,lift:0,bud:0,step:stepDevil,struck:false};z.max=z.hp=PITHP;
  A={z,t:0,phase:1,st:'intro',T:7.4,T0:7.4,guard:true,open:0,n:0,cut:0,dealt:0,floor:z.max*.6,tentHp:2600};Object.assign(D,{H:-7,h:-7,yaw:0,free:0,dead_:0,open:0,open_:0,gape:0,jaw_:0,pose:'rest',lean:0,lean_:0,tw:0,wide:0,wide_:0,fire:0,glow:0,hv:1.7,lx:PX,lz:PZ});D.heart.visible=true;D.g.position.set(PX,0,PZ);{const k=S.hor?1.7:1;D.m.color.setScalar(k);for(const q of[...D.tents,...D.back,...D.strike])q.m.color.setScalar(k)}D.g.visible=true;D.br.visible=false;for(const q of D.tents)q.set=0;D.fx.dis.value=0;D.fx.hit.value=0;D.fx.wnd.value=0;S.arena=A;zeds.push(z)}
const PITHP=52000;
function pitClean(){if(!DV)return;for(const q of DV.strike){q.o.visible=false;q.busy=false}DV.br.visible=false;for(const q of pillars){q.down=false;q.hp=2;q.m.visible=true;q.rub.visible=false}DV.g.position.set(PX,0,PZ);DV.dead_=0;DV.heart.visible=true;DV.free=0;DV.g.visible=true;A=null}
function pitIdle(dt,t){const D=DV;D.H=-1.7+.55*Math.sin(t*.35);D.hv=1.2;D.free=0;D.dead_=0;D.pose='climb';D.gape=Math.max(0,Math.sin(t*.5)-.6);D.yaw=Math.atan2(cam.position.x-PX,cam.position.z-PZ)+Math.sin(t*.3)*.12;D.nod=.12;D.look=0;D.open=0;D.lean=.12;D.wide=.2;D.glow=.3;poseDevil(dt,t)}
async function pitReady(){if(pitRdy)return pitRdy;return pitRdy=(async()=>{const b=$('play'),g=pitBuild();let n=0;for(;;){const t0=performance.now();let r;do r=g.next();while(!r.done&&performance.now()-t0<30);if(r.done)break;n++;if(pitOn)b.textContent='Waking Abaddon'+'.'.repeat(1+(n>>3)%3);await new Promise(q=>setTimeout(q,0))}PITG.visible=true;const v=cam.position.clone();PITG.traverse(o=>{if(o.isMesh)o.frustumCulled_=o.frustumCulled,o.frustumCulled=false});for(const q of DV.strike)q.o.visible=true;DV.br.visible=true;if(!window.__sim){try{R.compile(scene,cam)}catch(e){}}PITG.traverse(o=>{if(o.isMesh)o.frustumCulled=o.frustumCulled_});for(const q of DV.strike)q.o.visible=false;DV.br.visible=false;PITG.visible=pitOn;pitRdy.ok=true})()}
async function enterPit(){if(mode!=='title')return;const was=pitOn;pitOn=true;$('map2').setAttribute('aria-pressed',true);askDread();$('play').disabled=true;await pitReady();if(!pitOn||mode!=='title')return;mapOf(true);askDread()}
function mapOf(on){pitOn=on;if(PITG)PITG.visible=on;if(on)setMap(0)}
function leavePit(){if(!pitOn)return;pitOn=false;if(PITG)PITG.visible=false;pitClean()}
function askKit(){const l=store.get('kit','hunter');$('kits').innerHTML=Object.keys(KITS).map(k=>`<button data-k2="${k}" style="--c:${KITS[k].col}"${k===l?' class="last"':''}><span><b>${KITS[k].name}</b><small>${KITS[k].say}</small></span></button>`).join('');relAt=performance.now();show('kit');$('kit').scrollTop=0;if(locked())document.exitPointerLock()}
function startPit(k){const K=KITS[k]||KITS.hunter;store.set('kit',k);start();S.boss=true;S.gap=0;S.round=0;S.perks=[...new Set([...S.perks,...K.perks])];S.slots=K.slots.map(id=>({id,tier:1}));S.cur=0;S.staff=1;S.runes=Math.min(4,2+up('runes'));S.hp=maxHp();S.mana=maxMana();S.kit=k;P.pitch=.02;tintStaff();hud();newFight();banner('The Pit','Something is awake down there')}
$('kits').onclick=e=>{const b=e.target.closest('[data-k2]');if(b&&performance.now()-relAt>350)startPit(b.dataset.k2)};$('kitback').onclick=()=>toTitle();$('map2').onclick=enterPit;
for(const id of['play','again'])$(id).addEventListener('click',e=>{if(!pitOn)return;e.stopImmediatePropagation();if(pitRdy&&pitRdy.ok||DV&&PITG)askKit()},true);
const clockOf=t=>`${Math.floor(t/60)}:${String(Math.floor(t%60)).padStart(2,'0')}`,pitKey=()=>'pit'+(HR()?'H':'');
function pitOver(){const won=S.won,k=pitKey(),b=store.get(k,null),pc=won?100:Math.min(99,Math.round(100*(1-A.z.hp/A.z.max))),first=won&&!(b&&b.t);S.bonus=won?(first?60:35):Math.round(pc*.12);payRun();const rec=!b||(won?!b.t||A.t<b.t:!b.t&&pc>(b.pc||0));if(rec)store.set(k,won?{t:A.t,pc:100}:{pc});
  $('killer').textContent=won?'He went back down. Nothing else will come up tonight.':S.down?A.phase===1?'You never got him out of the pit':A.phase===2?'He was nearly on his knees':'So close. He is afraid of you now':'';$('stats').innerHTML=[won?[clockOf(A.t),'time to kill him']:[pc+'%','of his health gone'],...(won?[]:[[clockOf(A.t),'time survived']]),[A.cut,A.cut===1?'tentacle severed':'tentacles severed'],['+'+S.paid,S.paid===1?'soul':'souls']].map(([a,l])=>`<div><b>${a}</b>${l}</div>`).join('');$('carried').innerHTML='';$('overh').textContent=won?'Abaddon is dead':PITM.fallen;const n=store.get(k,{});$('best2').textContent=rec?won?'Your fastest kill':'Your best try yet':n.t?`Your fastest kill is ${clockOf(n.t)}`:`Your best try took ${n.pc}% of his health`;show('over');if(locked())document.exitPointerLock();SND.bell()}
"""
# ---- fitting it in ----
r("let mapId=0;const M=()=>MAPS[mapId];","let mapId=0,pitOn=false;const M=()=>pitOn?PITM:MAPS[mapId];")
r("const solidAt=(x,z,y)=>{","const solidAt=(x,z,y)=>{if(pitOn&&begun)return pitSolid(x,z);")
r("const blocksShot=(x,y,z)=>{","const blocksShot=(x,y,z)=>{if(pitOn&&begun)return pitShot(x,y,z);")
r("groundAt=(x,z)=>{","groundAt=(x,z)=>{if(pitOn&&begun)return 0;")
r("function pushOut(p,r,y=p.y){\n","function pushOut(p,r,y=p.y){\n  if(pitOn)return pitPush(p,r);\n")
r("wins.forEach(drawPlanks);S=fresh();setMap(",PIT_ART+PIT_FIGHT+"wins.forEach(drawPlanks);S=fresh();setMap(")
r("WORLDS.forEach((g,k)=>g.visible=k===i)","WORLDS.forEach((g,k)=>g.visible=k===i&&!pitOn)")
r("$('map0').setAttribute('aria-pressed',!i);$('map1').setAttribute('aria-pressed',!!i);askDread();store.set('map',i)}","$('map0').setAttribute('aria-pressed',!i&&!pitOn);$('map1').setAttribute('aria-pressed',!!i&&!pitOn);$('map2').setAttribute('aria-pressed',pitOn);askDread();if(!pitOn)store.set('map',i)}")
r("$('map'+i).onclick=()=>{if(mapId!==i)setMap(i)}","$('map'+i).onclick=()=>{if(pitOn||mapId!==i){leavePit();setMap(i)}}")
r("if(run&&(run.map||0)!==mapId)setMap(run.map?1:0);waiting=false;","if(run&&(pitOn||(run.map||0)!==mapId)){leavePit();setMap(run.map?1:0)}waiting=false;")
r("if(!run&&(!store.get('met',0)","if(!run&&!pitOn&&(!store.get('met',0)")
r("if(S.hor)dressGore();if(!run)banner(","if(S.hor&&!pitOn)dressGore();if(!run&&!pitOn)banner(")
r("$('play').disabled=dread===null;if(!waiting)","$('play').disabled=dread===null||pitOn&&!(pitRdy&&pitRdy.ok);if(pitOn){$('drsay').textContent=dread===null?'Pick Survival or Horror first.':dread?'One fight in the dark, no rounds. You against Abaddon, the thing at the bottom of the pit. Expect blood, sudden noises and worse.':'One fight, no rounds. You against Abaddon, the thing at the bottom of the pit.';if(pitRdy&&pitRdy.ok)$('play').textContent=dread===null?'Survival or Horror?':PITM.go}else if(!waiting)")
r("function toTitle(){wipe();S=fresh();waiting=false;","function toTitle(){wipe();S=fresh();waiting=false;$('kit').hidden=true;")
r("$('play').onclick=()=>start();show('title');askDread()}","$('play').onclick=()=>start();show('title');askDread();if(goodRun(store.get('run',null))){const p=pitOn;boot({});if(p){pitOn=true;mapOf(true)}}}")
r("function wipe(){","function wipe(){pitClean();")
r("stepRound(dt);stepStorm(dt);stepToll(dt);","if(S.arena)stepArena(dt);else{stepRound(dt);stepStorm(dt);stepToll(dt)}")
r("function stepZed(z,dt){\n","function stepZed(z,dt){\n  if(z.fiend){if(z.type==='devil'&&A&&A.over){if(A.over==='won')stepEnd(dt);return true}return z.step(z,dt)}\n")
r("function recoil(z,dt){","function recoil(z,dt){if(z.fiend)return;")
r("function hurt(z,dmg,o={}){\n  if(z.dead)return;","function hurt(z,dmg,o={}){\n  if(z.dead)return;if(z.fiend)return fiendHurt(z,dmg,o);")
r("const L=zeds.filter(z=>!z.dead&&!z.air&&","const L=zeds.filter(z=>!z.dead&&!z.fiend&&!z.air&&")
r("const chest=z=>","const chest=z=>z.type==='devil'?devAt(0,1.72,.7):z.type==='tent'?z.q.J[5].clone():")
r("function spheres(z){","function spheres(z){if(z.type==='devil'){if(DV.h<-3)return[];const o=[];for(const[x,y,q,w,h]of[[0,3.75,.95,.62,1],[0,1.72,.62,.5,DV.open_>.5?1:0],[0,2.1,0,1.25,0],[0,.6,0,.95,0]]){const p=devAt(x,y,q);o.push([p.x,p.y,p.z,w*1.2,h])}return o}if(z.type==='tent'){if(z.st==='crack')return[];return[1,2,3,4,5,6,7].map(i=>{const p=z.q.J[i];return[p.x,Math.max(.25,p.y),p.z,.46-.02*i,0]})}")
r("const pool={}","const pool={fiend:[]}")
r("zeds.find(z=>z.type==='boss'&&!z.dead)","zeds.find(z=>(z.type==='boss'||z.type==='devil'&&z.up)&&!z.dead)")
r("function earn(n){","function earn(n){if(S.arena)return;")
r("store.set('run',null);payRun();\n}\nconst fwd","if(!S.arena){store.set('run',null);payRun()}\n}\nconst fwd")
r("function gameOver(){","function gameOver(){if(S.arena)return pitOver();")
r("const bestLine=","const bestLine=") if "const bestLine=" in s else None
r("function bestLine(){","function bestLine(){if(pitOn){const b=store.get(pitKey(),null);$('best').textContent=b?b.t?`Your fastest kill${HR()?' in Horror':''} is ${clockOf(b.t)}`:`Your best try took ${b.pc}% of his health`:'';return}")
r("function stepTips(){\n","function stepTips(){\n  if(S.arena){if(S.mana<maxMana()*.2)tip1('mana',`Hold ${btn('R','Mana',4)} to refill your mana quickly`);return}\n")
r("torches.filter(o=>!o.off)","(pitOn&&pitT.length>3?pitT:torches).filter(o=>!o.off)")
r("for(const o of torches){const d=o.p","for(const o of pitOn?pitT:torches){const d=o.p")
r("cam.rotation.set(.19,-.1+a,0)}","cam.rotation.set(pitOn?.1:.19,-.1+a+(pitOn?.2:0),0);if(pitOn&&DV&&PITG.visible)pitIdle(dt,clock)}")
r("c.setHex(mapId?0x05080e:0x0a0406);","c.setHex(pitOn?0x120304:mapId?0x05080e:0x0a0406);")
r("((HR()?Math.min(.1,","((HR()?pitOn?.026:Math.min(.1,")
r("$('relic').hidden=m!=='relic';","$('relic').hidden=m!=='relic';$('kit').hidden=m!=='kit';$('mapb').hidden=pitOn;document.body.classList.toggle('pit',pitOn&&(m==='play'||m==='pause'));")
r("function mapView(v){","function mapView(v){if(pitOn)v=false;")
r("mode==='relic'?.8:.15","mode==='relic'||mode==='kit'?.8:.15")
r("aria-pressed=\"false\">Winterhold</button></div>","aria-pressed=\"false\">Winterhold</button><button id=\"map2\" class=\"quiet\" aria-pressed=\"false\">The Arena</button></div>")
r("<section class=\"screen solid\" id=\"win\" hidden>","""<section class="screen solid" id="kit" hidden>
  <h2>Choose what you carry down</h2>
  <p>One fight. Your upgrades come with you, and nothing here touches a saved run.</p>
  <div id="kits"></div>
  <div class="row"><button id="kitback" class="quiet">Back</button></div>
</section>
<section class="screen solid" id="win" hidden>""")
import re as _re
i=s.index("#relics{display:grid");j=s.index("</style>",i);b=s[i:j]
b=_re.sub(r"#relics\b",":is(#relics,#kits)",b);b=_re.sub(r"#relic\b(?!s)",":is(#relic,#kit)",b);s=s[:i]+b+"body.pit :is(#ess,#round,.saved){display:none}#kits .last{box-shadow:inset 0 0 0 3px var(--c)}"+s[j:]
r("window.gravewick={","window.gravewick={get A(){return A},get DV(){return DV},pillars,PITM,KITS,enterPit,leavePit,startPit,pitReady,get pitOn(){return pitOn},poseDevil,sprout,begin,heartOpen,")
r("S.hp-=S.hor?Math.min(62,d*1.3):d;","if(S.arena)d*=1.2;S.hp-=S.hor?Math.min(62,d*1.3):d;")
r("  if(mode==='shop'&&hit(1)){closeShop();return}","  if(mode==='shop'&&hit(1)){closeShop();return}\n  if(mode==='kit'&&hit(1)){toTitle();return}")
