# ---- THE WORLD, SEEN CLOSE: stone, iron, bronze, coal and wood that each look like themselves; drifted snow, real firs, mountains and ice ----
def span(a,b,new):
    global s
    if s.count(a)!=1: raise SystemExit(f'SPAN {s.count(a)}: {a[:90]}')
    i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+new+s[j:]
# ---- every baked part says what it is made of: 0 plain, 1 stone, 2 iron, 4 coal, 5 bronze
r("function bake(parts){","""let ERA=0;const IRONS=new Set(['#4a4650','#6a5c50','#8b9aa8','#4d5a6e','#5d6b82','#8a6a34']),madeOf=c=>{if(IRONS.has(c))return 2;C.set(c);const h=C.getHSL({});if(h.s>.24&&h.l<.38&&(h.h<.02||h.h>.55))return 3;if(ERA===2)return h.s<.5&&h.l<.6?2:0;return h.s<.24?h.l<.235?2:h.l<.75?1:0:0};
function bake(parts){""")
r("const X_=[];for(let[g,col,x=0,y=0,z=0,rx=0,ry=0,rz=0,sx=1,sy=sx,sz=sx]of parts){","const X_=[],M_=[];for(const part of parts){let[g,col,x=0,y=0,z=0,rx=0,ry=0,rz=0,sx=1,sy=sx,sz=sx]=part;const made=part.k??madeOf(col);")
r("K.push(r,gg,b);X_.push(","K.push(r,gg,b);M_.push(made);X_.push(")
r("o.setAttribute('gax',","o.setAttribute('made',new T.Float32BufferAttribute(M_,1));o.setAttribute('gax',")
r("attribute vec3 gax;varying vec3 vAx;\n#endif","attribute vec3 gax;varying vec3 vAx;\n#endif\n#ifdef MADE\nattribute float made;varying float vMk;\n#endif")
r("vOP=position;vON=normal;\n","vOP=position;vON=normal;\n#ifdef MADE\nvMk=made;\n#endif\n")
r("varying vec3 vAx;\n#endif\n#ifdef SCULPT\nvarying float vMet;varying vec3 vWp;","varying vec3 vAx;\n#endif\n#ifdef MADE\nvarying float vMk;float mM=0.,mR=0.,mH=0.,mK=0.;\n#endif\n#ifdef SCULPT\nvarying float vMet;varying vec3 vWp;")
r("diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);","""#ifdef MADE
vec3 mA=abs(normalize(vON));vec2 mq=mA.x>mA.y&&mA.x>mA.z?vOP.zy:mA.y>mA.z?vOP.xz:vOP.xy;vec4 f1=texture2D(dt,mq*1.9),f2=texture2D(dt,mq*.27+.2),f3=texture2D(dt,mq*5.3+.6);
#ifdef IRON
float mk=vMk>4.5?5.:2.;
#else
float mk=vMk;
#endif
if(mk<.5)diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);
else if(mk<1.5){mK=1.;float pit=smoothstep(.36,.2,f1.g),ck=(1.-smoothstep(.0,.008,abs(f2.b-.5+(f1.b-.5)*.05)))*smoothstep(.42,.6,dq.b),run=smoothstep(.42,.8,texture2D(dt,vec2((vOP.x+vOP.z)*.9,vOP.y*.08)).b)*(1.-mA.y),li=smoothstep(.6,.72,f1.b*.45+f2.b*.6);
vec3 c=diffuseColor.rgb*(.42+.5*f1.r+.34*f3.r)*(.72+.42*f2.b);c*=.86;c*=1.-.26*pit;c*=1.-.3*ck;c=mix(c,c*vec3(.5,.47,.4),run*.75);c=mix(c,vec3(.13,.14,.085)*(.5+f3.r),li*.42);diffuseColor.rgb=c;mH=.0075*f1.r+.0045*f3.r-.007*pit-.008*ck;mR=.1*(f3.g-.5);}
else if(mk<2.5){mK=1.;float ra=dq.b*.42+f1.b*.3+f3.r*.3,ru=smoothstep(.36,.72,ra);ru=ru*.55+.45*ru*smoothstep(.4,.62,f3.r*.6+f1.b*.5);vec3 c=diffuseColor.rgb*(.5+.6*f1.r);c=mix(c,mix(vec3(.05,.024,.014),vec3(.12,.05,.022),f3.r)*(.6+.8*f1.b),ru*.9);diffuseColor.rgb=c;mM=mix(.8,.1,ru);mR=mix(-.36,.08,ru)+.3*(f1.g-.5);mH=ru*.004*f3.r+.0018*f1.r;}
else if(mk<3.5){mK=1.;vec2 wv=abs(fract(mq*vec2(46.,38.))-.5);float th=1.-smoothstep(.002,.012,length(fwidth(mq))),w=mix(.72,.35+1.5*max(wv.x*step(.5,fract(mq.y*19.)),wv.y),th),mu=smoothstep(.4,.7,dq.b*.5+f1.b*.5);vec3 c=diffuseColor.rgb*w*(.6+.6*f1.r)*(.7+.5*f2.b);c=mix(c,vec3(.05,.04,.03),mu*.55);diffuseColor.rgb=c;mR=.1;mH=.002*w*th;}
else if(mk<3.8){mK=1.;float fr=1.-abs(dot(normalize(vNormal),normalize(vViewPosition)));diffuseColor.rgb*=(.22+.9*fr*fr)*(.75+.4*f3.r);mR=-.72+.25*smoothstep(.5,.75,f1.b);}
else if(mk<4.5){mK=1.;diffuseColor.rgb=vec3(.014,.013,.014)*(.5+1.*f3.r);mR=-.5+.5*f1.r;mH=.006*f3.r;}
else{mK=1.;float ve=smoothstep(.3,.72,dq.b*.42+f1.b*.32+f3.r*.24);vec3 c=mix(diffuseColor.rgb*vec3(1.,.9,.78)*(.5+.5*f1.r),vec3(.06,.105,.082)*(.5+.9*f3.r),ve*.85);c*=1.-.4*smoothstep(.5,.8,texture2D(dt,vec2((vOP.x+vOP.z)*1.3,vOP.y*.1)).b)*(1.-mA.y);diffuseColor.rgb=c;mM=mix(.86,.2,ve);mR=mix(-.4,.0,ve)+.2*(f1.g-.5);mH=.002*f3.r*(1.+ve);}
#else
#ifdef WOOD
{float og=dot(vColor,vec3(17.,29.,41.));vec3 wb=diffuseColor.rgb;float ly=dot(wb,vec3(.4,.45,.15)),gy=texture2D(dt,vOP.xz*.13+vOP.y*.11).b;wb=mix(wb,vec3(1.12,1.,.84)*ly*1.12,.3+.35*gy);diffuseColor.rgb=wb*(.1+1.02*dq.r);}
#else
diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);
#endif
#endif""")
r("vec4 dq=tri(vec3(dot(vOP,g1)*2.6,dot(vOP,gA)*.6,dot(vOP,g2)*2.6)*dp.x,","vec4 dq=tri(vec3(dot(vOP,g1)*1.5,dot(vOP,gA)*.42,dot(vOP,g2)*1.5)*dp.x+vec3(vColor.r*7.3+vColor.b*11.1,vColor.g*5.7,vColor.r*3.1),")
r("#ifndef ZED\n#ifdef MADE\n","""#ifdef WOOD
float wFar=1.-smoothstep(.003,.014,length(fwidth(vOP)));
{float eg=smoothstep(.6,.95,abs(dot(gn,gA)));vec2 c=vec2(dot(vOP,g1),dot(vOP,g2)),h=fract(vec2(vColor.r*53.,vColor.g*37.+vColor.b*71.))*.3;c=fract(c*.5+h)-.5;float a=length(c)*2.+(texture2D(dt,c*.35).r-.5)*.03,k=.5+.07*sin(a*110.+dq.b*3.)*wFar-.12*smoothstep(.93,1.,sin(atan(c.y,c.x)*9.+a*3.));dq.r=mix(dq.r,k*.86,eg);}
#endif
#ifndef ZED
#ifdef MADE
""")
r("{float hh=dq.r*dp.y;\n","{float hh=dq.r*dp.y;\n#ifdef WOOD\nhh*=wFar*.7;\n#endif\n")
r("clamp(roughnessFactor+(dq.g-.5)*dp.z,.07,1.);","clamp(roughnessFactor+(dq.g-.5)*dp.z,.07,1.);\\n#ifdef MADE\\nif(mK>.5)roughnessFactor=clamp(.86+mR,.1,1.);\\n#endif")
r("'#include <metalnessmap_fragment>\\n#ifdef SCULPT","'#include <metalnessmap_fragment>\\n#ifdef MADE\\nif(mK>.5)metalnessFactor=mM;\\n#endif\\n#ifdef SCULPT")
r("{float hh=dq.r*dp.y;\n","{float hh=dq.r*dp.y;\n#ifdef MADE\nif(mK>.5)hh=mH;\n#endif\n")
r("const mat=stuff(),","const mat=stuff({def:'MADE'}),")
r("ironM=stuff({metal:.85,rough:.5,wear:.5})","ironM=stuff({def:'MADE IRON',metal:.85,rough:.5,wear:.5})")
r("addBoth(ps);if(crys.length)","ERA=mi;addBoth(ps);ERA=0;if(crys.length)")
r("const WOODS=new Set([","const WOODS=new Set(['#4a3a2e','#57442f','#3b2f27','#2c2420','#4a3626','#38281c','#8a6f48','#6b5638','#a08a62',")
# ---- wood: rings that bend round knots, fine fibre, a few dry cracks
r("const w=fbm(u*3,v*2,2,2)*1.15,g=.5+.5*Math.sin((u*17+w*2)*6.28),gr=fbm(u*64,v*4,4,3);woodA[i]=clamp(g*.17+gr*.8+.02,0,1)*255;","""let kn=0,bu=0;for(const[a,b,c]of[[.27,.31,.045],[.71,.78,.032],[.55,.12,.022]]){const dx=((u-a+1.5)%1-.5),dy=((v-b+1.5)%1-.5)*.34,d=Math.hypot(dx,dy)/c;kn=Math.max(kn,Math.exp(-d*d*.7));bu+=Math.sign(dx||1)*Math.exp(-d*.55)*.05}
  const w=fbm(u*3,v*2,2,2)*.55+fbm(u*6,v*3,3,2)*.16,q0=((u+bu)*7+w)%1,sw=Math.pow((q0+1)%1,2.6),gr=fbm(u*64,v*3,3,3),fi=fbm(u*128,v*8,8,2),ck=sst(.014,.0,Math.abs(fbm(u*22,v*2+3,2,2)-.5))*sst(.55,.68,fbm(u*5+2,v*3,3,2));woodA[i]=clamp((.56-.2*sw+(gr-.5)*.5+(fi-.5)*.3)*(1-.55*kn)*(1-.6*ck),0,1)*255;""")
