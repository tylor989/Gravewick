# ---- FEET THAT STAY PUT, FOUR-LEGGED WALKING, NEW HOUNDS AND WOLVES, AND THE DEVIL REBUILT ----
def span(a,b,new):
    global s
    assert s.count(a)==1,('span start',s.count(a),a[:60])
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ---- a planted foot is pinned to the floor itself, so stopping, turning or being shoved cannot drag it
r("const footA=[0,0,0,0];","""const footA=[0,0,0,0,0];
// how far it has come since the last frame, in its own size
function pace(z,dt,extra){const s=z.scale;let go=0;
  if(z.gx!=null){const mx=z.pos.x-z.gx,mz=z.pos.z-z.gz,m=Math.hypot(mx,mz),sn=Math.sin(z.yaw),cs=Math.cos(z.yaw);if(m<Math.max(.4,dt*14)){go=m/s;if(m>1e-5){const c=Math.min(1,m*9);z.stepX+=((mx*cs-mz*sn)/m-z.stepX)*c;z.stepZ+=((mx*sn+mz*cs)/m-z.stepZ)*c;const l=Math.hypot(z.stepX,z.stepZ);if(l>.05){z.stepX/=l;z.stepZ/=l}else z.stepZ=1}}else z.fp=null;let a=z.yaw-z.gyaw;a=Math.abs(Math.atan2(Math.sin(a),Math.cos(a)));if(a<1)go=Math.max(go,a*.16)}else z.fp=null;
  z.gx=z.pos.x;z.gz=z.pos.z;z.gyaw=z.yaw;go+=extra*dt;z.stepV+=(Math.min(7,Math.abs(go)/Math.max(dt,1e-4))-z.stepV)*Math.min(1,dt*7);return go}
// where foot i really is: x and f are where the step would like it, down says it is on the floor, left how much of the last footprint is still in the swing
const pinA=[0,0];
function pin(z,i,x,f,down,left,far=.3){const F=z.fp||(z.fp=[]),q=F[i]||(F[i]={on:0,x:0,z:0,lx:0,lz:0,ox:0,oz:0}),c=Math.cos(z.yaw)*z.scale,n=Math.sin(z.yaw)*z.scale,s2=z.scale*z.scale;
  if(down){if(!q.on){q.on=1;q.x=z.pos.x+x*c+f*n;q.z=z.pos.z-x*n+f*c}const a=q.x-z.pos.x,b=q.z-z.pos.z;let lx=(a*c-b*n)/s2,lz=(a*n+b*c)/s2;const ex=lx-x,ez=lz-f,e=Math.hypot(ex,ez);if(e>far){const k=far/e;lx=x+ex*k;lz=f+ez*k;q.x=z.pos.x+lx*c+lz*n;q.z=z.pos.z-lx*n+lz*c}q.lx=lx;q.lz=lz;pinA[0]=lx;pinA[1]=lz}
  else{if(q.on){q.on=0;q.ox=q.lx-x;q.oz=q.lz-f}pinA[0]=x+q.ox*left;pinA[1]=f+q.oz*left}}""")
