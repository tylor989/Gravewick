# ================= THE DEAD, REMADE: ANATOMY, SKIN, CLOTH AND BLOOD, SPINES THAT BEND, JAWS THAT OPEN, WOUNDS THAT SHOW =================
def cutout(a,b,new): # replace everything from a up to (not including) b
    global s
    if s.count(a)!=1: raise SystemExit(f'CUT {s.count(a)}: {a[:100]}')
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# --- every point now also knows what it is made of: flesh, blood or cloth
r("let sd,sr,sg,sb,sm;","let sd,sr,sg,sb,sm,sF,sW,sC,sJ;")
r("const col=(h,m=0)=>{C.set(h);return[C.r,C.g,C.b,m]};","const col=(h,m=0,f=0,w=0,c=0)=>{C.set(h);return[C.r,C.g,C.b,m,f,w,c]},made=(f,w,c,...l)=>{for(const k of l){k[4]=f;k[5]=w;k[6]=c}};")
r("sm+=(c[3]-sm)*h};","sm+=(c[3]-sm)*h;sF+=((c[4]||0)-sF)*h;sW+=((c[5]||0)-sW)*h;sC+=((c[6]||0)-sC)*h};")
r("if(c){sr+=(c[0]-sr)*h;sg+=(c[1]-sg)*h;sb+=(c[2]-sb)*h}};","if(c){sr+=(c[0]-sr)*h;sg+=(c[1]-sg)*h;sb+=(c[2]-sb)*h;sF+=((c[4]||0)-sF)*h;sW+=((c[5]||0)-sW)*h;sC+=((c[6]||0)-sC)*h}};")
r("sd=9;sr=sg=sb=sm=0;","sd=9;sJ=9;sr=sg=sb=sm=sF=sW=sC=0;")
r("W=new Float32Array(c),e=st*.55;","W=new Float32Array(c),KN=new Float32Array(c*3),e=st*.55;")
r("M[i]=sm;\n","M[i]=sm;KN[i*3]=sF;KN[i*3+1]=sW;KN[i*3+2]=sC;const jw=sJ;\n")
r("if(sway)W[i]=sway(x,y,z)}","if(jw<.05)W[i]=-clamp(1.15-jw/.03,0,1);else if(sway)W[i]=sway(x,y,z)}")
r("o.setAttribute('sway',new T.BufferAttribute(W,1));o.setIndex(X)","o.setAttribute('sway',new T.BufferAttribute(W,1));o.setAttribute('knd',new T.BufferAttribute(KN,3));o.setIndex(X)")
r("const mixc=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t,a[3]+(b[3]-a[3])*t];","const mixc=(a,b,t)=>{const o=[];for(let i=0;i<7;i++)o.push((a[i]||0)+((b[i]||0)-(a[i]||0))*t);return o};\nconst GUT=col('#7d2f2b',0,.4,1),RAW=col('#5a1512',0,.6,.8),GUM=col('#4a1d20',0,.5,.7);made(1,0,0,ROT,PALE);made(.5,1,0,GORE);made(.3,.5,0,PIT);made(0,0,1,ROPE);")
r("let col0=col('#2a1c16'),HOOD=col('#4a4d4f');","let col0=col('#2a1c16'),HOOD=col('#43464a',0,0,0,1);")
r("const CL=[col('#6a2620'),col('#4a4d4f'),col('#51402f'),col('#6e6458')];","const CL=[col('#5d2a22'),col('#43484c'),col('#4d3f30'),col('#655c50')];made(0,0,1,...CL);")
r("const BLK=col('#241a24'),WINE=col('#5c1720');","const BLK=col('#2a2029',0,0,0,1),WINE=col('#5c1720',0,0,0,1);")
r("const SICK=col('#7f8a4a'),SICK2=col('#b7a04a');","const SICK=col('#7f8a4a',0,1),SICK2=col('#b7a04a',0,1,.5);")
r("DEADB=col('#7f97a3'),HAIR=col('#cfd8dc');","DEADB=col('#7f97a3',0,1),HAIR=col('#cfd8dc');made(0,0,1,NAVY);")
r("const SHR=col('#8fb8b4'),SHR2=col('#2e4f52');","const SHR=col('#8fb8b4',0,0,0,1),SHR2=col('#2e4f52',0,0,0,1);")
# --- a second texture: pores and wrinkles, veins, woven thread, blotches
r("const glowT=tex(128,128,","""const nz=512,zedA=new Uint8Array(nz*nz*4);
for(let y=0,i=0;y<nz;y++)for(let x=0;x<nz;x++,i+=4){const u=x/nz,v=y/nz,w=fbm(u*4,v*4,4,3)-.5,wr=1-Math.min(1,Math.abs(fbm(u*8+w*2,v*20,4,2)-.5)*7),po=vn(u*128,v*128,128);
  zedA[i]=clamp(.5+(fbm(u*32,v*32,32,3)-.5)*.9-wr*.32-(po>.74?(po-.74)*1.6:0),0,1)*255;
  const v1=Math.abs(fbm(u*4+w*1.1,v*4-w*1.3,4,3)-.5),v2=Math.abs(fbm(u*10+w*2,v*10+w*2,10,2)-.5);zedA[i+1]=clamp(sst(.028,.004,v1)+sst(.022,.0,v2)*.55,0,1)*255;
  const tu=u*60,tv=v*60,ov=(Math.floor(tu)+Math.floor(tv))&1,su=Math.sin((tu%1)*3.1416),sv=Math.sin((tv%1)*3.1416);zedA[i+2]=clamp((ov?su*.75+sv*.2:sv*.75+su*.2)*(.6+.7*vn(ov?tu/1|0:tv/1|0,ov?7:19,60))*(.55+.8*fbm(u*12,v*12,12,2)),0,1)*255;
  zedA[i+3]=clamp((fbm(u*6+2,v*6+9,6,4)-.5)*2.1+.5,0,1)*255}
const zedT=dataT(zedA,nz),glowT=tex(128,128,""")
# --- the shader
r("uT},m.fx);","uT},m.fx,m.fx.bend?{zt:{value:zedT}}:null);")
BEND="""
#ifdef ZED
uniform vec3 bend;uniform float jaw;attribute vec3 knd;varying vec3 vK;varying float vTear;
mat3 rx(float a){float c=cos(a),s=sin(a);return mat3(1.,0.,0.,0.,c,s,0.,-s,c);}mat3 ry(float a){float c=cos(a),s=sin(a);return mat3(c,0.,-s,0.,1.,0.,s,0.,c);}mat3 rz(float a){float c=cos(a),s=sin(a);return mat3(c,s,0.,-s,c,0.,0.,0.,1.);}
mat3 zb(float y){float w=smoothstep(.84,1.3,y);return rx(bend.x*w)*ry(bend.y*w)*rz(bend.z*w);}
#endif"""
r("attribute float met,sway;varying float vMet;varying vec3 vWp;\n#endif`).replace(","attribute float met,sway;varying float vMet;varying vec3 vWp;\n#endif"+BEND+"`).replace('#include <beginnormal_vertex>',`#include <beginnormal_vertex>\n#ifdef ZED\nif(sway<0.)objectNormal=rx(-jaw*sway)*objectNormal;else if(position.y>.84)objectNormal=zb(position.y)*objectNormal;\n#endif`).replace(")
r("vMet=met;vec3 wq=","""#ifdef ZED
vK=knd;vTear=max(sway,0.);if(sway<0.)transformed=rx(-jaw*sway)*(position-vec3(0.,-.045,-.01))+vec3(0.,-.045,-.01);else if(position.y>.84)transformed=zb(position.y)*(position-vec3(0.,1.,0.))+vec3(0.,1.,0.);
#endif
vMet=met;vec3 wq=""")
r("+position.y*5.))*sway*.035;","+position.y*5.))*max(sway,0.)*.045;")
r("uniform float dis,ice,hit,cold;\n#endif","uniform float dis,ice,hit,cold,wnd,seed;uniform sampler2D zt;varying vec3 vK;varying float vTear;\n#endif")
r("return texture2D(dt,p.zy)*w.x+texture2D(dt,p.xz)*w.y+texture2D(dt,p.xy)*w.z;}`)","return texture2D(dt,p.zy)*w.x+texture2D(dt,p.xz)*w.y+texture2D(dt,p.xy)*w.z;}\n#ifdef ZED\nvec4 triz(vec3 p,vec3 n){vec3 w=pow(abs(n),vec3(4.));w/=w.x+w.y+w.z;return texture2D(zt,p.zy)*w.x+texture2D(zt,p.xz)*w.y+texture2D(zt,p.xy)*w.z;}\n#endif`)")
r("vec4 dq=tri(vOP*dp.x,normalize(vON));diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);\n#ifdef ZED\n","""vec4 dq=tri(vOP*dp.x,normalize(vON));
#ifndef ZED
diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);
#else
vec4 zq=triz(vOP*3.3+seed,normalize(vON));float zF=clamp(vK.x,0.,1.),zW=clamp(vK.y,0.,1.),zC=clamp(vK.z,0.,1.);
if(vTear>.12&&zC>.5&&texture2D(dt,vec2(vOP.x*1.5+vOP.z*1.1+seed,vOP.y*.42)).b<(vTear-.12)*.42)discard;
diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w*(1.-.7*zF));
{vec3 b=diffuseColor.rgb;float lo=texture2D(dt,vec2(vOP.x+vOP.z*.6,vOP.y)*.8+seed).b;
vec3 fl=b*(.62+1.*zq.a)*(.72+.6*zq.r);fl=mix(fl,fl*vec3(.72,.36,.42),smoothstep(.5,.82,lo)*.9);fl=mix(fl,fl*vec3(.62,.86,.5),smoothstep(.42,.12,lo)*.75);fl=mix(fl,vec3(.035,.02,.05),zq.g*.62*(1.-zW));
vec3 cl=b*(.62+1.35*zq.b)*(.75+.6*zq.a);cl=mix(cl,vec3(.022,.014,.01),smoothstep(.52,.9,lo+vTear*.3)*.72);
b=mix(b,fl,zF);b=mix(b,cl,zC);
float bl=smoothstep(.66,.8,texture2D(dt,vec2(vOP.x*.9-vOP.z*.5,vOP.y*.55)+seed*1.7).b+.12*dq.g)*(1.-.6*vMet)*step(.01,zF+zC);
float wn=wnd>0.?smoothstep(1.08-wnd*.7,1.13-wnd*.7,texture2D(dt,vec2(vOP.x+vOP.z*.7,vOP.y)*1.15+seed*2.3).b+.16*zq.a):0.;
b=mix(b,vec3(.085,.007,.006)*(.5+zq.a),bl*.85);b=mix(b,vec3(.2,.012,.01)*(.35+1.1*zq.r),wn*(1.-.75*vMet));
zW=max(zW,max(bl*.45,wn));b=mix(b,b*vec3(1.1,.75,.72),zW*.5);diffuseColor.rgb=b;}
#endif
#ifdef ZED
""")
r("roughnessFactor=mix(roughnessFactor,.12,ice);","roughnessFactor=mix(roughnessFactor,.5+.35*(1.-zq.r),zF);roughnessFactor=mix(roughnessFactor,.95,zC*.7);roughnessFactor=mix(roughnessFactor,.2+.2*zq.a,zW);roughnessFactor=mix(roughnessFactor,.12,ice);")
r("{vec3 a=dFdx(-vViewPosition),b=dFdy(-vViewPosition),rA=cross(b,normal),rB=cross(normal,a);float dd=dot(a,rA);normal=normalize(abs(dd)*normal-sign(dd)*(dFdx(dq.r)*rA+dFdy(dq.r)*rB)*dp.y);}","""{float hh=dq.r*dp.y;
#ifdef ZED
hh=hh*(1.-.7*zF)+.0052*zq.r*zF+.0034*zq.b*zC-.0022*zq.g*zF;
#endif
vec3 a=dFdx(-vViewPosition),b=dFdy(-vViewPosition),rA=cross(b,normal),rB=cross(normal,a);float dd=dot(a,rA);normal=normalize(abs(dd)*normal-sign(dd)*(dFdx(hh)*rA+dFdy(hh)*rB));}""")
r("const fx={dis:{value:0},ice:{value:0},hit:{value:0},cold:uIce}","const fx={dis:{value:0},ice:{value:0},hit:{value:0},cold:uIce,bend:{value:V()},jaw:{value:0},wnd:{value:0},seed:{value:Math.random()}}")
# --- cloth hangs in deeper folds
r("(.006+.034*low)*Math.sin(a*8+Math.sin(y*4+o.s)*1.3+o.s)+.012*low*Math.sin(a*17+o.s*3+y*3);","(.01+.036*low)*Math.sin(a*8+Math.sin(y*4+o.s)*1.3+o.s)+.012*low*Math.sin(a*17+o.s*3+y*3)+.03*(vn(a*3.2+y*3+o.s*9+30,y*9-a*1.4+40)-.5);")
# --- the face: sunken, torn, and with a jaw of its own
cutout("const headBase=(x,y,z,s,b=ROT)=>{","const HB=[[","""const headBase=(x,y,z,s,b=ROT)=>{const X=Math.abs(x),n=.012*(vn(x*26+40,y*26+z*19+60)-.5);
  add(ell(X,y,z,0,.075,-.03,.143,.158,.172)+n,b);add(ell(X,y,z,0,-.01,.04,.1,.13,.108)+n,b,.05);
  add(cap(X,y,z,.012,.066,.142,.096,.09,.09,.027,.021),b,.022);add(cap(X,y,z,.052,-.028,.122,.126,-.004,.035,.024,.017),b,.022);add(ell(X,y,z,0,-.062,.09,.062,.045,.066),b,.03);
  cut(ell(X,y,z,.137,.075,.05,.035,.05,.06),b,.04);cut(ell(X,y,z,.06,.026,.156,.042,.031,.056),PIT,.014);add(cap(X,y,z,.022,.043,.136,.092,.062,.108,.0125,.011),b,.01);
  add(cap(x,y,z,0,.05,.15,.004,.004,.168,.017,.013),b,.018);cut(ell(X,y,z,.015,-.026,.172,.0145,.027,.034),PIT,.01);
  // cheeks eaten away to the sinew
  cut(ell(X,y,z,.112,-.085,.066,.042,.052,.06),RAW,.022);for(let i=0;i<3;i++)add(cap(X,y,z,.1-i*.012,-.03,.052+i*.024,.076-i*.01,-.15,.07+i*.018,.0085,.0065),RAW,.008);
  cut(ell(X,y,z,0,-.125,.14,.064,.042,.085),PIT,.012);add(cap(X,y,z,0,-.094,.146,.05,-.09,.118,.0125,.01),GUM,.008);
  for(let i=0;i<5;i++){const t=.007+i*.0135,l=(i*7+s*3)%5===0?.012:i===2?.042:.03;add(cap(X,y,z,t,-.096,.153-i*i*.0022,t+.001,-.096-l,.157-i*i*.0022,.0078,.0042),TOOTH,.003)}
  add(ell(X,y,z,.148,.012,-.03,.014,.042,.028),b,.014);
  if(s){cut(ell(x,y,z,-.075,.17,.06,.05,.045,.05),RAW,.012);add(ell(x,y,z,-.062,.145,.045,.05,.052,.055),BONE,.006)}else cut(cap(x,y,z,.03,.17,.1,.09,.05,.125,.011),RAW,.01);
  // the jaw: these points swing when it opens
  const jd=Math.min(cap(X,y,z,.097,-.065,.0,.055,-.182,.095,.022,.024),cap(X,y,z,0,-.205,.13,.052,-.186,.1,.028,.025));if(jd<.09){add(jd+n*.5,b,.014);const gd=cap(X,y,z,0,-.178,.137,.046,-.166,.108,.012,.01);add(gd,GUM,.008);let td=9;for(let i=0;i<5;i++){if((i+s)%4===3)continue;const t=.006+i*.0125;td=Math.min(td,cap(X,y,z,t,-.176,.146-i*i*.0024,t,-.142-(i===3?.012:0),.15-i*i*.0024,.0074,.004))}add(td,TOOTH,.003);const to=ell(x,y,z,.008,-.158,.08,.034,.014,.07);add(to,GUT,.006);sJ=Math.min(jd,gd,td,to)}
  add(cap(x,y,z,0,-.13,-.03,0,-.32,-.05,.047,.055),b,.03);for(const q of[-1,1])add(cap(x,y,z,q*.06,-.1,-.03,q*.022,-.32,.0,.015,.013),b,.014)};
const ribs=(x,y,z,y0,n,rx,rz,c)=>{const X=Math.abs(x),q=Math.hypot(X/rx,(z+.01)/rz);if(z>-.12)for(let i=0;i<n;i++)add(Math.hypot((q-1)*rz,y-(y0-i*.056-X*.34))-.0135,c,.016)},guts=(x,y,z,p,r=.023)=>add(chain(x,y,z,p,r,r*.8)+.004*Math.sin(y*150+x*90),GUT,.008);
""")
# --- four bodies for the Abbey
cutout("const bodies=[","const sleeve=","""const bodies=[
  // a monk, his habit torn open over the ribs
  (x,y,z)=>{robe(x,y,z,CL[0],{w:.95,r:.185,f:.24,s:1,hem:.24});shoulders(x,y,z,CL[0]);add(Math.max(cap(Math.abs(x),y,z,.05,1.56,.0,.27,1.44,0,.125,.13),1.36-y+.05*Math.sin(x*40)+.03*Math.sin(x*90)),col('#451c18',0,0,0,1),.012);
    const w=.03*Math.sin(y*47)+.02*Math.sin(y*91+x*30);cut(ell(x,y,z,-.03,1.2,.24,.165+w,.27,.185),RAW,.012);add(ell(x,y,z,-.01,1.24,-.02,.135,.22,.1),PALE,.012);cut(ell(x,y,z,-.03,1.02,.1,.085,.085,.075),GORE,.02);ribs(x,y,z,1.36,5,.142,.118,BONE);add(cap(x,y,z,0,1.14,.105,0,1.38,.1,.017),BONE,.014);
    guts(x,y,z,[[-.09,1.02,.1],[-.02,.985,.155],[.045,1.01,.15],[.02,.94,.205],[-.06,.9,.215],[-.045,.8,.245],[-.02,.69,.25]]);
    belt(x,y,z,.95,.205,ROPE);add(cap(x,y,z,.09,.94,.2,.12,.52,.27,.02,.022),ROPE,.006);add(sph(x,y,z,.12,.5,.275,.036),ROPE,.006);add(cap(x,y,z,0,1.42,-.03,0,1.72,-.02,.075,.062),ROT,.03)},
  // hooded, wound in chains
  (x,y,z)=>{add(cap(x,y,z,0,1.4,-.03,0,1.72,-.02,.08,.07),PALE,.03);robe(x,y,z,CL[1],{w:.92,r:.165,f:.27,s:4,hem:.2});const a=Math.atan2(x,z);shoulders(x,y,z,CL[1],.095);add(Math.max((Math.hypot(x*.8,z)-(.16+(1.62-y)*.42+.018*Math.sin(a*11)+.01*Math.sin(a*23)))*.7,1.18+.07*Math.sin(a*7)+.05*Math.sin(a*15)-y,y-1.6),HOOD,.015);
    for(const[k,o]of[[.55,1.16],[-.5,1.2]]){const v=y-o-x*k,q=Math.hypot(x*.86,z)-(.2+(1.25-y)*.05);add(Math.hypot(q,v)-.021-.007*Math.sin(a*34),RUST,.006)}
    belt(x,y,z,.93,.18,col('#2c201a'),.03);add(bx(x,y,z,0,.93,.205,.05,.045,.02),GOLD,.004);for(let i=0;i<5;i++)add(sph(x,y,z,.13+i*.007,.86-i*.055,.17+i*.013,.019),BONE,.003);cut(cap(x,y,z,-.12,.9,.25,.0,.68,.3,.022),RAW,.01)},
  // starved to the frame, the belly gone
  (x,y,z)=>{const X=Math.abs(x);add(ell(X,y,z,0,1.29,-.015,.168,.215,.112),PALE);add(cap(X,y,z,0,.88,-.03,0,1.15,-.04,.066,.08),PALE,.06);add(ell(X,y,z,0,.87,0,.148,.095,.108),PALE,.04);add(ell(X,y,z,.075,1.35,.07,.07,.05,.04),PALE,.04);
    cut(ell(x,y,z,.015,1.045,.09,.108,.105,.105),GORE,.022);ribs(x,y,z,1.42,7,.172,.122,BONE);add(cap(x,y,z,0,1.13,.112,0,1.43,.106,.019),BONE,.016);add(cap(X,y,z,.02,1.475,.07,.21,1.5,.0,.02),BONE,.018);add(sph(X,y,z,.225,1.47,-.01,.068),PALE,.05);add(cap(x,y,z,0,1.42,-.03,0,1.72,-.02,.066,.058),PALE,.04);
    for(let i=0;i<9;i++)add(cap(x,y,z,0,.9+i*.075,-.1-.02*Math.sin(i*.4),0,.9+i*.075-.015,-.155,.024,.011),BONE,.018);
    guts(x,y,z,[[-.07,1.03,.05],[.0,1.0,.11],[.07,1.02,.08],[.06,.95,.14],[-.02,.93,.16],[-.07,.89,.14],[-.03,.83,.18],[.05,.79,.19],[.045,.66,.215]],.025);
    if(y<1)robe(x,y,z,CL[2],{w:.92,r:.148,f:.17,s:7,hem:.5});belt(x,y,z,.885,.163,ROPE,.02)},
  // a knight, stove in and shot through
  (x,y,z)=>{const mail=col('#4a4744',.7),X=Math.abs(x),m=Math.sin(x*88+Math.floor(y*30)*2)*Math.sin(z*88)*.005;add(cap(x,y,z,0,1.4,-.01,0,1.72,.01,.1,.09),mail,.02);robe(x,y,z,CL[3],{w:.95,r:.175,f:.22,s:9,hem:.3});if(y<.98&&y>.6)add(Math.max((Math.hypot(x*.86,z)-(.2+(.95-y)*.24)-m)*.75,.66+.04*Math.sin(x*30+z*20)-y),mail,.006);
    add(ell(X,y,z,0,1.28,.01,.225,.26,.175),STEEL,.012);cut(ell(x,y,z,.12,1.2,.2,.09,.075,.055),STEEL,.02);cut(cap(x,y,z,-.15,1.38,.18,.0,1.14,.21,.02,.013),GORE,.008);add(cap(x,y,z,0,1.05,.16,0,1.46,.15,.02,.012),STEEL,.03);for(let i=0;i<3;i++)add(Math.hypot(Math.hypot(x*.86,z)-(.19+i*.02),y-(1-i*.06))-.026,i%2?RUST:STEEL,.008);for(let i=0;i<3;i++)add(ell(X,y,z,.265+i*.02,1.53-i*.045,-.01,.115-i*.008,.055,.12-i*.008),i%2?RUST:STEEL,.006);add(Math.hypot(Math.hypot(x,z)-.12,y-1.55)-.035,STEEL,.01);
    for(const[a,b,c,d,e,f]of[[.09,1.34,.14,.2,1.46,.44],[-.12,1.08,.12,-.2,1.12,.42],[.13,1.42,-.1,.2,1.6,-.36]]){add(cap(x,y,z,a,b,c,d,e,f,.0135),col('#6b4a2c'),.004);const k=clamp(((x-d)**2+(y-e)**2+(z-f)**2)**.5/.09,0,1);if(k<1)add(Math.max(cap(x,y,z,d,e,f,d+(d-a)*.02,e+(e-b)*.02,f+(f-c)*.02,.036),Math.min(Math.abs(x-d),Math.abs(y-e))-.009),col('#a89c86'),.004)}
    if(z>.1&&X<.13&&y<1.02)add(bx(x,y,z,0,.72,.255+(.95-y)*.2,.1,.27,.014),col('#7a1f1c',0,0,0,1),.006)}];
""")
r("add(cap(x,y,z,0,0,0,0,-.35,0,.055,.036),PALE);add(ell(x,y,z,.01,-.13,.01,.052,.11,.05),PALE,.03);add(sph(x,y,z,0,-.365,-.01,.044),BONE,.03);cut(cap(x,y,z,.05,-.1,.03,.045,-.24,.02,.016),GORE,.01)}","add(cap(x,y,z,0,0,0,0,-.35,0,.05,.031),PALE);add(ell(x,y,z,.012,-.12,.014,.046,.095,.046),PALE,.03);add(sph(x,y,z,0,-.365,-.01,.043),BONE,.024);cut(cap(x,y,z,.05,-.07,.035,.045,-.26,.03,.024),RAW,.012);add(cap(x,y,z,.022,-.08,.012,.018,-.28,.01,.014),BONE,.008)}")
# --- hands with long broken fingers, a forearm open to the two bones
cutout("const claw=(b,arm)=>","const legF=","""const claw=(b,arm)=>(x,y,z)=>{const n=.006*(vn(x*50+30,y*40+z*30+70)-.5);add(cap(x,y,z,0,0,0,0,-.29,0,.041,.026)+n,b);add(ell(x,y,z,.004,-.09,-.004,.045,.085,.04),b,.02);
  if(arm){add(Math.max(Math.hypot(x,z)-(.062-y*-.05),Math.abs(y+.14)-.12),STEEL,.008);add(Math.hypot(Math.hypot(x,z)-.055,y+.26)-.014,GOLD,.006)}else{cut(ell(x,y,z,.02,-.17,.035,.026,.085,.03),RAW,.01);add(cap(x,y,z,.02,-.06,.012,.014,-.28,.014,.0125),BONE,.006);add(cap(x,y,z,-.004,-.08,.018,-.006,-.28,.014,.0105),BONE,.006)}
  add(ell(x,y,z,0,-.345,.006,.045,.058,.021)+n,b,.022);
  for(let i=0;i<4;i++){const a=(i-1.5)*.026,s=i===0||i===3?.86:1,k=a*1.7,p=[[a,-.385,.01],[a*1.35,-.448*s-.012,.036],[k,-.51*s-.012,.044],[k*1.06,-.565*s-.012,.03]];add(cap(x,y,z,0+a*.6,-.32,.016,a,-.385,.018,.009),b,.008);add(chain(x,y,z,p,.0125,.0098),b,.008);for(let j=1;j<3;j++)add(sph(x,y,z,...p[j],.0142),b,.006);add(cap(x,y,z,k*1.06,-.565*s-.012,.03,k*1.12,-.64*s-.012,.058,.0098,.0025),HEM,.005)}
  add(chain(x,y,z,[[.035,-.33,.01],[.074,-.378,.035],[.075,-.43,.058]],.0145,.0095),b,.012);add(cap(x,y,z,.075,-.43,.058,.07,-.485,.085,.009,.0025),HEM,.005)};
""")
cutout("const legF=","// the Abbot","""const legF=(x,y,z)=>{const a=Math.atan2(x,z),n=.006*(vn(x*50+30,y*40+z*30+70)-.5);add(cap(x,y,z,0,.02,0,.0,-.27,.02,.066,.04)+n,PALE);add(cap(x,y,z,0,-.27,.02,0,-.52,-.012,.038,.028)+n,PALE,.02);add(ell(x,y,z,0,-.35,-.022,.036,.09,.036),PALE,.02);add(sph(x,y,z,0,-.27,.034,.042),BONE,.016);cut(ell(x,y,z,.012,-.42,.045,.018,.065,.03),RAW,.01);
  add(Math.max(cap(x,y,z,0,.05,0,0,-.34,.012,.088,.07)+.008*Math.sin(a*5+y*24),-.3+.05*Math.sin(a*3+1)+.035*Math.sin(a*7)-y)*.85,col('#3a2f27',0,0,0,1),.008);
  add(ell(x,y,z,0,-.565,.05,.04,.032,.092),PALE,.02);for(let i=0;i<4;i++)add(cap(x,y,z,(i-1.5)*.019,-.572,.115,(i-1.5)*.021,-.58,.152-Math.abs(i-1)*.006,.0125,.0095),PALE,.006);cut(y+.6,null,.004)};
""")
r("[-.12,-.64,-.12],[.12,.09,.14]","[-.13,-.71,-.12],[.13,.09,.15]")
r("cut(cap(x,y,z,.02,1.24,.36,-.03,.86,.4,.022),GORE,.02);if(y<.95)robe","cut(cap(x,y,z,.03,1.26,.37,-.05,.84,.41,.045,.03),GORE,.02);guts(x,y,z,[[.03,1.16,.33],[-.03,1.1,.37],[.03,1.03,.38],[-.04,.96,.39],[.0,.89,.4],[-.05,.8,.4],[-.03,.66,.42]],.028);if(y<.95)robe")
# --- finer models up close, and phones get them too
r("const far=sculpt(fn,lo,hi,st*2.05,sway,.004);const g=[Q.lod||!isTouch?sculpt(fn,lo,hi,st*1.35,sway):far,far,","const far=sculpt(fn,lo,hi,st*1.95,sway,.003);const g=[sculpt(fn,lo,hi,st*(isTouch?1.08:.92),sway),far,")
r("low:{pr:1.25,ao:0,rays:0,shadow:1024,mist:0,lod:0,","low:{pr:1.4,ao:0,rays:0,shadow:1024,mist:0,lod:3.6,")
# --- eyes: a wet ball deep in the socket with a burning centre
r("const eyeB=new T.IcosahedronGeometry(.0165,1),eyeM=basic(0xffb629,7),houndEyeM=basic(0x4fd0ff,9);","""const eyePair=(X,Y,Z,R,k)=>{const P=[],K=[];for(const s of[-1,1]){const g=new T.IcosahedronGeometry(R,3).toNonIndexed(),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),c=Math.acos(clamp(z/R,-1,1)),v=c<.36?1:c<.6?.16*k:.02+.02*vn(x*900+50,y*900+50);P.push(x+s*X,y+Y,z+Z);K.push(v,c<.36?v*(c<.18?1.25:.75):v*.7,c<.36?v*(c<.18?2.2:.7):v*1.1)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(K,3));return g},eyeMat=(c,k)=>{const m=basic(c,k);m.vertexColors=true;return m};
const eyeB=eyePair(.06,.026,.112,.0245,1),houndEyeB=eyePair(.075,.045,.114,.024,1),eyeM=eyeMat(0xff9a1c,6.5),houndEyeM=eyeMat(0x4fd0ff,9);
const spine=(s)=>{s.uniforms.bend=spine.u;s.vertexShader='uniform vec3 bend;\\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
if(position.y>.84){float w=smoothstep(.84,1.3,position.y);vec3 q=position-vec3(0.,1.,0.);float c=cos(bend.z*w),n=sin(bend.z*w);q=vec3(c*q.x-n*q.y,n*q.x+c*q.y,q.z);c=cos(bend.y*w);n=sin(bend.y*w);q=vec3(c*q.x+n*q.z,q.y,c*q.z-n*q.x);c=cos(bend.x*w);n=sin(bend.x*w);transformed=vec3(q.x,c*q.y-n*q.z,n*q.y+c*q.z)+vec3(0.,1.,0.);}`)};""")
r("for(const s of[-1,1]){const e=addM(eyeB,hd?houndEyeM:eyeM,z.head,false);e.position.set(s*ex,ey,ez)}","addM(hd?houndEyeB:eyeB,hd?houndEyeM:eyeM,z.head,false);")
r("const hd=dog,ex=hd?.075:.066,ey=hd?.045:.03,ez=hd?.122:.118;","const hd=dog;")
# --- everything above the waist hangs from a bending spine
r("e.position.y=-.45}}g.scale.setScalar(z.scale);scene.add(g);return z;","""e.position.y=-.45}}
  if(!dog){const u=m.fx.bend,A=z.tor=new T.Group(),B=new T.Group();A.position.y=1;B.position.y=-1;for(const c of[...z.body.children])B.add(c);A.add(B);z.body.add(A);const dm=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking});dm.onBeforeCompile=q=>{spine.u=u;spine(q)};z.body.customDepthMaterial=dm}
  g.scale.setScalar(z.scale);scene.add(g);return z;""")