# ---- mortar that is lime and dust, not black outline; bricks that are fired clay, not glazed
r("o.r=(m*c*1.05+(1-m)*.1)*s;o.g=(m*c*.98+(1-m)*.085)*s;o.b=(m*c*.94+(1-m)*.08)*s;","{const mo=.145+(o.fine-.5)*.14;o.r=(m*c*1.05+(1-m)*mo)*s;o.g=(m*c*.98+(1-m)*mo*.92)*s;o.b=(m*c*.94+(1-m)*mo*.84)*s}")
r("const a=m*c+(1-m)*.07;o.r=a*.84","const a=m*c+(1-m)*(.13+(o.fine-.5)*.12);o.r=a*.9")
r("o.g=a*.95*(1-f)+.7*f;o.b=a*1.1*(1-f)+.82*f;","o.g=a*.95*(1-f)+.7*f;o.b=a*1.02*(1-f)+.8*f;")
r("o.r=(m*c*1.18+(1-m)*.085)*s;o.g=(m*c*.82+(1-m)*.08)*s;o.b=(m*c*.62+(1-m)*.07)*s;o.q=.93-m*.2*id-(burnt<1?.25*m:0)","{const mo=.13+(f-.5)*.12;o.r=(m*c*1.12+(1-m)*mo)*s;o.g=(m*c*.8+(1-m)*mo*.94)*s;o.b=(m*c*.64+(1-m)*mo*.84)*s}o.q=.97-m*.08*id-(burnt<1?.1*m:0)-(f-.5)*.06")
r("const brickM=worldM(brickT);","const brickM=worldM(brickT);wallM.normalScale.set(.85,.85);coldM.normalScale.set(.9,.9);brickM.normalScale.set(.8,.8);brickM.envMapIntensity=.6;")
# ---- ice: clouded and deep, with thin white fractures
r("c=sst(.022,.002,a)*.9+sst(.014,.002,b)*.45,","c=sst(.008,.001,a)*.4+sst(.006,.001,b)*.22+sst(.09,.0,a)*.1,")
# ---- snow lies in drifts: low, wind-cut, thinning to nothing at the edge
r("const SNOW='#cfdbe8'","const driftG=(()=>{const N=isTouch?14:22,M_=isTouch?4:6,P=[],X=[],K=[];P.push(0,.8,0);K.push(1,1,1,1);for(let j=1;j<=M_;j++)for(let i=0;i<N;i++){const a=i/N*6.2832,t=j/M_,q=t*(1.12+.3*Math.sin(a*2+.6)+.15*Math.sin(a*5+2)),h=Math.pow(1-t,1.35)*(1+.2*Math.sin(a-.8))*.8+.06*Math.sin(a*3+t*7)*(1-t)*t*4-(t>.98?.22:0);P.push(Math.sin(a)*q,h,Math.cos(a)*q);const c=.86+.14*(1-t);K.push(c*.95,c*.98,c,sst(1,.3,t))}for(let i=0;i<N;i++)X.push(0,1+i,1+(i+1)%N);for(let j=0;j<M_-1;j++)for(let i=0;i<N;i++){const a=1+j*N+i,b=1+j*N+(i+1)%N;X.push(a,a+N,b,b,a+N,b+N)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));const c=new T.Color(SNOW);for(let i=0;i<K.length;i+=4){K[i]*=c.r;K[i+1]*=c.g;K[i+2]*=c.b}g.setAttribute('color',new T.Float32BufferAttribute(K,4));g.setIndex(X);g.computeVertexNormals();return g});\nconst SNOW='#b4c2d1'")
r("inst(bake([[ball,SNOW]]),snowM,drift,false);","{const flat=drift.filter(q=>q[7]<.12&&q[6]<.8),deep=drift.filter(q=>!flat.includes(q));inst(driftG(),driftM,deep.map(q=>{const w=q[6]*1.15;return[q[0],q[1]+.07,q[2],0,q[4],0,w,q[7]*1.15,Math.max(q[8],.4)*1.15]}),false);inst(driftG(),driftM,flat.map(q=>[q[0],q[1]+.052,q[2],0,q[4],0,q[6]*(q[6]>.2?1.15:1),q[7]*.8,q[8]*(q[8]>.2?1.15:1)]),false)}")
r("const snowM=stuff({scale:.5,wear:.25,bump:.05,rough:.8,vary:.3})","const snowM=stuff({scale:.9,wear:.3,bump:.035,rough:.86,vary:.25}),driftM=stuff({def:'DRIFT',scale:.9,wear:.3,bump:.02,rough:.9,vary:.2});driftM.transparent=true;driftM.depthWrite=false;const _sm=0")
r("const _sm=0,crysM=","const crysM=")
# ---- firs: whorls of drooping boughs, each with its own twigs, snow lying along the top
span("const pineOf=(tiers,br,far)=>{","\ndimM.push([frostM,","""const pineOf=(tiers,br,far)=>{const P=[],N=[],K=[],sn=new T.Color('#aebccb'),gr=['#12251f','#1a3229','#0c1b18','#223a2c'].map(c=>new T.Color(c)),n=V(),tri_=(a,b,c,ca,cb,cc,o)=>{for(const[p,k]of[[a,ca],[b,cb],[c,cc]]){P.push(p.x,p.y,p.z);K.push(k.r,k.g,k.b);n.set(p.x-o.x,.55*Math.hypot(p.x,p.z)+.35,p.z-o.z).normalize();N.push(n.x,n.y,n.z)}};
  {const q=cyl(.03,.17,5.4,far?5:8).toNonIndexed(),p=q.attributes.position,m=q.attributes.normal;for(let i=0;i<p.count;i++){P.push(p.getX(i),p.getY(i)+2.6,p.getZ(i));N.push(m.getX(i),m.getY(i),m.getZ(i));K.push(.032,.02,.014)}}
  const O_=V(),ax=V(),sd=V(),at_=(a,r,y,dr,t)=>V(Math.sin(a)*r*t,y-dr*t*t*r+.12*t*t*t*r,Math.cos(a)*r*t);
  for(let i=0;i<tiers;i++){const u=i/(tiers-1),R=(1.75*Math.pow(1-u,.8)+.1),y=.75+u*4.45,m=Math.max(3,Math.round(br*(1-u*.45)));
    for(let j=0;j<m;j++){const a=i*2.4+j/m*6.2832+rnd(-.2,.2),r=R*rnd(.78,1.12),dr=.34+.3*(1-u)+rnd(-.08,.08),Y=y+rnd(-.1,.1),g=gr[(i*3+j)%4],load=rnd(0,1)<.72?rnd(.45,1):.12,tw=far?3:isTouch?7:11;sd.set(Math.cos(a),0,-Math.sin(a));
      for(let k=0;k<tw;k++){const t=.12+.86*k/(tw-1||1),p=at_(a,r,Y,dr,t),q=at_(a,r,Y,dr,Math.min(1.05,t+.16)),l=r*(far?.42:.34)*(1.02-t*.72)*rnd(.8,1.15),w=far?.13:.055;ax.copy(q).sub(p).normalize();
        for(const s of[-1,1]){const tip=p.clone().addScaledVector(sd,s*l*.8).addScaledVector(ax,l*.72);tip.y-=l*.22;const b1=p.clone().addScaledVector(ax,-w*1.2),b2=p.clone().addScaledVector(ax,w*1.8),mid_=p.clone().lerp(tip,.5);mid_.addScaledVector(ax,w*1.5);mid_.y-=.02;const c1=C.copy(g).multiplyScalar(rnd(.55,.9)).clone(),c2=C.copy(g).multiplyScalar(rnd(1.1,1.9)).clone();tri_(b1,b2,tip,c1,c1,c2,O_);
          if(!far){const h=p.clone();h.y-=.05;const e=tip.clone();e.y-=.09;e.addScaledVector(ax,-.05);tri_(h,mid_,e,c1,c1,c2,O_)}
          if(load>.2){const up=.022+.03*load,f=load*(far?.8:.62),z=v=>{const o=v.clone();o.y+=up;return o},e=p.clone().lerp(tip,f);const s1=C.copy(sn).multiplyScalar(rnd(.75,1)).clone();tri_(z(b1),z(b2),z(e),s1,s1,s1,O_)}}}
      {const p=at_(a,r,Y,dr,.9),q=at_(a,r,Y,dr,1.1),w=.05;tri_(p.clone().addScaledVector(sd,-w),p.clone().addScaledVector(sd,w),q,g,g,sn,O_)}}}
  const o=new T.BufferGeometry();for(const[a,v]of[['position',P],['normal',N],['color',K]])o.setAttribute(a,new T.Float32BufferAttribute(v,3));return o};
const firM=stuff({side:T.DoubleSide,rough:.95,wear:.35,scale:1.4});""")
r("pineG=pineOf(8,9),pineF=pineOf(5,6,1);","pineG=pineOf(16,9),pineF=pineOf(9,6,1);")
r("inst(pineF,mat,pines,false)","inst(pineF,firM,pines,false)")
r("addM(pineG,mat);t.position.set(x,0,z);t.scale.setScalar(1.05);","addM(pineG,firM);t.position.set(x,0,z);t.scale.setScalar(1.05);")
# ---- mountains: ridges, gullies, rock where it is too steep for snow, lit by the same moon
span("  const mt=(R,h,seed,lo,hi)=>{","\n}\nconst pineOf","""  const mt=(R,h,seed,lo,hi)=>{const P=[],n=isTouch?260:420,rows=isTouch?14:22,X=[],rd=(x,y,p)=>{let s=0,a=.5,q=1;for(let i=0;i<5;i++){const v=1-Math.abs(2*vn(x*q+i*13,y*q+i*7,p*q)-1);s+=a*v*v;a*=.5;q*=2}return s};
    for(let i=0;i<=n;i++){const a=i/n*Math.PI*2,u=i/n*18,top=h*(.18+1.05*rd(u+seed,3.3,18));for(let j=0;j<=rows;j++){const t=j/rows,g=rd(u*2+seed,t*1.6+seed,36)-.5,q=R+(t-.45)*46+g*20*(1-t*.5);P.push(OX*2+34+Math.sin(a)*q,-8+top*Math.pow(t,1.25)+g*h*.3*t*(1-t)*3,37+Math.cos(a)*q)}}
    for(let i=0;i<n;i++)for(let j=0;j<rows;j++){const q=i*(rows+1)+j;X.push(q,q+1,q+rows+1,q+1,q+rows+2,q+rows+1)}
    const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(X);g.computeVertexNormals();const N=g.attributes.normal,Kc=[],rock=new T.Color(lo),snow=new T.Color(hi),mo=MOON.clone().normalize();
    for(let i=0;i<N.count;i++){let nx=N.getX(i),ny=N.getY(i),nz=N.getZ(i);if(ny<0){nx=-nx;ny=-ny;nz=-nz}const y=P[i*3+1],k=fbm(P[i*3]*.09+90,P[i*3+2]*.09+y*.12+90,256,4),sn=sst(.3,.52,ny+(k-.5)*.55+sst(0,h,y)*.12),l=.32+.95*Math.max(0,nx*mo.x+ny*mo.y+nz*mo.z);C.copy(rock).lerp(snow,sn).multiplyScalar(l*(.75+.5*k)*sst(-8,16,y+6));Kc.push(C.r,C.g,C.b)}
    g.setAttribute('color',new T.Float32BufferAttribute(Kc,3));const mm=new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide,fog:false});mm.onBeforeCompile=s=>{s.uniforms.dt={value:noiseT};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 mP;').replace('#include <begin_vertex>','#include <begin_vertex>\\nmP=position;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 mP;uniform sampler2D dt;').replace('#include <color_fragment>','#include <color_fragment>\\n{float a=atan(mP.x-130.,mP.z-37.)*200.;vec2 q=vec2(a,mP.y);float r1=1.-abs(texture2D(dt,q*vec2(.021,.011)).b*2.-1.),r2=texture2D(dt,(q+r1*9.)*vec2(.055,.03)).r,r3=texture2D(dt,q*vec2(.16,.07)+r1).r;diffuseColor.rgb*=mix(.35,1.3,smoothstep(.25,.75,r1*.35+r2*.4+r3*.3));}')};const m=new T.Mesh(g,mm);m.frustumCulled=false;dimM.push([mm,new T.Color(1,1,1),new T.Color(.05,.062,.09)]);world.add(m)};mt(222,84,5,0x101722,0x7089a8);mt(168,40,17,0x080c13,0x33455c);""")