r("footA[2]=a-.2*(1-sst(0,.16,k))*(lame?0:1)*lv}","footA[2]=a-.2*(1-sst(0,.16,k))*(lame?0:1)*lv;footA[3]=rollF(a);footA[4]=0}")
r("h0*(1-sst(0,.6,k))-.2*sst(.6,1,k)*lv}}","h0*(1-sst(0,.6,k))-.2*sst(.6,1,k)*lv;footA[3]=rollF(h0)*(1-e);footA[4]=1-e}}")
span("const s=z.scale,fat=z.type==='bloat',big=z.big;let go=0;","\n  const D=clamp(.3+.27*v","const fat=z.type==='bloat',big=z.big,go=pace(z,dt,extra),v=z.stepV;")
r("F.push([footA[0]*z.stepZ,footA[1],footA[2]*Math.max(0,z.stepZ),footA[0]*z.stepX]);if(p<du)hip=Math.min(hip,footA[1]+Math.sqrt(Math.max(.05,REACHL*REACHL-(Math.abs(footA[0])+.03)**2)))}",
"const B=footA[0]-footA[3],w0=(i?z.wd2:-z.wd2)*(fat?1.12:1);pin(z,i,w0+B*z.stepX,B*z.stepZ,p<du,footA[4]);const lz=pinA[1]+footA[3]*z.stepZ,lx=pinA[0]+footA[3]*z.stepX;F.push([lz,footA[1],footA[2]*Math.max(0,z.stepZ),lx]);if(p<du)hip=Math.min(hip,footA[1]+Math.sqrt(Math.max(.05,REACHL*REACHL-(Math.abs(lz)+.03)**2-(lx-w0)**2)))}")
r("X=w*(fat?1.12:1)+F[i][3]-hx,","X=(F[i][3]-hx)*Math.max(.2,dy)/(Math.max(.2,dy)+ANK*.8),")
# ---- four legs, each with two joints the shader bends, and a paw that rolls over its toes
DP="""vec3 dogP(vec3 p,inout vec3 n){bool h=lg>4.5;vec2 k=lg<3.5?kn.xy:lg<4.5?kn.zw:lg<5.5?skz.xy:skz.zw;vec3 J=h?vec3(0.,-.2,.085):vec3(0.,-.215,-.055),H=h?vec3(0.,-.375,-.085):vec3(0.,-.43,0.);float a=k.y*(1.-smoothstep(H.y-.022,H.y+.022,p.y)),b=k.x*(1.-smoothstep(J.y-.05,J.y+.05,p.y));n=rox(rox(n,a),b);return rox(rox(p-H,a)+H-J,b)+J;}
"""
assert s.count("vec3 legN(vec3 n,vec3 p){if(lg<.5||lg>1.5)return n;")==2
s=s.replace("vec3 legN(vec3 n,vec3 p){if(lg<.5||lg>1.5)return n;",DP+"vec3 legN(vec3 n,vec3 p){if(lg>2.5){dogP(p,n);return n;}if(lg<.5||lg>1.5)return n;")
assert s.count("vec3 legP(vec3 p){if(lg<.5)return p;")==2
s=s.replace("vec3 legP(vec3 p){if(lg<.5)return p;","vec3 legP(vec3 p){if(lg<.5)return p;if(lg>2.5){vec3 n=vec3(0.);return dogP(p,n);}")
r("function makeZed(type){","""/* ---- on four legs ---- */
const DHIP=.56,DG4=[[-.105,.31],[.105,.31],[-.095,-.46],[.095,-.46]],DJ=[{a:[-.215,-.055],b:[-.43,0],c:[-.56,.07],e:1},{a:[-.2,.085],b:[-.375,-.085],c:[-.56,.05],e:-1}],turnOf=(y,z)=>Math.atan2(-z,-y);
for(const j of DJ){j.l1=Math.hypot(...j.a);j.l2=Math.hypot(j.b[0]-j.a[0],j.b[1]-j.a[1]);j.p1=turnOf(...j.a);j.p2=turnOf(j.b[0]-j.a[0],j.b[1]-j.a[1]);j.vy=j.b[0]-j.c[0];j.vz=j.b[1]-j.c[1];j.R=(j.l1+j.l2)*.985}
function legGeo(base,id){const o=[],m=[];for(let i=0;i<3;i++)Object.defineProperty(o,i,{get(){const b=base[i];if(m[i]&&m[i].b===b)return m[i].q;const q=new T.BufferGeometry();for(const k in b.attributes)if(k!=='lg')q.setAttribute(k,b.attributes[k]);q.setIndex(b.index);lgOf(q,id);q.boundingSphere=new T.Sphere(V(0,-.28,0),.62);m[i]={b,q};return q}});return o}
function dogRest(z){z.legs.forEach((l,i)=>{l.position.set(DG4[i][0],DHIP,DG4[i][1]);l.rotation.set(0,0,0)});z.fx.kn.value.set(0,0,0,0);z.fx.skz.value.set(0,0,0,0);z.gx=null;z.fp=null;z.stepV=0;z.stepX=0;z.stepZ=1;z.hd=0;z.up4=0;z.gl4=0}
const setK=(z,i,a,b)=>{const k=i<2?z.fx.kn.value:z.fx.skz.value;if(i%2){k.z=a;k.w=b}else{k.x=a;k.y=b}};
// the walk of a dog: a trot when it circles, a gallop when it comes for you. crouch lowers it, tip leans it, air is for a leap
function prowl(z,dt,crouch,tip,air){
  const go=pace(z,dt,0),v=z.stepV,S_=clamp(.15+.075*v,.15,.52),duty=clamp(.62-.066*v,.27,.6),ph=z.ph+=(z.stun>0&&go<1e-4?0:go/(S_/duty)*6.2832),u=ph/6.2832,lv=sst(.05,.6,v);
  const g=z.gl4+=(sst(3,4.4,v)-z.gl4)*Math.min(1,dt*5),q=z.up4+=((air?1:0)-z.up4)*Math.min(1,dt*(air?14:9));if(q>.25)z.fp=null;
  const O=[0,.5-.36*g,.5+.12*g,.5*g],bp=tip+Math.sin(ph)*.13*g*(1-q)+Math.sin(ph*2)*.012*lv*(1-g),by=-crouch-z.hd+(Math.sin(ph*2+1)*.012*(1-g)+Math.cos(ph*2-5)*.026*g)*lv*(1-q)+Math.sin(z.t*2.4)*.006*(1-lv),c=Math.cos(bp),n=Math.sin(bp);
  z.body.rotation.x=bp;z.body.position.y=by;let need=0;
  for(let i=0;i<4;i++){const l=z.legs[i],J=DJ[i>>1],h=DG4[i],p=((u+O[i])%1+1)%1,on=p<duty,HY=c*DHIP-n*h[1]+by,HZ=n*DHIP+c*h[1];let f,y=0,a,left=0;const f0=S_*(i<2?.52:.5),x0=h[0]*(1-.3*g);
    if(on){const k=p/duty;f=f0-S_*k;a=.75*lv*sst(.55,1,k)}else{const k=(p-duty)/(1-duty),e=k*k*(3-2*k);left=1-e;f=f0-S_*(1-e);y=Math.sin(Math.PI*k)*(.06+.13*g)*lv;a=lv*(k<.35?.75+.6*k/.35:1.35*(1-sst(.35,.92,k)))}
    pin(z,i,x0+f*z.stepX,h[1]+J.c[1]+f*z.stepZ,on,left,.24);let bx=pinA[0],bz=pinA[1];if(q>.01){const F=i<2;bx+=(h[0]*1.1-bx)*q;y+=(HY-(F?.3:.34)-y)*q;bz+=(HZ+(F?.33:-.36)-bz)*q;a+=((F?.35:1.5)-a)*q}
    const ca=Math.cos(a),sa=Math.sin(a);let dy=y+ca*J.vy-sa*J.vz-HY,dz=bz+sa*J.vy+ca*J.vz-HZ;if(on&&q<.2)need=Math.max(need,-dy-Math.sqrt(Math.max(.02,J.R*J.R-dz*dz)));
    const d0=Math.hypot(dy,dz),d=clamp(d0,.09,J.l1+J.l2-.001);dy*=d/d0;dz*=d/d0;const A=turnOf(dy,dz)+J.e*Math.acos(clamp((J.l1*J.l1+d*d-J.l2*J.l2)/(2*J.l1*d),-1,1)),B=turnOf(dy+Math.cos(A)*J.l1,dz+Math.sin(A)*J.l1),r1=A-J.p1,r2=B-J.p2;
    l.position.set(h[0],HY,HZ);l.rotation.set(r1,0,clamp((bx-h[0])/Math.max(.25,HY-y),-.6,.6));setK(z,i,r2-r1,a-r2)}
  z.hd+=(Math.min(.2,z.hd+need>0?z.hd+need:0)-z.hd)*Math.min(1,dt*20);return ph}
function dogLimp(z,k,f,h){z.legs.forEach((l,i)=>{const F=i<2;l.position.x+=(DG4[i][0]-l.position.x)*k;l.position.y+=(DHIP-l.position.y)*k;l.position.z+=(DG4[i][1]-l.position.z)*k;l.rotation.x+=((F?f:h)-l.rotation.x)*k;l.rotation.z*=1-k});z.fx.kn.value.multiplyScalar(1-k);z.fx.skz.value.multiplyScalar(1-k);z.gx=null}
function makeZed(type){""")
r("z.legs=[[-.11,.5,.32],[.11,.5,.32],[-.1,.5,-.48],[.1,.5,-.48]].map(a=>put(G.leg,...a));","z.legs=DG4.map((a,i)=>put(G.l4[i],a[0],DHIP,a[1]));")
r("  if(!dog){if(type!=='garg'","  if(dog){const u=m.fx,dm=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking});dm.onBeforeCompile=q=>{spine.u=u;spine(q)};for(const l of z.legs)l.customDepthMaterial=dm}\n  if(!dog){if(type!=='garg'")
r("  if(z.tor){z.fx.bend.value.set(0,0,0);","  if(z.dog){dogRest(z);z.body.rotation.set(0,0,0);z.body.position.set(0,0,0);z.head.rotation.set(0,0,0)}\n  if(z.tor){z.fx.bend.value.set(0,0,0);")
r("const ph0=z.ph,G=z.walks","const ph0=z.ph,DGO=z.dog?dogGo(z,dt,hit4(z)):0,G=z.walks")
r("ph=G?G.ph:z.ph+=(z.stun>0?0:dt)*(2+mv*2.1)","ph=G||z.dog?z.ph:z.ph+=(z.stun>0?0:dt)*(2+mv*2.1)")
i=s.index("  if(z.dog){z.legs.forEach((l,i)=>l.rotation.x=Math.sin(ph*1.2+");j=s.index("return true}\n",i)+len("return true}\n")
s=s[:i]+"  if(z.dog)return true;\n"+s[j:]
r("function prowl(z,dt,crouch,tip,air){","""const hit4=z=>z.atk>0?Math.sin(clamp((1-z.atk)*3.2,0,3.14))*1.1:0;
function dogGo(z,dt,hit){let cr=0,tip=0,hx=-hit*.6,air=z.lift>.04;
  if(S.hor&&z.type==='hound'&&z.atk>0){const q=Math.sin(clamp((.95-z.atk)/.8,0,1)*3.1416);z.lift=Math.max(z.lift,.5*q);z.g.position.y=z.pos.y+z.lift;tip-=.38*q;hx+=.3*q;z.fx.jaw.value=Math.max(z.fx.jaw.value,q);air=z.lift>.04}
  if(z.type==='wolf'){const c=z.cast>0?1:0;cr=.16*c;tip+=c*.1-(z.leap>.28?.4:z.leap>0?-.25:0);if(z.leap>0)air=true;hx+=z.hw>7.6?-.75:0}
  if(z.type==='hound'&&z.lurk>0&&!z.went)cr+=.05;z.cr4=(z.cr4||0)+(cr-(z.cr4||0))*Math.min(1,dt*9);z.tp4=(z.tp4||0)+(tip-(z.tp4||0))*Math.min(1,dt*16);
  prowl(z,dt,z.cr4,z.tp4,air);z.head.rotation.x=hx-z.body.rotation.x*.7+Math.sin(z.t*2.1)*.03;z.head.rotation.y=Math.sin(z.t*1.3)*.06}
function prowl(z,dt,crouch,tip,air){""")
r("z.legs.forEach((q,i)=>{q.rotation.x=i<2?-.3:.25});return}","dogLimp(z,1,-1.22,1.2);return}")
r("z.legs.forEach((l,i)=>{if(l.rotation)l.rotation.x+=((i<2?.95:0)*(1-q)-l.rotation.x)*Math.min(1,dt*14)});","if(z.dog)dogLimp(z,Math.min(1,dt*9),-1.1,1.1);else z.legs.forEach((l,i)=>{if(l.rotation)l.rotation.x+=((i<2?.95:0)*(1-q)-l.rotation.x)*Math.min(1,dt*14)});")
# ---- things that burn from the inside: a colour whose flesh value is over one gives off its own light
r("totalEmissiveRadiance+=mix(vec3(.13,.03,.022)","if(vK.x>1.15)totalEmissiveRadiance+=vColor*(vK.x-1.)*2.6*(1.-dis)*(1.-.4*hr)*(1.-ice);\ntotalEmissiveRadiance+=mix(vec3(.13,.03,.022)")
r("zNr=1.-smoothstep(1.4,4.6,length(vViewPosition));if(zNr>0.){vec4 zn=texture2D(zt,one(vOP*17.+seed,normalize(vON)));","""
#ifdef HUGE
zNr=1.-smoothstep(10.,26.,length(vViewPosition));vec3 zp=vOP*2.1+seed;
#else
zNr=1.-smoothstep(1.4,4.6,length(vViewPosition));vec3 zp=vOP*17.+seed;
#endif
if(zNr>0.){vec4 zn=texture2D(zt,one(zp,normalize(vON)));""")
r("+zNr*zGr*(.0015*zF+.0013*zC)*(1.-hide.y)","+zNr*zGr*(.0015*zF+.0013*zC)*(1.-hide.y)*HG")
r("uniform sampler2D zt;varying vec3 vK;varying float vTear;float zNr","uniform sampler2D zt;varying vec3 vK;varying float vTear;\n#ifdef HUGE\n#define HG 5.\n#else\n#define HG 1.\n#endif\nfloat zNr")
r("def:isTouch?'SCULPT ZED LITE':'SCULPT ZED',fx:{...devFx(),...x}","def:isTouch?'SCULPT ZED LITE HUGE':'SCULPT ZED HUGE',fx:{...devFx(),...x}")
# ---- the hound
r("const FUR=col('#46302c',0,.4,.1),FUR2=col('#6a2f2a',0,.6,.6),CY=col('#7fe6ff');","const FUR=col('#33221f',0,.45,.1),FUR2=col('#54302b',0,.8,.4),CY=col('#5fd8ff',0,1.7),CY2=col('#0c3a52',0,1.2);")
r("HSK=col('#35231f',0,.8,.25);","HSK=col('#7d625a',0,1,.2);")
span("const dogHead=(fur,pale,ear,w)=>","// a starved hound","""const SNZ=.8,snz=z=>z>.1?.1+(z-.1)*SNZ:z,dogHead=(fur,pale,ear,w,flay)=>(x,y,z)=>{if(z>.1)z=.1+(z-.1)/SNZ;const X=Math.abs(x),bare_=flay?sst(.5,.6,vn(x*13+z*9+31,y*14+z*6+57)+.16*sst(-.03,.05,x)-.1*sst(.12,.3,z)):0,c0=mixc(pale,fur,sst(-.05,.06,y)*(1-sst(.1,.24,z)*.6)),c=bare_>0?mixc(c0,mixc(RAW,BONE,sst(.62,.75,vn(x*20+30,y*20+z*16+30))),bare_):c0,n=.005*(vn(x*45+z*30+40,y*45+60)-.5)-.004*bare_;
  add(ell(X,y,z,0,.036,-.045,.092*w,.08,.115)+n,c);add(ell(X,y,z,.068*w,-.02,-.015,.043,.07,.075)+n,c,.022);add(cap(X,y,z,0,.02,-.06,0,-.03,-.16,.1*w,.115*w)+n,c,.05);
  add(cap(X,y,z,0,.034,.07,0,.026,.285,.046,.034)+n,c,.028);add(cap(X,y,z,.03,-.004,.11,.021,.0,.3,.034,.027)+n,c,.018);
  add(cap(X,y,z,.034,.012,.105,.095*w,.012,-.005,.02,.023),c,.014);
  add(cap(X,y,z,.014,.061,.114,.08*w,.077,.05,.018,.013),c,.02);
  cut(ell(X,y,z,.066,.045,.122,.0265,.019,.03),SOC,.012);add(sph(X,y,z,.0605,.048,.098,.0186),mixc(c,PIT,.75),.004);cut(ell(X,y-(X-.066)*.45,z,.066,.0475,.121,.0165,.0078,.022),PIT,.002);
  cut(ell(X,y,z,.062*w,.004,.085,.02,.03,.03),mixc(c,PIT,.4),.02);
  for(let i=0;i<4;i++){const Z=.128+i*.03+.006*Math.sin(i*5);cut(cap(X,y,z,.012+.004*(i%2),.078-i*.0045,Z+.012,.047,.034-i*.004,Z-.014-.004*i,.0034,.0016),mixc(c,PIT,.35),.012)}
  add(ell(X,y,z,0,.03,.322,.0285,.024,.024),NOSE,.007);cut(ell(X,y,z,.0145,.028,.341,.0068,.0075,.012),PIT,.002);cut(cap(X,y,z,.018,.026,.336,.028,.02,.322,.003),PIT,.002);cut(cap(X,y,z,0,.022,.346,0,-.03,.322,.003),PIT,.002);
  cut(ell(X,y,z,0,-.066,.22,.044,.032,.15),PIT,.007);cut(ell(X,y,z,.05,-.034,.2,.022,.02,.09),GUM,.008);add(chain(X,y,z,[[0,-.028,.314],[.02,-.03,.3],[.036,-.031,.21],[.05,-.034,.1]],.009,.011),GUM,.004);
  const jd=Math.min(cap(X,y,z,.064*w,-.05,-.015,.038,-.112,.12,.034,.024),cap(X,y,z,.038,-.112,.12,.017,-.112,.28,.024,.0175),cap(X,y,z,0,-.112,.29,.017,-.112,.282,.0175));if(jd<.08){add(jd+n,mixc(c,pale,.4),.014);const g=chain(X,y,z,[[0,-.097,.298],[.018,-.096,.284],[.03,-.094,.2],[.042,-.09,.1]],.0085,.01),t=chain(X,y,z,[[.005,-.082,.08],[.007,-.079,.2],[.009,-.088,.3]],.018,.0125);add(g,GUM,.005);add(t,GUT,.005);sJ=Math.min(jd,g,t)}
  // ears: thin and ragged, laid flat back along the skull
  const ex=X-.07*w,y0=y-.088,z0=z+.052,ey=y0*.5-z0*.866,ez=y0*.866+z0*.5,u=ey*.9+ex*.44,p=ex*.9-ey*.44,h=ez+u*.12;if(u>-.05&&u<.17){const wd=.034*Math.sqrt(Math.max(0,1-u/.135))*(1-.25*sst(.08,.13,u))*(x>0&&u>.05&&u<.085?.55:1),bow=.7*p*p/.04;add(Math.max(hy2(Math.max(0,Math.abs(p)-wd),h+bow)-.0075,-.03-u)*.8,h+bow>0?mixc(ear,PIT,.55):mixc(ear,fur,.6),.01)}};
const fangs=B0=>{const B={...B0,tube:(p,...a)=>B0.tube(p.map(q=>[q[0],q[1],snz(q[2])]),...a)},R=B.R,K=()=>mixc(TOOTH,TOOTH2,R()*.75);for(const s of[-1,1]){for(let j=0;j<2;j++){const sw=j?-1:0,d=j?1:-1,y0=j?-.094:-.033,at=j?[[.019,.283],[.03,.2],[.042,.1]]:[[.021,.3],[.036,.21],[.05,.1]],P=t=>{const k=t<.5?0:1,f=t*2-k;return[at[k][0]+(at[k+1][0]-at[k][0])*f,at[k][1]+(at[k+1][1]-at[k][1])*f]};
      {const[x,z]=P(j?.06:.1),l=j?.047:.058;B.tube([[s*x,y0-d*.004,z],[s*x*1.18,y0+d*l*.35,z+.007],[s*x*1.22,y0+d*l*.72,z+.004],[s*x*1.1,y0+d*l,z-.01]],.0088,.0008,TOOTH,sw,K())}
      for(let i=0;i<8;i++){const[x,z]=P(.24+i*.095+(R()-.5)*.03),l=i===3?.031:.014+R()*.012;B.tube([[s*x,y0-d*.003,z],[s*x*1.05,y0+d*l*.55,z-.002],[s*x*(1.02+R()*.08),y0+d*l,z-.005]],i===3?.0085:.0065,.0009,TOOTH,sw,K())}
      for(let i=0;i<3;i++)B.tube([[s*(.003+i*.0062),y0,(j?.298:.316)-i*.004],[s*(.003+i*.0066),y0+d*(.013+R()*.004),(j?.302:.32)-i*.004]],.0035,.0012,TOOTH,sw,K())}
    for(let i=0;i<4;i++){const z=.09+i*.034;B.tube([[s*(.05-i*.004),-.03,z],[s*(.056-i*.004),-.06,z-.004],[s*(.046-i*.004),-.094,z-.008]],.0026,.0014,GUM,-.5)}}
  if(!B.lv)for(let i=0;i<6;i++){const a=(R()-.5)*.07,z=.2+R()*.1,l=.02+R()*.05;B.tube([[a,-.112,z],[a*1.05,-.125-l*.5,z+.002],[a*1.02,-.13-l,z]],.002,.0007,mixc(LIP,TOOTH,.4),-1)}};
const emberT=(n,ok,len,st,r0,k,k1,wan=1)=>B=>{if(B.lv===2)return;const R=B.R,p=B.g.attributes.position.array;for(let i=0;i<n;i++){const j=B.find(ok);if(j<0)continue;const t=B.tube;B.tube=(o,a,b,c,sw)=>t(o,a,b,c,sw,k1);B.creep(p[j*3],p[j*3+1],p[j*3+2],R()-.5,R()-.7,R()-.5,len+R()*len*.7|0,st,r0*(.6+R()*.8),r0*.2,k,wan,0,-.25);B.tube=t}};
const coat=(n,w,len,o={})=>B=>{B.hair(n,w,len,o.way||((x,y,z,nx,ny,nz)=>[nx*.12,-.42+ny*.1,-1]),o.shade||1,o.bend??.16)};
""")
r("add(ell(X,y,z,0,.63,.2,.13,.2,.25)+f,c);add(cap(X,y,z,0,.69,.05,0,.735,-.4,.112,.07)+f,c,.06);add(ell(X,y,z,.08,.61,-.47,.072,.165,.125)+f,c,.045);add(ell(X,y,z,.098,.62,.3,.062,.19,.1)+f,c,.035);","""add(ell(X,y,z,0,.65,.2,.118,.195,.25)+f,c);add(cap(X,y,z,0,.73,.05,0,.76,-.42,.082,.058)+f,c,.05);add(ell(X,y,z,.062,.72,-.47,.066,.09,.12)+f,c,.03);add(ell(X,y,z,.09,.6,-.45,.052,.14,.115)+f,c,.03);add(ell(X,y,z,.092,.7,.3,.05,.15,.095)+f,c,.022);add(cap(X,y,z,.045,.86,.24,.118,.6,.36,.026,.034),c,.016);add(sph(X,y,z,.07,.805,-.39,.024),c,.018);add(ell(X,y,z,0,.83,.24,.055,.07,.15)+f,c,.03);cut(cap(X,y,z,.1,.74,.18,.085,.52,.16,.012),c,.022);cut(ell(X,y,z,.1,.7,-.27,.035,.08,.07),c,.03);""")
r("[.07,.5+i*.012,Z+.05]],.0095,.0075),c,.011)}","[.07,.5+i*.012,Z+.05]],.0115,.0085),c,.008)}")
r("add(cap(x,y,z,0,a,Z,0,a+.14-Math.abs(i-3)*.012,Z-.09,.0165,.002),CY,.007)}","add(cap(x,y,z,0,a,Z,0,a+.05,Z-.03,.0165,.009),BONE,.007)}")
r("const hdH=dogHead(FUR,HSK,FUR2,.94);","const hdH=dogHead(FUR,HSK,FUR2,.96,1);")
span("const dogLeg=(c,p,w)=>","const paw=","""const dogLeg=(c,p,w,hind)=>(x,y,z)=>{const n=.004*(vn(x*40+40,y*40+z*30+60)-.5),sk=mixc(p,c,.35);
  if(hind){add(cap(x,y,z,0,.03,-.02,0,-.2,.075,.078*w,.04*w)+n,c);add(ell(x,y,z,0,-.05,.05,.046*w,.12,.055*w)+n,c,.02);add(ell(x,y,z,0,-.09,-.05,.042*w,.12,.05*w)+n,c,.025);add(sph(x,y,z,0,-.195,.09,.033*w),sk,.014);add(cap(x,y,z,0,-.2,.07,0,-.375,-.075,.036*w,.02*w)+n,sk,.014);add(cap(x,y,z,0,-.2,.03,0,-.36,-.105,.02*w,.0095),sk,.012);add(ell(x,y,z,0,-.37,-.095,.0215,.028,.024),p,.01);add(cap(x,y,z,0,-.38,-.082,0,-.52,-.012,.0215*w,.0205*w),p,.01);add(cap(x,y,z,0,-.39,-.105,0,-.5,-.035,.0075),p,.008)}
  else{add(cap(x,y,z,0,.04,.02,0,-.215,-.045,.066*w,.038*w)+n,c);add(ell(x,y,z,0,-.08,-.04,.044*w,.11,.05*w)+n,c,.02);add(sph(x,y,z,0,-.215,-.07,.026*w),sk,.012);add(cap(x,y,z,0,-.22,-.045,0,-.43,-.002,.034*w,.0195*w)+n,sk,.014);add(ell(x,y,z,0,-.28,-.02,.031*w,.06,.034*w),sk,.012);add(sph(x,y,z,0,-.43,.0,.0245),p,.01);add(cap(x,y,z,0,-.43,.0,0,-.52,.018,.0205*w,.0205*w),p,.01);for(const a of[-.009,.009])add(cap(x,y,z,a,-.3,.012,a*.8,-.5,.026,.005),p,.006)}
  const Z=hind?-.02:0;add(ell(x,y,z,0,-.527,.038+Z,.034*w,.026,.048),p,.013);for(let i=0;i<4;i++){const a=(i-1.5)*.0225*w,q=.09+Z-Math.abs(i-1.5)*.013;add(cap(x,y,z,a,-.522,q-.03,a*1.1,-.518,q-.006,.013,.0125),p,.005);add(ell(x,y,z,a*1.12,-.536,q+.008,.0115,.0125,.0155),p,.004)}add(ell(x,y,z,0,-.549,.04+Z,.026,.0095,.036),NOSE,.006)};
""")
span("const paw=(w,k)=>B=>","\nconst hdL=","const paw=(w,k,hind)=>B=>{const Z=hind?-.02:0;for(let i=0;i<4;i++){const a=(i-1.5)*.0225*w*1.14,z=.098+Z-Math.abs(i-1.5)*.013;B.tube([[a,-.53,z],[a*1.05,-.524,z+.022],[a*1.1,-.535,z+.044],[a*1.12,-.556,z+.056]],.0072,.0008,k)}};")
r("const hdL=dogLeg(FUR,HSK,1);","const hdL=dogLeg(FUR,HSK,1),hdL2=dogLeg(FUR,HSK,1,1);")
r("hdL.fine=.8;","hdL.fine=hdL2.fine=.8;")
span("const houndG={","\n","""const four=(a,b)=>[a,a,b,b].map((g,i)=>legGeo(g,3+i)),FL=[[-.13,-.6,-.17],[.13,.13,.2]];
const spikes=B=>{const R=B.R;for(let i=0;i<9;i++){const Z=.42-i*.115,a=.86-Math.max(0,-.1-Z)*.1+Math.max(0,Z-.15)*.25,l=.17-Math.abs(i-3)*.014;for(let j=0;j<(B.lv?1:3);j++){const o=(R()-.5)*.03,k=j?.45+R()*.3:1;B.tube([[o*.3,a-.02,Z],[o,a+l*k*.45,Z-.03],[o*1.6,a+l*k*.8,Z-.075],[o*2,a+l*k,Z-.13]],.012*k,.001,CY,0,CY2)}}},ribGlow=B=>{if(B.lv===2)return;for(const s of[-1,1])for(let i=0;i<5;i++){const Z=.236-i*.058;B.tube([[s*.098,.74,Z],[s*(.113-i*.004),.68,Z+.003],[s*(.113-i*.004),.62,Z+.01],[s*.092,.56,Z+.028]],.0034,.001,CY,0,CY2)}};
const hLf=await lod(hdL,...FL,.0125,0,both(paw(1,BONE),vein(5,(x,y)=>y>-.4,R=>[0,-1,R()-.5],6,.0036),coat(420,.0026,(x,y,z)=>y<-.2||mange(x,y,z)>.55?0:.03,{way:()=>[0,-1,-.4]}))),hLh=await lod(hdL2,...FL,.0125,0,both(paw(1,BONE,1),vein(7,(x,y)=>y>-.35,R=>[0,-1,R()-.5],7,.0036),coat(420,.0026,(x,y,z)=>y<-.2||mange(x,y,z)>.55?0:.03,{way:()=>[0,-1,-.4]})));
const houndG={body:await lod(hdB,[-.24,.3,-1.2],[.24,1.12,.74],.0165,0,both(coat(5200,.0024,(x,y,z,nx,ny)=>y<.6||Math.abs(x)<.02&&y>.86||mange(x,y,z)>(y>.76?.7:.42)||x>.06&&y<.74&&y>.52&&z<.1&&z>-.14?0:(y>.78?.07:.038)+(z>.3?.03:0)),spikes,ribGlow,vein(16,(x,y,z)=>y<.72&&Math.abs(x)>.05,R=>[0,-.6,R()-.5],9,.0036),trickle(10,(R,i)=>[.125,.6+R()*.06,-.1+R()*.16,8]),emberT(9,(x,y,z)=>y<.8&&z<.45,5,.02,.0034,CY,CY2))),head:await lod(hdH,[-.2,-.22,-.24],[.2,.25,.4],.0105,0,both(fangs,trickle(7,R=>[(R()-.5)*.08,-.01,.2+R()*.1,6]),vein(8,(x,y,z)=>z<.1&&z>-.1,R=>[0,.2,1],6,.003),coat(1500,.0018,(x,y,z)=>z>.06||y>.1&&z>-.1||mange(x,y,z)>.58?0:.036))),l4:four(hLf,hLh)};""")
r("wfH=dogHead(WF,WL,WD,1.12),wfL=dogLeg(WF,WL,1.12);","wfH=dogHead(WF,WL,WD,1.12),wfL=dogLeg(WF,WL,1.12),wfL2=dogLeg(WF,WL,1.12,1);")
r("wfL.fine=.8;","wfL.fine=wfL2.fine=.8;")
span("const wolfG={","\n","""const wLf=await lod(wfL,...FL,.013,0,both(paw(1.12,NOSE),coat(900,.0028,(x,y,z)=>y<-.26?.012:.045,{way:()=>[0,-1,-.4]}))),wLh=await lod(wfL2,...FL,.013,0,both(paw(1.12,NOSE,1),coat(900,.0028,(x,y,z)=>y<-.24?.012:.05,{way:()=>[0,-1,-.4]})));
const wolfG={body:await lod(wfB,[-.28,.3,-1.24],[.28,1.14,.78],.0175,0,both(coat(8200,.0034,(x,y,z)=>Math.abs(x)<.025&&y>.87?0:z<-.6?.11:z>.24&&y>.5?.105:y>.7?.07:.055),trickle(7,R=>[(R()-.5)*.12,.74,.6,9]))),head:await lod(wfH,[-.22,-.24,-.26],[.22,.27,.42],.011,0,both(fangs,trickle(12,R=>[(R()-.5)*.09,-.02,.16+R()*.16,8]),coat(3000,.0021,(x,y,z)=>z>.26||y>.1&&z>-.11||z>.08&&y<0||z>.08&&y>.02&&y<.075?0:z>.08?.014:z>0?.032:.07))),l4:four(wLf,wLh)};""")
r("else if(dog)m.color.setRGB(.5,.37,.36);","else if(dog)m.color.setRGB(1.12,.94,.9);")
# ---- the devil: a skull that is half goat and half man, a hide split by fire
r("DK=col('#120405',0,1);","DK=col('#120405',0,1),LV=col('#ff5a10',0,2.2),LV2=col('#7a0f02',0,1.4),DT=col('#f0dcae'),DT2=col('#5a3a20');")
r("const dvB=(x,y,z)=>{const X=Math.abs(x),n=dRow(x,y,z,.09),","const dvB=(x,y,z)=>{const X=Math.abs(x),n=dRow(x,y,z,.09)+(y>1.9?.02*Math.sin((y-2.5)*26+X*30)*sst(.25,.6,X)*sst(3.2,2.9,y):.016*Math.sin(y*30+vn(X*6+20,y*4)*7)*sst(.55,.9,X)),")
r("cut(ell(X,y,z,0,1.72,.62,.44,.86,.62),DG,.1);","for(let i=0;i<5;i++)add(cap(X,y,z,1.06-i*.035,1.84-i*.2,.12,.66-i*.02,1.6-i*.2,.56,.075,.03),c,.075);add(cap(X,y,z,.12,3.2,.44,.75,2.86,.5,.07,.05),mixc(DP,DB,.5),.07);for(let i=0;i<3;i++)add(cap(X,y,z,.13+i*.09,2.8,.34,.09+i*.07,3.5,.48,.055,.04),c,.04);cut(cap(X,y,z,.12,2.45,.72,1.02,2.32,.42,.03),DK,.07);cut(ell(X,y,z,0,1.72,.62,.44,.86,.62),DG,.1);")
span("const dvH=(x,y,z)=>","const dvU=","""const dvArc=[[0,-.05,.84],[.12,-.052,.8],[.215,-.05,.66],[.265,-.03,.46],[.3,.0,.24]],dvJrc=[[0,-.2,.7],[.12,-.2,.655],[.205,-.185,.52],[.255,-.15,.33],[.29,-.1,.12]];
const dvH=(x,y,z)=>{const X=Math.abs(x),n=dRow(x,y,z,.045)+.007*Math.sin(y*60+X*30)*sst(.5,.3,z),raw=sst(.42,.6,vn(x*3.4+80,y*3.4+z*2.6+80)+.25*sst(.25,-.2,z)),c=mixc(DB,mixc(DF,DD,sst(.3,.7,vn(x*5+20,y*5+z*5))),raw);
  add(ell(X,y,z,0,.43,-.08,.34,.38,.46)+n,c);cut(ell(X,y,z,.43,.37,.16,.13,.17,.22),c,.09);
  add(cap(X,y,z,0,.4,.36,0,.13,.72,.13,.1)+n*.6,c,.07);add(ell(X,y,z,0,.075,.5,.24,.115,.34)+n*.5,c,.07);
  add(cap(X,y,z,.045,.385,.5,.36,.57,.27,.075,.078)+n*.5,mixc(DB,DD,.25),.05);add(cap(X,y,z,.36,.57,.27,.36,.62,-.04,.078,.06),c,.08);
  add(cap(X,y,z,.36,.24,.12,.17,.13,.58,.075,.055)+n*.4,mixc(DB,DF,raw*.5),.035);
  cut(ell(X,y,z,.205,.335,.5,.12,.088,.19),DK,.03);cut(ell(X,y,z,.29,.08,.36,.07,.075,.13),mixc(DG,DK,.4),.03);
  cut(cap(X,y,z,.038,.16,.84,.062,.045,.84,.034,.022),DK,.014);cut(cap(X,y,z,0,.06,.86,0,-.02,.86,.012),DK,.01);
  for(let i=0;i<5;i++)cut(cap(X,y,z,0,.36-i*.052,.52+i*.055,.13+i*.004,.29-i*.05,.44+i*.062,.012,.009),DK,.018);
  cut(ell(X,y,z,0,-.19,.46,.24,.17,.36),DK,.03);add(chain(X,y,z,dvArc,.042,.04),DG,.022);
  cut(chain(x,y,z,[[.08,.8,.1],[.02,.66,.3],[.1,.56,.42],[.05,.46,.52]],.012,.006),DK,.012);cut(chain(x,y,z,[[-.3,.66,.05],[-.24,.5,.36],[-.3,.3,.46],[-.2,.1,.68]],.014,.008),DG,.014);
  add(cap(X,y,z,.34,.26,-.16,.8,.06,-.5,.1,.012)+Math.abs(z+.16+(X-.34)*.74)*.5,DD,.04);
  add(cap(X,y,z,0,.1,-.3,0,-.3,-.2,.26,.3)+n,DD,.1)};
const dvJ=(x,y,z)=>{const X=Math.abs(x),n=dRow(x,y,z,.04);add(chain(X,y,z,[[.33,.04,-.03],[.315,-.17,.2],[.235,-.26,.48],[.11,-.285,.64],[0,-.3,.68]],.078,.047)+n+.012*Math.sin(X*48+z*22)*sst(.1,.4,z),mixc(DB,mixc(DF,DD,.5),sst(.35,.55,vn(x*5+20,z*5+y*6+20))));add(cap(X,y,z,.045,-.31,.68,.1,-.56,.82,.05,.006),DB2,.03);for(let i=0;i<3;i++)add(cap(X,y,z,.19+i*.055,-.29+i*.045,.56-i*.16,.27+i*.07,-.45+i*.05,.6-i*.2,.036,.005),DB2,.02);add(chain(X,y,z,dvJrc,.044,.04),DG,.02);
  add(chain(X,y,z,[[0,-.2,.02],[0,-.16,.24],[0,-.15,.46],[.03,-.19,.68]],.12,.045),mixc(DG,DK,.35),.03);cut(cap(X,y,z,0,-.06,.2,0,-.09,.56,.014),DK,.02)};
""")
r("add(cap(x,y,z,0,.1,0,0,-1.5,0,.33,.22)+n,c);","add(cap(x,y,z,0,.1,0,0,-1.5,0,.33,.22)+n+.014*Math.sin(Math.atan2(x,z)*11+y*3),c);add(chain(x,y,z,[[-.05,.1,.2],[-.02,-.5,.36],[.02,-1.2,.2]],.1,.06),c,.05);add(ell(x,y,z,0,-.02,0,.42,.36,.4)+n,c,.07);")
r("add(cap(x,y,z,0,0,0,0,-1.55,0,.25,.14)+n,c);","add(cap(x,y,z,0,0,0,0,-1.55,0,.25,.14)+n+.012*Math.sin(Math.atan2(x,z)*10+y*4),c);for(const a of[-.07,.03,.12])add(cap(x,y,z,a,-.7,.15,a*1.3,-1.8,.17,.035,.024),DP,.03);")
r("const s=.125+.12*(1-t),k=Math.round(y/s)","cut(Math.max(Math.abs(((y*5.2+.8*vn(x*4+9,z*4+9))%1+1)%1-.5)*.19-.012,b*r+.1*r),DK,.022);const s=.125+.12*(1-t),k=Math.round(y/s)")
span("const dvTooth=(up)=>B=>","const EMB=","""const dvTooth=(up)=>B=>{const R=B.R,A=up?dvArc:dvJrc,d=up?-1:1,at=t=>{const q=t*(A.length-1),i=Math.min(A.length-2,q|0),f=q-i;return[0,1,2].map(k=>A[i][k]+(A[i+1][k]-A[i][k])*f)};
  for(const s of[-1,1])for(let i=0;i<13;i++){const t=.03+i*.072+(R()-.5)*.02,[x,y,z]=at(Math.min(.98,t)),big=up?(i===3?.36:i===1?.2:i===7?.2:0):(i===2?.34:i===5?.22:0),l=(big||.075+R()*.09)*(1-.3*t),w=big?.036:.023+R()*.009,o=1+R()*.1,j=(R()-.5)*.05,k=mixc(DT,DT2,.1+R()*.45);B.tube([[s*x,y-d*.025,z],[s*x*o,y+d*l*.35,z+.03],[s*x*o+j*.5,y+d*l*.7,z+.032],[s*x*(o-.06)+j,y+d*l,z+.005]],w,.002,DT2,0,k)}
  if(up)for(let i=0;i<16;i++){const s=i%2?1:-1,[x,y,z]=at(.55+R()*.4);B.tube([[s*x,y,z],[s*x*1.06,y-.16,z-.01],[s*x*.98,y-.32-R()*.06,z-.02]],.011,.005,GUT)}
  for(let i=0;i<(up?8:14);i++){const s=R()<.5?-1:1,[x,y,z]=at(R()*.8),l=.12+R()*.34;B.tube([[s*x*.95,y-.02,z],[s*x,y-.02-l*.5,z+.012],[s*x*.98,y-l,z]],.0075,.002,mixc(BLD,DT,.25))}};
""")
r("both(dvVein(120,(x,y,z)=>z>-.2),dvSpine(190,","both(dvVein(90,(x,y,z)=>z>-.2),emberT(isTouch?26:54,(x,y,z)=>y<3.3,7,.075,.017,LV,LV2),dvSpine(150,")
r("both(dvTooth(1),dvSpine(60,(x,y,z)=>z<.05&&y>.3,.13,.3))","both(dvTooth(1),emberT(16,(x,y,z)=>y>.05&&z>-.3,6,.045,.0085,LV,LV2),dvSpine(60,(x,y,z)=>z<-.05&&y>.35,.13,.3))")
r("both(dvVein(46,()=>1),dvSpine(46,","both(dvVein(36,()=>1),emberT(12,(x,y)=>y<0,7,.065,.013,LV,LV2),dvSpine(46,")
r("both(dvVein(40,(x,y)=>y>-2),dvSpine(40,","both(dvVein(30,(x,y)=>y>-2),emberT(11,(x,y)=>y>-2.1,7,.06,.012,LV,LV2),dvSpine(40,")
r("dvSpine(70,(x,y,z)=>z<-.04&&y>.4,.12,1));","both(dvSpine(110,(x,y,z)=>z<-.04&&y>.4,.12,1),emberT(isTouch?10:18,(x,y,z)=>z<.12&&y>.3&&y<4.2,9,.06,.011,LV,LV2,.6)));")
r("[-1.1,-.7,-.75],[1.1,1.35,1.25],.036","[-1.0,-.75,-.75],[1.0,1.0,1.05],.03")
r("[-.55,-.45,-.2],[.55,.3,1.15],.034","[-.55,-.6,-.2],[.55,.3,1.0],.03")
r("e.scale.set(.062,.03,.03);e.rotation.z=s*.42;e.position.set(s*.2,.36,.52)","e.scale.set(.052,.021,.03);e.rotation.z=s*.5;e.position.set(s*.198,.335,.43)")
r("l.position.set(s*.2,.36,.6)","l.position.set(s*.2,.345,.55)")
r("z=.82-Math.abs(u)*.62","z=.66-Math.abs(u)*.5")
r("{ridge:.07,rings:60,tip:'#8c7458',n:40,m:10}","{ridge:.15,rings:92,tip:'#b0966c',n:isTouch?60:96,m:12}")
r("{ridge:.08,rings:52,tip:'#7a6248',n:30}","{ridge:.15,rings:70,tip:'#96794f',n:isTouch?44:70}")
# ---- eyes drawn by the pixel, so the pupil is round however close it comes
r("if(vN>0.){vec3 n=normalize(vE),g=normalize(vG);","{float a=acos(clamp(normalize(vE).z,-1.,1.)),e=fwidth(a)+.012;diffuseColor.rgb=diffuse*mix(mix(vec3(1.,1.25,2.2),vec3(1.,.75,.7),smoothstep(.18-e,.18+e,a)),mix(vec3(.16,.112,.176),vec3(.03,.02,.033),smoothstep(.6-e,.6+e,a)),smoothstep(.36-e,.36+e,a));}\nif(vN>0.){vec3 n=normalize(vE),g=normalize(vG);")
r("diffuseColor.rgb=b;}\n#endif","#ifdef HUGE\nb*=mix(vec3(1.),vec3(.62,.36,.33),hr*step(vK.x,1.1));\n#endif\ndiffuseColor.rgb=b;}\n#endif")