r("out.push([p.x+Math.sin(a)*.12*s,p.y+1.82*s,p.z+Math.cos(a)*.12*s,.29*s,1],[p.x,p.y+1.25*s,p.z,.42*s,0],[p.x,p.y+.6*s,p.z,.42*s,0]);return out}","{const b=z.tor?z.tor.rotation.x:0,h=.12+.8*Math.sin(b),t=.25*Math.sin(b);out.push([p.x+Math.sin(a)*h*s,p.y+(1.02+.8*Math.cos(b))*s,p.z+Math.cos(a)*h*s,.29*s,1],[p.x+Math.sin(a)*t*s,p.y+1.25*s,p.z+Math.cos(a)*t*s,.42*s,0],[p.x,p.y+.6*s,p.z,.42*s,0])}return out}")
r("z.fx.dis.value=z.fx.ice.value=z.fx.hit.value=0;z.head.visible=true;","""z.fx.dis.value=z.fx.ice.value=z.fx.hit.value=z.fx.wnd.value=z.fx.jaw.value=0;z.fx.seed.value=Math.random();z.head.visible=true;z.jo=0;
  if(z.tor){z.fx.bend.value.set(0,0,0);z.tor.rotation.set(0,0,0);z.ch={h:rnd(.12,.42),lp:Math.random()<.5?0:1,lm:Math.random()<.6?rnd(.3,1):rnd(0,.2),ar:[rnd(0,1),rnd(0,1)],tw:rnd(-.16,.16),sd:rnd(-.22,.22),at:Math.random()<.5?0:1};if(!z.big&&type!=='garg'&&type!=='wraith'){const q=rnd(.9,1.08);z.body.scale.set(q,1,rnd(.92,1.06));z.head.scale.set(rnd(.95,1.06)/q,rnd(.94,1.09),1)}}""")