# ---- Cinderworks: corrugated iron overhead, a heap of real coal, bells that are bronze
r("inst(paint('#574236'),mat,sheet);","{const g=new T.BoxGeometry(1,1,1,isTouch?20:44,1,1),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,p.getY(i)*.35+.55*Math.sin(p.getX(i)*6.2832*9));g.computeVertexNormals();inst(bake([[g,'#574236']]),ironM,sheet)}")
r("for(let i=0;i<46;i++){const a=i*2.4,q=Math.sqrt(i/46)*1.02,h=1.15*(1-q*.85)*rnd(.7,1);ps.push([new T.DodecahedronGeometry(1,0),['#15130f','#1e1a15','#0f0d0b','#2a231b'][i%4],x+Math.sin(a)*q,h*.75,z+Math.cos(a)*q,i,i*2,0,rnd(.17,.34)])}","""{const mound=[new T.ConeGeometry(1.02,.82,12,3),'#0f0d0b',x,.38,z];mound.k=4;ps.push(mound);const N=isTouch?90:190;for(let i=0;i<N;i++){const a=i*2.4,q=Math.sqrt(i/N)*1.08,c=rnd(.05,.12)*(i%9?1:1.7),part=[new T.IcosahedronGeometry(1,0),'#15130f',x+Math.sin(a)*q,.86*Math.max(0,1-q*.94)+c*.45,z+Math.cos(a)*q,i,i*2,i*.7,c*rnd(.8,1.3),c*rnd(.6,1),c*rnd(.8,1.3)];part.k=4;ps.push(part)}}""")
r("if(p.t==='mbell'){","if(p.t==='mbell'){const bz=ps.length;")
r("[box,TIM[0],x,.07,z,0,1.87,0,1.8,.14,.3])}\n    if(p.t==='bench')","[box,TIM[0],x,.07,z,0,1.87,0,1.8,.14,.3]);ps[bz].k=ps[bz+1].k=5}\n    if(p.t==='bench')")
r("p.z%2?'#54432a':'#3d4a3e'","p.z%2?'#7a5c2e':'#6a5a34'")
r("const bellG=()=>keep('bell',()=>bake([","const bellG=()=>keep('bell',()=>bake(((l)=>{l.forEach((q,i)=>{if(i<4)q.k=5});return l})([")
r("[ball,'#4a464c',0,-1.62,0,0,0,0,.13]]));","[ball,'#4a464c',0,-1.62,0,0,0,0,.13]])));")
r("BELLG.add(addM(bake(bl),stuff({metal:.82,rough:.36,wear:.6,env:1.7}),BELLG));","bl.forEach(q=>q.k=5);BELLG.add(addM(bake(bl),ironM,BELLG));")
# ---- potions: coloured drink you can see into, with a rim of light and slow bubbles, instead of a lamp
r("basic(p.col,1.5),b,false);panes.liq.push","drinkM(p.col),b,false);panes.liq.push")
r("const glassM=","""const drinkM=c=>{const m=basic(c,1.25);m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uT,dt:{value:noiseT}});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 dP,dN,dV;').replace('#include <begin_vertex>','#include <begin_vertex>\\ndP=position;dN=normalize(normalMatrix*normal);dV=-(modelViewMatrix*vec4(position,1.)).xyz;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 dP,dN,dV;uniform float uT;uniform sampler2D dt;').replace('#include <color_fragment>',`#include <color_fragment>
{float f=abs(dot(normalize(dN),normalize(dV))),a=atan(dP.x,dP.z)*.35;vec2 q=vec2(a,dP.y*.9);float n=texture2D(dt,q+vec2(uT*.02,-uT*.013)).b,w=texture2D(dt,q*2.1+n*.35-vec2(0.,uT*.03)).b;
float mx=max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b))+.001;vec3 c=pow(diffuseColor.rgb/mx,vec3(2.4))*mx,sat=pow(c/mx,vec3(1.5))*mx;vec2 g=vec2(a*42.,dP.y*30.-uT*.8);vec2 id=floor(g);float h=fract(sin(dot(id,vec2(12.99,78.2)))*43758.5),b=smoothstep(.2,.1,length(fract(g)-.5+vec2(h-.5,0.)*.5))*step(.9,h);
diffuseColor.rgb=mix(sat*.05,sat*.5,smoothstep(.12,.9,f)*(.3+.9*w))+c*(.04+.3*pow(w,3.))+c*b*.5+c*smoothstep(1.41,1.45,dP.y)*.35;}`)};return m};
const glassM=""")
r("glow(new T.Color(p.col),2.8,null,.34);panes.liq.push([g.material,g.material.color.clone(),.55])","glow(new T.Color(p.col),2.2,null,.2);panes.liq.push([g.material,g.material.color.clone(),.55])")
# ---- a cut crystal: long, six-sided, its light held inside
r("emissiveIntensity:2.2,roughness:.05,metalness:.1,flatShading:true,envMapIntensity:3});return m};","""emissiveIntensity:2.2,roughness:.05,metalness:.1,flatShading:true,envMapIntensity:3});m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uT,dt:{value:noiseT}});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 gP;').replace('#include <begin_vertex>','#include <begin_vertex>\\ngP=position;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 gP;uniform float uT;uniform sampler2D dt;').replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
{vec3 n=normalize(cross(dFdx(vViewPosition),dFdy(vViewPosition))),v=normalize(vViewPosition);float f=abs(dot(n,v));vec3 r=refract(-v,n,.62);float a=texture2D(dt,gP.xy*1.7+r.xy*.5).b,b=texture2D(dt,gP.zy*2.9-r.zy*.4+uT*.01).b,k=.1+.5*pow(f,1.5)*smoothstep(.3,.8,a)+.75*smoothstep(.58,.8,b)+.5*pow(1.-f,3.);totalEmissiveRadiance*=k;diffuseColor.rgb*=.25+.5*a;}`)};return m};
const crystalG=()=>{const l=[],sh=(x,z,r,h,a,b)=>{const g=new T.CylinderGeometry(r*.8,r,h,6,1,false).toNonIndexed(),t=new T.ConeGeometry(r*.8,r*1.9,6).toNonIndexed().translate(0,h/2+r*.95,0),d=new T.ConeGeometry(r,r*1.5,6).toNonIndexed().rotateX(Math.PI).translate(0,-h/2-r*.75,0);for(const q of[g,t,d]){q.rotateY(a*3);q.rotateZ(b);q.rotateY(a);q.translate(x,0,z);l.push([q,'#fff'])}};sh(0,0,.15,.42,.3,.05);sh(.13,.04,.075,.26,1.1,-.32);sh(-.11,.08,.065,.2,2.4,.38);sh(.0,-.13,.055,.24,4,.3);return bake(l)};""")
r("addM(new T.OctahedronGeometry(.32),gemM(0xff3fae),null,false);altarGem.scale.y=1.5;","addM(crystalG(),gemM(0xff3fae),null,false);altarGem.scale.setScalar(1.12);")
r("staff.gem=addM(new T.OctahedronGeometry(.042),gemM(0x7fe6ff),staff,false);staff.gem.scale.y=1.7;","staff.gem=addM(crystalG().scale(.26,.26,.26),gemM(0x7fe6ff,3.8),staff,false);")
r("staff.gem.scale.set(1+t*.09,1.7+t*.18,1+t*.09)","staff.gem.scale.setScalar(1+t*.09)")
r("const gemM=c=>{","const gemM=(c,k=1)=>{")
r("ngP=position;'","ngP=position*'+k.toFixed(1)+';'")
# ---- the dead knights on the tombs: carved, hands joined, a sword down the middle, worn smooth where people touched them
r("ps.push([ball,'#a3ada8',x,1.12,z+.05,0,.05,0,.27,.17,.7],[ball,'#a3ada8',x,1.16,z-.72,0,0,0,.14,.13,.16],[box,'#97a29d',x,1.07,z-.74,0,.05,0,.5,.1,.32],[box,'#adb7b1',x,1.28,z+.05,-.05,.05,0,.06,.05,.95]);","liesOn.push([x,1.03+p.b,z,world]);")
r("await load(30);\n","await load(30);\nconst liesOn=[];\n") if s.count("await load(30);\n")==1 else None
r("[ball,'#adb7b1',0,.24,.08,0,0,0,.28,.16,.72],[ball,'#adb7b1',0,.28,-.72,0,0,0,.14,.13,.16],[box,'#c4cdc7',0,.42,.05,0,0,0,.06,.05,.95],[box,'#c4cdc7',0,.42,-.2,0,0,0,.34,.05,.06]]),mat,g);","]),mat,g);liesOn.push([0,.16,0,g]);")
r("const saints=[],gibbets=[];","""{const ST=col('#8b9490'),ST2=col('#7a837f'),kn=(x,y,z)=>{const X=Math.abs(x),n=.012*(vn(x*14+40,z*14+y*9+60)-.5);
  add(bx(x,y,z,0,.045,-.72,.26,.05,.15,.03)+n+.012*Math.sin(X*9),ST2);add(ell(x,y,z,0,.17,-.72,.098,.1,.125)+n*.5,ST);cut(ell(X,y,z,.036,.245,-.735,.022,.012,.016),ST2,.012);add(cap(x,y,z,0,.255,-.73,0,.262,-.695,.014,.018),ST,.012);cut(cap(X,y,z,0,.247,-.66,.03,.24,-.662,.004),ST2,.008);add(ell(x,y,z,0,.15,-.76,.125,.075,.12)+n,ST2,.02);
  add(cap(x,y,z,0,.13,-.6,0,.12,-.5,.075,.09),ST,.03);add(ell(X,y,z,.12,.12,-.4,.13,.105,.17)+n,ST,.05);add(ell(x,y,z,0,.1,-.12,.2,.115,.42)+n,ST,.06);
  add(cap(X,y,z,.235,.12,-.44,.24,.1,-.12,.062,.052)+n,ST,.025);add(cap(X,y,z,.24,.1,-.12,.045,.245,-.27,.05,.036)+n,ST,.02);add(cap(X,y,z,.018,.24,-.27,.012,.36,-.36,.026,.016),ST,.01);
  const f=.016*Math.sin(x*42+3*vn(z*4+9,4))*sst(-.05,.3,z);add(ell(x,y,z,0,.06,.38,.225,.13,.52)+f,ST,.06);add(cap(X,y,z,.085,.09,.76,.1,.19,.84,.062,.045)+n,ST,.03);
  add(bx(x,y,z,.0,.215,.22,.022,.012,.44,.006),ST2,.006);add(bx(x,y,z,.0,.222,-.16,.12,.013,.018,.006),ST2,.006);cut(cap(x,y,z,-.3,.2,.3,.25,.17,.12,.007),ST2,.006)};
 const g=sculpt(kn,[-.36,-.03,-.96],[.36,.42,.96],isTouch?.026:.0175),m=stuff({def:'SCULPT',scale:1.7,bump:.02,wear:.85,rough:.92});for(const[x,y,z,w]of liesOn){const o=addM(g,m,w);o.position.set(x,y,z)}}
const saints=[],gibbets=[];""")

