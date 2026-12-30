# ---- STANDING ON THEIR OWN FEET: legs with knees, planted steps, cloth that follows the legs. And the Cinderworks put in order ----
# which part is a leg (1) and which is a robed body (2), so the shader can bend knees and move cloth
r("const carve=[],lod=async(fn,lo,hi,st,sway)=>{const far=sculpt(fn,lo,hi,st*1.95,sway,.003),g=[far,far,sculpt(fn,lo,hi,st*3.3,sway,.007)];carve","""const lgOf=(q,v)=>{if(v)q.setAttribute('lg',new T.BufferAttribute(new Uint8Array(q.attributes.position.count).fill(v),1));return q};
const carve=[],lod=async(fn,lo,hi,st,sway)=>{const lg=fn===legF?1:sway===hang?2:0,far=lgOf(sculpt(fn,lo,hi,st*1.95,sway,.003),lg),g=[far,far,lgOf(sculpt(fn,lo,hi,st*3.3,sway,.007),lg)];g.lg=lg;carve""")
r("const g=j[0];g[0]=r.value;","const g=j[0];g[0]=lgOf(r.value,g.lg);")
KNEE="""attribute float lg;uniform vec4 kn,skz;uniform float hem;
vec3 rox(vec3 p,float a){float c=cos(a),s=sin(a);return vec3(p.x,c*p.y-s*p.z,s*p.y+c*p.z);}
vec3 legN(vec3 n,vec3 p){if(lg<.5||lg>1.5)return n;vec2 k=determinant(mat3(modelMatrix))<0.?kn.zw:kn.xy;return rox(n,k.x*(1.-smoothstep(-.34,-.2,p.y))+k.y*(1.-smoothstep(-.55,-.47,p.y)));}
vec3 legP(vec3 p){if(lg<.5)return p;if(lg<1.5){vec2 k=determinant(mat3(modelMatrix))<0.?kn.zw:kn.xy;vec3 A=vec3(0.,-.52,-.012),K=vec3(0.,-.27,.0);p=rox(p-A,k.y*(1.-smoothstep(-.55,-.47,p.y)))+A;return rox(p-K,k.x*(1.-smoothstep(-.34,-.2,p.y)))+K;}
if(p.y<.8&&hem>0.){float t=clamp((.8-p.y)/.38,0.,1.),u=clamp((.42-p.y)/.3,0.,1.),y=p.y;vec2 q=mix(skz.xy,skz.zw,smoothstep(-.1,.1,p.x));float L=mix(q.x*t,q.y,u);float g=sign(L),d=abs(L),e=p.z*g;p.z+=g*mix(d*.3,max(d*.3,(d+.1-e)*.82),smoothstep(-.12,.1,e));p.y+=hem*.3*max(0.,.5-y)+abs(L)*.22*u;}return p;}
"""
r("uniform vec3 bend;uniform float jaw;attribute vec3 knd;varying vec3 vK;varying float vTear;\n","uniform vec3 bend;uniform float jaw;attribute vec3 knd;varying vec3 vK;varying float vTear;\n"+KNEE)
r("objectNormal=zb(position.y)*objectNormal;\n#endif","objectNormal=zb(position.y)*objectNormal;\nobjectNormal=legN(objectNormal,position);\n#endif")
r("else if(position.y>.84)transformed=zb(position.y)*(position-vec3(0.,1.,0.))+vec3(0.,1.,0.);","else if(position.y>.84)transformed=zb(position.y)*(position-vec3(0.,1.,0.))+vec3(0.,1.,0.);else transformed=legP(position);")
r("s.uniforms.bend=spine.u;s.vertexShader='uniform vec3 bend;\\n'+","Object.assign(s.uniforms,{bend:spine.u.bend,kn:spine.u.kn,skz:spine.u.skz,hem:spine.u.hem});s.vertexShader=`uniform vec3 bend;\n"+KNEE+"`+")
r("+vec3(0.,1.,0.);}`)};","+vec3(0.,1.,0.);}else transformed=legP(position);`)};")
r("bend:{value:V()},jaw:{value:0},wnd:{value:0},seed:{value:Math.random()},hide:{value:V(1,0,0)}},m=stuff(","bend:{value:V()},kn:{value:new T.Vector4()},skz:{value:new T.Vector4()},hem:{value:0},jaw:{value:0},wnd:{value:0},seed:{value:Math.random()},hide:{value:V(1,0,0)}},m=stuff(")
r("if(!dog){const u=m.fx.bend,A=z.tor","if(!dog){if(type!=='garg'&&type!=='wraith'){m.fx.hem.value=1;z.walks=1;z.wd2=type==='bloat'?.125:BIG[type]?.115:.1;legRest(z)}const u=m.fx,A=z.tor")
r("z.body.customDepthMaterial=dm}","z.body.customDepthMaterial=dm;if(z.walks)for(const l of z.legs)l.customDepthMaterial=dm}")
# the walk itself
r("function makeZed(type){","""/* ---- walking. A foot that is down stays where it was put, the knees take up the rest, and the weight goes from one side to the other ---- */
const LEG=1.22,HIPY=.757,TH=.29*LEG,SH=.25*LEG,ANK=.122,REACHL=(TH+SH)*.985;
function legRest(z){z.legs.forEach((l,i)=>{l.scale.set(i?-LEG:LEG,LEG,LEG);l.position.set(i?z.wd2:-z.wd2,HIPY,0);l.rotation.set(0,0,0)});z.fx.kn.value.set(0,0,0,0);z.fx.skz.value.set(0,0,0,0);z.body.position.x=0;z.gx=null;z.stepV=0;z.hd=0;z.gs=0;z.stepX=0;z.stepZ=1}
// out of step: grabbed, kneeling, rising, frozen in place. The legs come back under it
function legEase(z,dt){const q=Math.min(1,dt*7);z.legs.forEach((l,i)=>{l.rotation.x*=1-q;l.rotation.z*=1-q;l.position.x+=((i?z.wd2:-z.wd2)-l.position.x)*q;l.position.y+=(HIPY-l.position.y)*q;l.position.z*=1-q});z.fx.kn.value.multiplyScalar(1-q);z.fx.skz.value.multiplyScalar(1-q);z.body.position.x*=1-q;z.gx=null;z.stepV=0}
const footA=[0,0,0,0];
const TOE=.17,rollF=a=>TOE*(1-Math.cos(a))+ANK*Math.sin(a),rollU=a=>ANK*Math.cos(a)+TOE*Math.sin(a); // the heel comes up around the toe, and the toe stays put
function footAt(p,duty,D,f0,run,lame,lv){ // where one ankle is along its step: forward, up, and how far the toes point down
  const h0=(lame?.25:.7)*lv;
  if(p<duty){const k=p/duty,a=h0*sst(.55,1,k);footA[0]=f0-D*k+rollF(a);footA[1]=rollU(a);footA[2]=a-.2*(1-sst(0,.16,k))*(lame?0:1)*lv}
  else{const k=(p-duty)/(1-duty),e=k*k*(3-2*k),b=f0-D+rollF(h0);footA[0]=b+(f0-b)*e;footA[1]=ANK+(rollU(h0)-ANK)*(1-e)+Math.sin(Math.PI*k)*(lame?.03:.085+.1*run)*lv;footA[2]=lame?h0*(1-k*k):h0*(1-sst(0,.6,k))-.2*sst(.6,1,k)*lv}}
function stride(z,dt,lim,bad,extra=0){
  const s=z.scale,fat=z.type==='bloat',big=z.big;let go=0;
  if(z.gx!=null){const mx=z.pos.x-z.gx,mz=z.pos.z-z.gz,m=Math.hypot(mx,mz),sn=Math.sin(z.yaw),cs=Math.cos(z.yaw);if(m<Math.max(.4,dt*14)){go=m/s;if(m>1e-5){const c=Math.min(1,m*9);z.stepX+=((mx*cs-mz*sn)/m-z.stepX)*c;z.stepZ+=((mx*sn+mz*cs)/m-z.stepZ)*c;const l=Math.hypot(z.stepX,z.stepZ);if(l>.05){z.stepX/=l;z.stepZ/=l}else z.stepZ=1}}let a=z.yaw-z.gyaw;a=Math.abs(Math.atan2(Math.sin(a),Math.cos(a)));if(a<1)go=Math.max(go,a*.16)}
  z.gx=z.pos.x;z.gz=z.pos.z;z.gyaw=z.yaw;go+=extra*dt;const v=z.stepV+=(Math.min(7,Math.abs(go)/Math.max(dt,1e-4))-z.stepV)*Math.min(1,dt*7);
  const D=clamp(.3+.27*v,.3,.7)*(fat?.86:1),duty=clamp(.69-.075*v,.36,.68),cyc=D/duty,run=clamp((v-2.4)/2,0,1),lv=sst(.03,.4,v);
  const ph=z.ph+=go/cyc*6.2832,u=ph/6.2832,W=Math.sin(ph)*lv+Math.sin(z.t*.8+z.ch.h*20)*.45*(1-lv),sway=(fat?.075:big?.05:.034)*(1-run*.7),roll=(fat?.085:big?.04:.045)*(1-run*.6)*W;
  const bx=-W*sway,k=z.fx.kn.value,q=z.fx.skz.value,F=[];let hip=HIPY-.022-.03*run;
  for(let i=0;i<2;i++){const p=((u+i*.5)%1+1)%1,b=i===bad,du=duty*(b?1-.24*lim:1);footAt(p,du,D*du/duty,D*(.5-(b?.26*lim:0)),run,b&&lim>.25,lv);F.push([footA[0]*z.stepZ,footA[1],footA[2]*Math.max(0,z.stepZ),footA[0]*z.stepX]);if(p<du)hip=Math.min(hip,footA[1]+Math.sqrt(Math.max(.05,REACHL*REACHL-(Math.abs(footA[0])+.03)**2)))}
  z.hd+=(HIPY-hip-z.hd)*Math.min(1,dt*24);const H=HIPY-z.hd,mxs=Math.min(1,dt*20);
  for(let i=0;i<2;i++){const l=z.legs[i],w=i?z.wd2:-z.wd2,hx=bx+w-roll*H,hy=H-roll*w*-1,dy=hy-F[i][1],dz=F[i][0]-.03,X=w*(fat?1.12:1)+F[i][3]-hx,d=clamp(Math.hypot(dy,dz,X),.2,TH+SH-.002),be=Math.acos(clamp((TH*TH+d*d-SH*SH)/(2*TH*d),-1,1)),kf=Math.PI-Math.acos(clamp((TH*TH+SH*SH-d*d)/(2*TH*SH),-1,1)),rz=Math.asin(clamp(X/(d*Math.cos(be)),-.7,.7)),tf=Math.atan2(dz,dy)+Math.atan2(Math.sin(be),Math.cos(be)*Math.cos(rz));
    l.position.set(hx,hy,.03);l.rotation.set(-tf,0,rz);const a=F[i][2]+tf-kf,kz=.03+TH*Math.sin(tf),az=F[i][0];if(i){k.z=kf;k.w=a;q.z+=(kz-q.z)*mxs;q.w+=(az*.9-q.w)*mxs}else{k.x=kf;k.y=a;q.x+=(kz-q.x)*mxs;q.y+=(az*.9-q.y)*mxs}}
  z.gs=1;z.body.position.x=bx;z.body.position.y=-z.hd;z.body.rotation.z=roll;return{W,F:Math.cos(ph-.3)*lv*z.stepZ,run,lv,ph}}
function makeZed(type){""")
r("z.tor.rotation.set(0,0,0);z.ch={","z.tor.rotation.set(0,0,0);if(z.walks)legRest(z);z.ch={")
# in step: distance walked drives the phase
r("ph0=z.ph,ph=z.ph+=(z.stun>0?0:dt)*(2+mv*2.1),sw=","ph0=z.ph,G=z.walks&&!z.crawl?stride(z,dt,z.big?.12:z.ch.lm*(1-clamp((mv-2.6)/2,0,1)*.65),z.ch.lp,z.state==='climb'?1.3:0):null,ph=G?G.ph:z.ph+=(z.stun>0?0:dt)*(2+mv*2.1),sw=G?G.lv:")
r("""  for(let i=0;i<2;i++){const q=i?Math.sin(ph+3.1416+lim*.6):s0,b=i===bad;""","""  if(!G)for(let i=0;i<2;i++){const q=i?Math.sin(ph+3.1416+lim*.6):s0,b=i===bad;""")
r("  z.body.position.y=-.03*sw*(.5+.5*Math.cos(ph*2))-.045*sw*Math.max(0,drop);z.body.rotation.x=.05;z.body.rotation.z=s0*.04+drop*.05;","  if(G){z.body.position.y-=.03*sw*Math.max(0,drop);z.body.rotation.x=.05;z.body.rotation.z+=drop*.03*sw;if(z.type==='bloat')z.body.scale.y=1+.022*sw*Math.sin(ph*2+1)}else{z.body.position.y=-.03*sw*(.5+.5*Math.cos(ph*2))-.045*sw*Math.max(0,drop);z.body.rotation.x=.05;z.body.rotation.z=s0*.04+drop*.05}const fw=G?-G.F:s0;")
r("twi=ch.tw+s0*.13*sw+","twi=ch.tw+fw*(G?.15+.08*run:.13*sw)+")
r("rol=drop*.13+ch.sd*.45","rol=drop*.13+(G?-z.body.rotation.z*.75:0)+ch.sd*.45")
r("+Math.sin(ph+(i?0:3.1416))*.3*sw*(1-up*.7)","+(G?G.F*(i?-1:1)*(.34+.25*run):Math.sin(ph+(i?0:3.1416))*.3*sw)*(1-up*.7)")
r("g.rotation.z=s0*.02;if(z.arm&&z.big","g.rotation.z=G?0:s0*.02;if(z.arm&&z.big")
r("if(!z.dead)recoil(z,dt);return true}","if(!z.dead){if(z.walks&&!z.gs&&!z.crawl)legEase(z,dt);z.gs=0;recoil(z,dt)}return true}")
r("p.z+(hsV.z*cs-hsV.x*sn)*s","p.z+(hsV.z*cs-(hsV.x+z.body.position.x)*sn)*s")
r("p.x+(hsV.x*cs+hsV.z*sn)*s","p.x+((hsV.x+z.body.position.x)*cs+hsV.z*sn)*s")
# the silent crowd and the ones glimpsed running walk the same way
r("z.legs.forEach((l,i)=>{l.rotation.x=(i?-s:s)*-sw*(i===ch.lp?1-ch.lm*.5:1);l.rotation.z=(i?1:-1)*.04});z.body.position.y=-.03*sw*(.5+.5*Math.cos(ph*2));z.body.rotation.set(.05,0,s*.03*(mv?1:.2));","z.body.rotation.set(.05,0,0);if(z.walks){z.ph=ph;stride(z,dt,ch.lm,ch.lp);z.gs=0}")
r("ph=z.ph+=dt*(1.2+mv*2.6),s=Math.sin(ph)","ph=z.ph+=z.walks?0:dt*(1.2+mv*2.6),s=Math.sin(ph)")
r("z.legs.forEach((l,i)=>{l.rotation.x=Math.sin(q.t*17+i*3.14)*1.05});","if(z.walks){z.t+=dt;stride(z,dt,0,0);z.gs=0}")
r("put(G.leg,-.095,.62,0,w,-.12,-.16);put(G.leg,.095,.62,0,w,.2,.1);","put(G.leg,-.1,HIPY,0,w,-.12,-.16);put(G.leg,.1,HIPY,0,w,.2,.1);for(const o of L.slice(-2))o.scale.setScalar(LEG);")
# ---- the Cinderworks ----
# the slag heap outside is laid cell by cell, so it can never come through a floor
i=s.index("{const n=56,g=new T.PlaneGeometry(130,130,n,n)");j=s.index("const fp=[]",i)
s=s[:i]+"""{const n=66,g=new T.PlaneGeometry(132,132,n,n).rotateX(-Math.PI/2),p=g.attributes.position,ix=[];for(let i=0;i<p.count;i++){const X=p.getX(i)-36,Z=p.getZ(i)-14,h=hill(X0+X,Z,2);p.setX(i,X+X0);p.setZ(i,Z);p.setY(i,h-.05-(h<.02?.25:0)+(X<-6||Z<-6?(fbm(X*.1+9,Z*.1+9,64,3)-.5)*3.2*sst(0,14,Math.max(-X-6,-Z-6))*Math.min(1,h):0))}
    for(let a=0;a<g.index.count;a+=6){let x=1e9,z=1e9;for(let k=0;k<6;k++){const v=g.index.getX(a+k);x=Math.min(x,p.getX(v));z=Math.min(z,p.getZ(v))}const cx=at(x+1),cz=at(z+1);if(cx>=OW&&cx<GW&&cz>=0&&cz<GH&&kind[I(cx,cz)])continue;for(let k=0;k<6;k++)ix.push(g.index.getX(a+k))}g.setIndex(ix);g.computeVertexNormals();const m=addM(bake([[g,'#2c241b']]),stuff({scale:.4,wear:1,bump:.14,rough:.97}),null,false);m.receiveShadow=true}
  """+s[j:]