# --- how they move
cutout("  z.legs[0].rotation.x=Math.sin(ph)*sw;z.legs[1]","function pickWin()","""  // a lurching walk: one leg drags, the back is bent, the head hangs and jerks, the mouth works
  const ch=z.ch,run=clamp((mv-2.6)/2,0,1),near=z.state==='chase'?clamp((5.5-dist)/3.5,0,1):0,lim=z.big?.12:ch.lm*(1-run*.65),T0=z.big?1.5:.95,s0=Math.sin(ph),bad=ch.lp;
  const k2=z.atk>0?sst(.58,.44,z.atk):0,wind=z.atk>0?sst(T0,.64,z.atk)*(1-k2):0,blow=k2*sst(0,.28,z.atk);
  for(let i=0;i<2;i++){const q=i?Math.sin(ph+3.1416+lim*.6):s0,b=i===bad;z.legs[i].rotation.x=(q*(b?1-lim*.6:1)-(b?lim*.28:0))*-sw;z.legs[i].rotation.z=(i?1:-1)*(.03+(b?lim*.1:0));z.legs[i].position.y=.62+(b?0:.03*sw*Math.max(0,Math.cos(ph+(i?3.1416:0))))}
  const drop=(bad?-s0:s0)*lim,tw=z.t*(.7+ch.lm*.3)+ch.h*30,jerk=tw%4.3<.22?Math.sin(tw*46)*.5:0;
  z.body.position.y=-.03*sw*(.5+.5*Math.cos(ph*2))-.045*sw*Math.max(0,drop);z.body.rotation.x=.05;z.body.rotation.z=s0*.04+drop*.05;
  const br=z.state==='break'?Math.sin(z.t*9):0,pit=(z.big?.1+ch.h*.3:ch.h)+run*.2+near*.06-wind*.34+blow*.42+Math.sin(ph*2)*.03*sw+Math.abs(br)*.12,twi=ch.tw+s0*.13*sw+(ch.at?-1:1)*(wind*.55-blow*.62)+br*.18,rol=drop*.13+ch.sd*.45+Math.sin(z.t*.8)*.03;
  z.tor.rotation.set(pit,twi,rol);z.fx.bend.value.set(pit,twi,rol);
  z.head.rotation.set(-pit*.8+Math.sin(z.t*1.7)*.09-wind*.2+jerk*.25,-twi*.7+Math.sin(z.t*.9)*.16+jerk,ch.sd+Math.sin(ph)*.1+jerk*.4);
  z.jo=Math.max(0,(z.jo||0)-dt*1.1);{const j=Math.max(.08+.06*Math.sin(z.t*2.2+ch.h*20)+near*.12,Math.min(1,z.jo*1.6)*.62+(z.jo>0?Math.sin(z.t*31)*.03:0),wind*.75,blow*.6);z.fx.jaw.value+=(j-z.fx.jaw.value)*Math.min(1,dt*13)}
  const up=Math.max(near,run*.45,z.crowd*.6);
  for(let i=0;i<2;i++){const a=z.arms[i],hit_=i===ch.at,sg=i?1:-1;let x=-(.12+ch.ar[i]*.55)*(1-up)-(1.12+ch.ar[i]*.4)*up+Math.sin(ph+(i?0:3.1416))*.3*sw*(1-up*.7)+Math.sin(z.t*2.1+i*2)*.07,f=-.25-ch.ar[i]*.5-up*(.35-ch.ar[i]*.3)+Math.sin(z.t*2.3+i)*.1,zz=sg*(.1+run*.16);
    if(br){x=-1.75-(i?br:-br)*.75;f=-.5}if(z.atk>0){const wx=hit_?-2.75:-1.25,sx=hit_?-.75:-1.1,on=Math.min(1,wind+blow);x+=((wx*wind+sx*blow)/Math.max(.01,wind+blow)-x)*on;f+=((hit_?-.95*wind-.12*blow:-.5)-f)*on;zz+=((hit_?sg*(.5*wind-.35*blow):sg*.1)-zz)*on}
    a.rotation.set(x-pit*.85+z.crowd*.35,0,zz);a.fore.rotation.x=f-z.crowd*.6;a.fore.rotation.z=sg*-.05}
  if(z.cast>0)for(const a of z.arms){a.rotation.x=-2.5-pit*.7+Math.sin(z.t*20)*.05;a.fore.rotation.x=-.35}
  g.rotation.z=s0*.02;if(z.arm&&z.big&&mapId&&z.type==='boss'){const a=z.arms[1];if(z.dash>0){z.body.rotation.x=.3;a.rotation.x=-1.7-pit*.8;a.fore.rotation.x=-.1}else if(z.stag>0){z.body.rotation.x=.4;for(const q of z.arms)q.rotation.x=-.5+Math.sin(z.t*3)*.1}else if(z.cast>0){z.arms[0].rotation.x=-1;a.rotation.x=-2.7;a.fore.rotation.x=-.2}}
  return true;
}
""")