# ---- glass that is old, not polished; books in dark leather
r("roughness:.04,metalness:0,transparent:true,opacity:.24,envMapIntensity:3,side","roughness:.12,metalness:0,transparent:true,opacity:.13,envMapIntensity:2.2,side")
r("const bookM=stuff({scale:1.4,wear:.4,rough:.55});","const bookM=stuff({scale:3.2,bump:.004,wear:.85,rough:.58});")
r("addM(bookG(new T.Color(s.col).multiplyScalar(.5)),bookM)","addM(bookG(new T.Color(s.col).lerp(new T.Color('#5a3a26'),.35).multiplyScalar(.26)),bookM)")
# ---- embers: many small lumps, black where they have cooled and hot in the cracks between
r("await load(30);\nconst liesOn=[];\n","""await load(30);\nconst liesOn=[];\nconst emberM=new T.MeshBasicMaterial({vertexColors:true});emberM.onBeforeCompile=s=>{Object.assign(s.uniforms,{uT,dt:{value:noiseT}});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 eP;varying float eU;').replace('#include <begin_vertex>','#include <begin_vertex>\\neP=position;eU=normal.y;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 eP;varying float eU;uniform float uT;uniform sampler2D dt;').replace('#include <color_fragment>',`#include <color_fragment>
{float a=texture2D(dt,eP.xz*2.6+eP.y).b,b=texture2D(dt,(eP.xz+eP.yy*vec2(1.,.7))*7.).r,p=.75+.25*sin(uT*1.6+a*14.),h=smoothstep(.34,.74,a*.62+b*.3+(1.-eU)*.13)*p;diffuseColor.rgb=mix(vec3(.012,.01,.01)*(1.+b),mix(vec3(.55,.045,.004),vec3(2.4,.72,.12),h*h),h);}`)};
""")
r("const mat=stuff(","const emberG=(R,n,H=.05)=>{const l=[];for(let i=0;i<n;i++){const a=i*2.4,q=Math.sqrt(i/n)*R,c=rnd(.028,.06);l.push([new T.IcosahedronGeometry(1,0),'#fff',Math.sin(a)*q,(1-q/R)*H+rnd(0,.02),Math.cos(a)*q,i,i*2,i*.7,c*rnd(.8,1.3),c*rnd(.6,1),c])}return bake(l)};\nconst mat=stuff(")
span("const coal=addM(bake(Array.from({length:22}","glow(0xff5a1a,1.5","const coal=addM(emberG(.32,isTouch?26:54,.07),emberM,null,false);coal.position.set(x-1.0,.88,z+.72);")
r("for(let i=0;i<14;i++)ps.push([new T.IcosahedronGeometry(1,0),['#ff9a3a','#e85a16','#2a120a','#c8380c'][i%4],x+.75+rnd(-.35,.35),1.12,z+.7+rnd(-.3,.3),i,0,0,.08]);","{const e=addM(emberG(.42,isTouch?26:60,.09),emberM,null,false);e.position.set(x+.75,1.12,z+.7)}")
# ---- laid rope, and a grip of twisted wool on the bell's
r("const WORLDS=","const ropeG=(L,r,c,x,y,z,tw=16)=>[0,1,2].map(k=>{const n=Math.max(8,Math.round(L*(isTouch?14:26))),q=[new T.TubeGeometry(new T.CatmullRomCurve3(Array.from({length:n+1},(_,i)=>{const h=(i/n-.5)*L,w=k*2.094+h*tw,e=r*.55*(L<1?Math.min(1,(.52-Math.abs(i/n-.5))*7):1);return V(Math.sin(w)*e,h,Math.cos(w)*e)})),n,r*.6,isTouch?4:6),c[k%c.length],x,y,z];q.k=0;return q}),boneAt=(x,y,z,a,L=.4)=>{const s=Math.sin(a)*L/2,c=Math.cos(a)*L/2;return[[cyl(.017,.02,L,7),'#a2977f',x,y,z,Math.PI/2,a,0],...[-1,1].flatMap(e=>[-1,1].map(f=>[ball,'#a2977f',x+s*e+c*f*.05,y,z+c*e-s*f*.05,0,0,0,.03]))].map(q=>(q.k=0,q))},skullAt=[];\nconst WORLDS=")
r("[cyl(.028,.028,5.6,6),'#b59a6a',71,8.7,23],[ball,'#7a1f26',71,6.3,23,0,0,0,.09,.4,.09]","...ropeG(5,.034,['#6e5c3e'],71,9,23),...ropeG(.8,.062,['#5a1a1e','#7d7362','#5a1a1e'],71,6.35,23,11),...ropeG(.3,.034,['#6e5c3e'],71,5.85,23)")
r("ps.push([ball,'#c9bfa8',x+rnd(-.5,.5),.24,z+rnd(-.5,.5),0,rnd(3),0,.26,.05,.05]);ps.push([ball,'#c9bfa8',x,.32,z,0,0,0,.16,.15,.2])","ps.push(...boneAt(x+rnd(-.5,.5),.2,z+rnd(-.5,.5),rnd(3),rnd(.3,.46)));skullAt.push([x,.32+p.b,z,world,p.x])")
r("[ball,'#d8cbb0',x+.75,1.09,z-.3,0,0,0,.11,.12,.13])","[box,'#c9b690',x+.72,.99,z-.3,0,.2,0,.24,.02,.2]);skullAt.push([x+.75,1.11+p.b,z-.3,world,p.x])")
r("k.m.scale.setScalar(1.05)}","k.m.scale.setScalar(1.05)}for(const[x,y,z,w,a]of skullAt){const o=addM(g,m,w);o.position.set(x,y,z);o.rotation.set(.1,a*2.4,.12);o.scale.setScalar(.5)}")
r("[ball,'#8a2a18',0,1.08,0,0,0,0,.1]","[cyl(.05,.042,.26,10),'#2b2521',0,1.02,0],[ball,'#2b2521',0,1.16,0,0,0,0,.055]")
r("'#8a2a18',HAM.pos.x","'#5c2018',HAM.pos.x",3)
# ---- brazier legs lean in to carry the bowl
r("x+Math.sin(a)*.42,.5,z+Math.cos(a)*.42,Math.cos(a)*.35,0,-Math.sin(a)*.35]","x+Math.sin(a)*.44,.46,z+Math.cos(a)*.44,-Math.cos(a)*.3,0,Math.sin(a)*.3]")
r("o.scale.setScalar(.5)}","o.scale.setScalar(.4)}")
# ---- your own hand: creases in the palm and at the joints, pores, veins, dirt; and grain down the staff
r("""{float hh=dq.r*dp.y;
""","""#ifdef SKIN
diffuseColor.rgb*=sC;
#endif
{float hh=dq.r*dp.y;
#ifdef SKIN
hh+=sH;
#endif
""") if False else None
r("diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);\n#endif\n#endif","""diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);
#ifdef SKIN
{float sk=smoothstep(1.25,1.5,vColor.r/(vColor.g+.001))*smoothstep(.1,.2,vColor.g)*(1.-vMet);vec3 q=vOP;vec4 n1=tri(q*9.,normalize(vON)),n2=tri(q*31.,normalize(vON));float wv=(n1.b-.5)*.01;
float c=0.;c=max(c,smoothstep(.0022,.0,abs(q.z+.034-q.x*.35+wv))*step(-.03,q.x));c=max(c,smoothstep(.0022,.0,abs(q.z+.018-q.x*q.x*9.+wv))*step(q.x,.034));c=max(c,smoothstep(.0024,.0,abs(length(q.xz-vec2(-.05,-.004))-.036+wv)));c*=step(-.02,q.y)*smoothstep(.055,.03,abs(q.z-.0));
float j=0.;for(int i=0;i<3;i++){float z0=i==0?-.05:i==1?-.096:-.103;j=max(j,smoothstep(.0016,.0,abs(q.z-z0+wv*.6)-.0008)*.7);}j=max(j,smoothstep(.0016,.0,abs(q.y-.043+wv)-.0006)*step(q.z,-.09));
float w=max(c,j)*sk;float vein=smoothstep(.05,.0,abs(texture2D(dt,q.xz*3.3+.3).b-.5))*smoothstep(.03,.1,q.z);
diffuseColor.rgb*=mix(1.,.62+.5*n2.r+.2*n1.r,sk);diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.5,.3,.26),w*.6);diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.72,.8,.95),vein*sk*.45);diffuseColor.rgb*=mix(1.,.55,smoothstep(.55,.72,n1.b*.6+texture2D(dt,q.xz*2.1).b*.5)*sk);diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(1.18,.8,.74),sk*smoothstep(.03,.06,q.y)*.7);
sH=sk*(-.0011*w+.0005*n2.r+.0004*vein);}
#endif
#ifdef ROD
{float an=atan(vOP.x,vOP.z),y=vOP.y,g=texture2D(dt,vec2(an*1.3,y*1.1)).r,h=texture2D(dt,vec2(an*3.1+y*2.,y*3.2)).r,ck=smoothstep(.022,.0,abs(texture2D(dt,vec2(an*.55+y*.3,y*.5)).b-.5));float m=1.-vMet;diffuseColor.rgb*=mix(1.,(.3+.75*g+.45*h)*(1.-.7*ck),m);sH=m*(.0016*g+.0011*h-.0016*ck);}
#endif
#endif
#endif""")
r("#ifdef MADE\nvarying float vMk;float mM","#ifdef SKIN\nfloat sH=0.;\n#endif\n#ifdef ROD\nfloat sH=0.;\n#endif\n#ifdef MADE\nvarying float vMk;float mM")
r("{float hh=dq.r*dp.y;\n","{float hh=dq.r*dp.y;\n#ifdef SKIN\nhh+=sH;\n#endif\n#ifdef ROD\nhh+=sH;\n#endif\n")
r("vmM=stuff({def:'SCULPT GOREY'","vmM=stuff({def:'SCULPT GOREY SKIN'");r("hm=stuff({def:'SCULPT GOREY'","hm=stuff({def:'SCULPT GOREY SKIN'");r("rodM=stuff({def:'SCULPT GOREY'","rodM=stuff({def:'SCULPT GOREY ROD'")
r("SK=col('#a9714f')","SK=col('#a37459')");r("BK=col('#4a2a19'),BK2=col('#23120b')","BK=col('#4b3020'),BK2=col('#1d110b')")
r("hand.gl.position.set(0,.09,-.05);","hand.gl.position.set(0,.09,-.05);hand.gl.material.depthTest=staff.gl.material.depthTest=false;")
# ---- snow at night is grey-blue and grained, not a lamp
r("vec3(.42,.52,.67),sn*COLD);","vec3(.27,.33,.41)*(.78+.44*na)*(.85+.3*nb),sn*COLD);")
r("vON=mat3(instanceMatrix)*normal;\n#endif\n#ifdef WOOD","{mat3 im=mat3(instanceMatrix);vON=normalize(im*(normal/vec3(dot(im[0],im[0]),dot(im[1],im[1]),dot(im[2],im[2]))));}\n#endif\n#ifdef WOOD")
r("#ifdef COURSE\n{float cy","#ifdef DRIFT\n{float dn=texture2D(dt,vOP.xz*.55).b*.6+texture2D(dt,vOP.xz*2.3).r*.4;diffuseColor.a=smoothstep(.12,.62,diffuseColor.a+(dn-.5)*1.1);}\n#endif\n#ifdef COURSE\n{float cy")
# ---- one lookup, down the face it lies on, where there were three
r("texture2D(dt,p.xy)*w.z;}\n#ifdef ZED\nvec2 one(","texture2D(dt,p.xy)*w.z;}\nvec4 tri1(vec3 p,vec3 n){n=abs(n);return texture2D(dt,n.x>n.y&&n.x>n.z?p.zy:n.y>n.z?p.xz:p.xy);}\n#ifdef ZED\nvec2 one(")
r("vec4 dq=tri(vec3(dot(vOP,g1)*1.5","vec4 dq=tri1(vec3(dot(vOP,g1)*1.5")
r("vec4 dq=tri(vOP*dp.x,normalize(vON));","#ifdef MADE\nvec4 dq=tri1(vOP*dp.x,vON);\n#else\nvec4 dq=tri(vOP*dp.x,normalize(vON));\n#endif")
r("run=smoothstep(.42,.8,texture2D(dt,vec2((vOP.x+vOP.z)*.9,vOP.y*.08)).b)*(1.-mA.y)","run=smoothstep(.42,.8,f2.b*.55+f1.g*.4)*(1.-mA.y)")
# ---- the long carpet: a border, a pattern, and the middle walked thin
r("const run=new T.MeshStandardMaterial({color:0x1b2c58,roughness:1});for(const[z,l,y]of[[39.5,15,.015],[24.6,1.2,2.415]]){const m=addM(new T.PlaneGeometry(3,l),run,null,false);","""const runT=tex(isTouch?256:512,isTouch?256:512,(g,w,h)=>{g.fillStyle='#22305a';g.fillRect(0,0,w,h);const u=w/64;g.fillStyle='#141b36';g.fillRect(0,0,5*u,h);g.fillRect(59*u,0,5*u,h);g.fillStyle='#8a7340';for(const x of[5,8,55.4,58.4])g.fillRect(x*u,0,.6*u,h);for(let i=0;i<8;i++){const y=(i+.5)*h/8;for(const x of[6.9,57.1]){g.beginPath();g.arc(x*u,y,.9*u,0,7);g.fill()}}g.strokeStyle='#7c6a42';g.lineWidth=.6*u;for(let j=0;j<4;j++){const y=(j+.5)*h/4;for(const x of[20,44]){g.beginPath();g.moveTo(x*u,y-7*u);g.lineTo((x+6)*u,y);g.lineTo(x*u,y+7*u);g.lineTo((x-6)*u,y);g.closePath();g.stroke();g.beginPath();g.moveTo((x-2)*u,y);g.lineTo((x+2)*u,y);g.moveTo(x*u,y-2*u);g.lineTo(x*u,y+2*u);g.stroke()}}
    const d=g.getImageData(0,0,w,h),a=d.data;for(let y=0,i=0;y<h;y++)for(let x=0;x<w;x++,i+=4){const f=fbm(x/w*5,y/h*5,5,4),t=fbm(x/w*40,y/h*40,40,2),mid=Math.exp(-Math.pow((x/w-.5)*3.2,2)),wr=sst(.42,.72,f*.8+mid*.24),k=(.62+.6*t)*((x+y)%2?1:.82);for(let c=0;c<3;c++)a[i+c]=(a[i+c]*(1-wr*.6)+[74,62,50][c]*wr*.6)*k}g.putImageData(d,0,0)});runT.wrapS=runT.wrapT=T.RepeatWrapping;runT.anisotropy=8;const run=new T.MeshStandardMaterial({color:0xffffff,map:runT,roughness:1});for(const[z,l,y]of[[39.5,15,.015],[24.6,1.2,2.415]]){const m=addM(new T.PlaneGeometry(3,l),run,null,false);{const q=m.geometry.attributes.uv;for(let i=0;i<q.count;i++)q.setY(i,q.getY(i)*l/3)}""")
# ---- bottles on the tables: glass, whole, each a little different
span("for(let b=0;b<6;b++){const c=pick(['#2d7f91'","candle(ps,x+.3,.98,z+.45)","""for(let b=0;b<6;b++){const c=pick(['#2d7f91','#9c3a2c','#a87a24','#4f7a3a','#6a7a70']),w=rnd(.055,.1),h=rnd(.1,.2),n=rnd(.07,.16),X=x-.8+b*.3+rnd(-.05,.05),Z=z+rnd(-.42,.42),g=new T.LatheGeometry([[0,0],[w*.9,0],[w,.02],[w,h*.75],[w*.72,h],[w*.3,h+.03],[w*.26,h+n],[w*.36,h+n+.004],[w*.36,h+n+.02],[0,h+n+.02]].map(q=>new T.Vector2(...q)),isTouch?9:14),q=[g,c,X,.98,Z,0,b,0],k=[cyl(w*.24,w*.21,.045,7),'#6a4a2c',X,1.0+h+n+.012,Z];q.k=3.7;k.k=0;ps.push(q,k)}""")