# the bells were turned inside out
r("[3.5,.18],[3.42,.02],[3.1,.05]].map(a=>new T.Vector2(...a))).getPoints(50),48)","[3.5,.18],[3.42,.02],[3.1,.05]].reverse().map(a=>new T.Vector2(...a))).getPoints(50),48)")
r("[.74,.3],[1,.06],[.95,0]].map(","[.74,.3],[1,.06],[.95,0]].reverse().map(")
r("X0+20+a*3.7,.75,58,0,0,0,.12,1.2,7.4]","X0+20+a*3.7,.4,58,0,0,0,.12,.5,7.4]")
r("X0+20,.75,58+a*3.7,0,0,0,7.4,1.2,.12]","X0+20,.4,58+a*3.7,0,0,0,7.4,.5,.12]")
# nothing to drink in a doorway, and no table under a book
r("['phoenix',OW+11,15.0,1,0]","['phoenix',OW+4,12,0,-1]")
r("['stone',OW+25,16,1,0]","['stone',OW+25,11,1,0]")
r("[[2,17],[3,17],[10,17],[31,12],[31,13]]","[[8,18],[9,18],[11,12],[31,12],[31,13]]")
r("window.gravewick={","window.gravewick={props,stride,")
# what the clear running lane had pushed on top of something you use
r("prop('tree',10,11,6);prop('tree',23,11,6);","prop('tree',10,3,6);prop('tree',23,3,6);")
r("[23,.5,11,-.3,-.75]","[23,.5,3,-.3,.75]")
r("[mid(23)-.3,.5,mid(11)-.75]","[mid(23)-.3,.5,mid(3)+.75]")
r("[2,22],[31,22],[22,8],[2,8],[25,11]","[2,22],[26,22],[22,8],[2,3],[25,11]")
r("['pew',1,[[3,9],[8,9],[3,11],[8,11]]]","['pew',1,[[3,9],[3,11],[8,11]]]")
# the tap hole the first channel runs from is built into the wall, not hung on it
i=s.index("ir.push([box,'#3b322b',WX+24.6,1.1,40.3,.5,0,0,1.9,.24,1.5]");j=s.index("addM(bake(ir),ironM);",i)
s=s[:i]+"for(const a of[-1,1])ir.push([box,'#4b3c32',WX+24.6+a*.95,.95,40.2,0,0,0,.42,1.9,.5]);ir.push([box,'#4b3c32',WX+24.6,1.95,40.2,0,0,0,2.6,.36,.56],[box,'#5b483a',WX+24.6,2.2,40.16,0,0,0,2.9,.16,.44],[box,'#0c0705',WX+24.6,.9,40.05,0,0,0,1.5,1.8,.16],[box,'#3b322b',WX+24.6,.2,40.34,.62,0,0,1.44,.12,.62]);for(let n=0;n<5;n++)ir.push([ball,'#75604e',WX+23.6+n*.5,1.95,40.5,0,0,0,.055]);"+s[j:]
# the grain of a plank runs along the plank, whichever way it lies
r("  for(let[g,col,x=0,y=0,z=0,rx=0,ry=0,rz=0,sx=1,sy=sx,sz=sx]of parts){\n","  const X_=[];for(let[g,col,x=0,y=0,z=0,rx=0,ry=0,rz=0,sx=1,sy=sx,sz=sx]of parts){\n    const ax=g!==box?V(0,1,0):sx>sy&&sx>=sz?V(1,0,0):sz>sy&&sz>sx?V(0,0,1):V(0,1,0);ax.applyEuler(new T.Euler(rx,ry,rz));\n")
r("K.push(r,gg,b)}\n","K.push(r,gg,b);X_.push(ax.x*127,ax.y*127,ax.z*127)}\n")
r("o.setAttribute('color',new T.Float32BufferAttribute(K,3));return o;\n}\nconst WORLDS","o.setAttribute('color',new T.Float32BufferAttribute(K,3));o.setAttribute('gax',new T.BufferAttribute(new Int8Array(X_),3,true));return o;\n}\nconst WORLDS")
r("woodM=stuff({tex:woodT,","woodM=stuff({def:'WOOD',tex:woodT,")
r("varying vec3 vOP,vON;uniform float uT;\n","varying vec3 vOP,vON;uniform float uT;\n#ifdef WOOD\nattribute vec3 gax;varying vec3 vAx;\n#endif\n")
r("vOP=(instanceMatrix*vec4(position,1.)).xyz;vON=mat3(instanceMatrix)*normal;\n#endif","""vOP=(instanceMatrix*vec4(position,1.)).xyz;vON=mat3(instanceMatrix)*normal;
#endif
#ifdef WOOD
vAx=gax;
#ifdef USE_INSTANCING
{vec3 a=instanceMatrix[0].xyz,b=instanceMatrix[1].xyz,c=instanceMatrix[2].xyz;float la=dot(a,a),lb=dot(b,b),lc=dot(c,c);vAx=la>lb*1.02&&la>=lc?a:lc>lb*1.02&&lc>la?c:mat3(instanceMatrix)*(dot(gax,gax)>.1?gax:vec3(0.,1.,0.));}
#endif
if(dot(vAx,vAx)<.01)vAx=vec3(0.,1.,0.);
#endif""")
r("varying vec3 vOP,vON;uniform sampler2D dt;uniform vec4 dp;\n","varying vec3 vOP,vON;uniform sampler2D dt;uniform vec4 dp;\n#ifdef WOOD\nvarying vec3 vAx;\n#endif\n")
r("vec4 dq=tri(vOP*dp.x,normalize(vON));","""
#ifdef WOOD
vec3 gA=normalize(vAx),g1=normalize(cross(gA,abs(gA.y)<.8?vec3(0.,1.,0.):vec3(1.,0.,0.))),g2=cross(gA,g1),gn=normalize(vON);
vec4 dq=tri(vec3(dot(vOP,g1),dot(vOP,gA),dot(vOP,g2))*dp.x,vec3(dot(gn,g1),dot(gn,gA),dot(gn,g2)));
#else
vec4 dq=tri(vOP*dp.x,normalize(vON));
#endif""")
r("p.z%2?'#6f5a34':'#4d5a48'","p.z%2?'#54432a':'#3d4a3e'")