# --- wounds open as they are hurt, and blood is left on the floor
r("z.hp-=dmg;z.fx.hit.value=1;reel(z,dmg);","z.hp-=dmg;z.fx.hit.value=1;reel(z,dmg);if(z.type!=='garg'&&z.type!=='wraith'){z.fx.wnd.value=clamp(1-z.hp/z.max,0,1);if(dmg>z.max*.12)z.jo=.5}")
r("  z.fl=z.par=z.gl0=0;z.how=howDies(z,o);","  z.fl=z.par=z.gl0=0;z.fx.jaw.value=.55;z.how=howDies(z,o);")
r("  if(z.rise>0){z.rise-=dt/1.5;","  if(z.rise>0){z.fx.jaw.value=.45+.15*Math.sin(z.t*9);z.rise-=dt/1.5;")
r("window.gravewick={","window.gravewick={rayZeds,zGeo,wGeo,")
# --- mangy hides, and eyes set deep, for the beasts
r("const FUR=col('#2b1b1c'),FUR2=col('#4a2a26'),CY=col('#7fe6ff');","const FUR=col('#3a2524',0,.75,.2),FUR2=col('#6a2f2a',0,.6,.7),CY=col('#7fe6ff');")
r("const WF=col('#8d9ba6'),WD=col('#3c4754'),WL=col('#d5dfe6');","const WF=col('#8d9ba6',0,.55),WD=col('#3c4754',0,.55),WL=col('#d5dfe6',0,.4);")
r("houndEyeB=eyePair(.075,.045,.114,.024,1)","houndEyeB=eyePair(.072,.044,.112,.0185,1)")
r("add(cap(X,y,z,.05,.075,.1,.03,.03,.2,.022,.015),FUR2,.025);","add(cap(X,y,z,.05,.075,.1,.03,.03,.2,.022,.015),FUR2,.025);add(cap(X,y,z,.034,.066,.155,.102,.082,.085,.019,.014),FUR2,.012);for(let i=0;i<3;i++)add(cap(X,y,z,.012,.012-i*.004,.2+i*.045,.05,-.012,.19+i*.045,.0085),FUR2,.01);")
# --- the sculptor, many times quicker: no colour while only the shape is being felt out, plain square roots
r("let sd,sr,sg,sb,sm,sF,sW,sC,sJ;","let sd,sr,sg,sb,sm,sF,sW,sC,sJ,bare=false;const hy2=(a,b)=>Math.sqrt(a*a+b*b),hy3=(a,b,c)=>Math.sqrt(a*a+b*b+c*c);")
r("sd+=(d-sd)*h-0;sd-=k*h*(1-h);sr+=","sd+=(d-sd)*h-0;sd-=k*h*(1-h);if(bare)return;sr+=")
r("sd+=(e-sd)*h+k*h*(1-h);if(c){","sd+=(e-sd)*h+k*h*(1-h);if(c&&!bare){")
r("const mixc=(a,b,t)=>{const o=[];","const mixc=(a,b,t)=>{if(bare)return a;const o=[];")
i=s.index("/* ============ SCULPTING");j=s.index("/* ============ PARTICLES")
import re
def hyp(t):
    out='';k=0
    while True:
        m=t.find('Math.hypot(',k)
        if m<0: return out+t[k:]
        out+=t[k:m];p=m+11;d=1;c=0
        while d:
            ch=t[p]
            if ch in '([{':d+=1
            elif ch in ')]}':d-=1
            elif ch==',' and d==1:c+=1
            p+=1
        out+={1:'hy2(',2:'hy3('}[c];k=m+11
s=s[:i]+hyp(s[i:j])+s[j:]
i=s.index("/* ============ ENEMIES ============ */");j=s.index("function makeZed(type){");s=s[:i]+hyp(s[i:j])+s[j:]
r("const n=[0,1,2].map(i=>Math.ceil((hi[i]-lo[i])/st)+1),","bare=true;const n=[0,1,2].map(i=>Math.ceil((hi[i]-lo[i])/st)+1),")
r("Nn.set([a,b,g],i*3);f(x,y,z);const r=sr","Nn[i*3]=a;Nn[i*3+1]=b;Nn[i*3+2]=g;bare=false;f(x,y,z);bare=true;const r=sr")
r("if(sway)W[i]=sway(x,y,z)}\n  const o=new T.BufferGeometry();","if(sway)W[i]=sway(x,y,z)}\n  bare=false;const o=new T.BufferGeometry();")
# --- phones look at each surface from one side instead of three
r("vec4 triz(vec3 p,vec3 n){","""vec2 one(vec3 p,vec3 n){n=abs(n);return n.x>n.y&&n.x>n.z?p.zy:n.y>n.z?p.xz:p.xy;}
#ifdef LITE
#define tri(p,n) texture2D(dt,one(p,n))
#define triz(p,n) texture2D(zt,one(p,n))
#else
vec4 triz(vec3 p,vec3 n){""")
r("texture2D(zt,p.xy)*w.z;}\n#endif`)","texture2D(zt,p.xy)*w.z;}\n#endif\n#endif`)")
r("m=stuff({def:'SCULPT ZED',fx","m=stuff({def:isTouch?'SCULPT ZED LITE':'SCULPT ZED',fx")
# --- and it looks at big blocks before small ones
r("for(let Z=0;Z<n[2];Z+=5)for(let Y=0;Y<n[1];Y+=5)for(let X=0;X<n[0];X+=5){const d=","""const BX=Math.ceil(n[0]/10),BY=Math.ceil(n[1]/10),big=new Float32Array(BX*BY*Math.ceil(n[2]/10));for(let i=0;i<big.length;i++){const d=f(lo[0]+(i%BX*10+4.5)*st,lo[1]+((i/BX|0)%BY*10+4.5)*st,lo[2]+((i/BX/BY|0)*10+4.5)*st);big[i]=Math.abs(d)>st*9.4+.035?d:0}
  for(let Z=0;Z<n[2];Z+=5)for(let Y=0;Y<n[1];Y+=5)for(let X=0;X<n[0];X+=5){const bg=big[(X/10|0)+(Y/10|0)*BX+(Z/10|0)*BX*BY];if(bg){for(let z=Z;z<Z+5&&z<n[2];z++)for(let y=Y;y<Y+5&&y<n[1];y++)F.fill(bg,X+y*sx[1]+z*sx[2],Math.min(X+5,n[0])+y*sx[1]+z*sx[2]);continue}const d=""")
r("st*(isTouch?1.08:.92)","st*(isTouch?1.18:.95)")
