# ---- THE TWO GREAT BOSSES REBUILT: the Winter King in frozen plate, and the Bellfounder under his own bronze ----
r("lg=fn===legF?1:","lg=fn===legF||fn.leg?1:")
# frost that lies on whatever faces the sky, and keeps rust off cold steel
r("uniform float dis,ice,hit,cold,wnd,seed,hr;","uniform float dis,ice,hit,cold,wnd,seed,hr,fro;")
r("zRu=smoothstep(.5,.64,lo*.62+zf.a*.4)*(1.-.65*go);","zRu=smoothstep(.5,.64,lo*.62+zf.a*.4)*(1.-.65*go)*(1.-fro);")
r("""#ifdef HUGE
b*=mix(vec3(1.),""","""if(fro>0.&&vK.x<1.1){float fz=smoothstep(.42,.8,vON.y*.62+.42*lo+.1*zf.a)*fro;b=mix(b,vec3(.22,.45,.74)*(.5+.7*zq.a),fz*(1.-.55*hr)*.8);b*=1.-.48*hr*fro;}
#ifdef HUGE
b*=mix(vec3(1.),""")
r("wnd:{value:0},seed:{value:Math.random()},hide:","wnd:{value:0},fro:{value:0},seed:{value:Math.random()},hide:",2)
r("(1.-vMet)*step(hide.y+hide.z,.01);vec3 bn","(1.-vMet)*step(hide.y+hide.z,.01)*(1.-fro);vec3 bn")
r("b=mix(b,fl,zF);b=mix(b,cl,zC);","fl=mix(fl,vec3(dot(fl,vec3(.36)))*vec3(.5,.92,1.4),.85*fro*step(vK.x,1.1));b=mix(b,fl,zF);b=mix(b,cl,zC);")
KING=r"""// the Winter King: black plate stove in over a heart of ice, wolf pelts, a crown of broken swords
const KST=col('#5d7086',.36),KST2=col('#28323f',.33),KTR=col('#c9cfcc',.45),KCL=col('#252a33',0,0,0,1),KSK=col('#6f8593',0,1,.1),ICH=col('#58ccff',0,2.1),ICH2=col('#2a8fd0',0,1.5),IPALE=col('#c4e4f4',.05);made(0,0,0,ICED);
const lame=(rr,y,a,y0,r0,h,fl,c,sc=.014)=>{const e=y0-h+sc*Math.cos(a*7);add(Math.max(Math.abs(rr-(r0+(y0-y)*fl))-.02,y-y0,e-y)*.8,y<e+.018?KTR:c,.004)};
const kgB=(x,y,z)=>{const X=Math.abs(x),a=Math.atan2(x,z),rr=hy2(x*.84,z);
  robe(x,y,z,KCL,{w:.98,r:.17,f:.17,s:3,hem:.2});sd=Math.max(sd,y-.99);
  add(cap(x,y,z,0,1.42,-.03,0,1.72,-.03,.1,.085),KSK,.03);
  // breastplate: a chest over a waist, keeled down the middle
  add(ell(X,y,z,0,1.2,-.01,.215,.3,.165),KST2,.01);add(ell(X,y,z,.1,1.345,.035,.165,.15,.155),KST,.035);add(ell(X,y,z,.0,1.36,-.05,.27,.19,.17),KST,.04);add(cap(X,y,z,0,1.03,.165,0,1.42,.185,.012,.02),KST,.05);
  for(let i=0;i<3;i++)add(ell(X,y,z,.058,1.17-i*.062,.112-i*.002,.062,.032,.05),i%2?KST2:KST,.008);
  if(z>0)cut(Math.abs(hy2(X-.1,(y-1.35)*1.05)-.125)-.0035+(z<.06?.02:0),KST2,.006);
  // the hole in it, the ribs behind, and what still beats there
  {const w=.02*Math.sin(Math.atan2(y-1.26,x+.09)*7)+.012*Math.sin(Math.atan2(y-1.26,x+.09)*13+1);cut(ell(x,y,z,-.088,1.265,.19,.098+w,.13+w,.13),PIT,.006);}
  // gorget
  add(Math.max(Math.abs(hy2(x*.95,z+.015)-(.125+(1.6-y)*.36+.012*Math.cos(a)))-.014,y-1.625-.03*Math.cos(a*2),1.47-y)*.8,y>1.6+.03*Math.cos(a*2)?KTR:KST,.008);
  // belt, a wolf's skull for a buckle, and the lames below it
  for(let i=0;i<4;i++)lame(rr,y,a,1.0-i*.07,.196+i*.034,.088,.72,i%2?KST2:KST);
  add(hy2(hy2(x*.86,z)-.2,y-1.02)-.024,LEA,.006);
  add(ell(X,y,z,0,1.025,.215,.052,.045,.04),BONE,.006);add(cap(X,y,z,0,1.0,.235,0,.93,.27,.033,.019),BONE,.016);cut(ell(X,y,z,.026,1.02,.252,.014,.012,.02),PIT,.004);cut(ell(X,y,z,.008,.93,.29,.006,.01,.012),PIT,.003);
  // plates on the thighs, and a torn cloth between
  {const u=X-.15-(.8-y)*.1,q=z-(.3+(.8-y)*.16);if(z>-.05)add(Math.max(Math.abs(q+u*u*3)-.02,Math.abs(u)-.082+.055*sst(.68,.5,y),y-.8,.5+Math.abs(u)*.5-y)*.7,Math.abs(u)>.058||y<.53+Math.abs(u)*.5?KTR:KST,.005)}
  if(z>.05&&X<.12&&y<.92)add(bx(x,y,z,.01*Math.sin(y*12),.55,.28+(.95-y)*.2+.012*Math.sin(x*40),.058-.022*sst(.6,.25,y),.36,.02)+(y<.45?.06*sst(.45,.2,y)*Math.abs(Math.sin(x*47+1)):0),Math.abs(X-.055)<.008?KTR:KCL,.006);
  // shoulders: three plates and a rim, the topmost driven through with ice
  for(let i=0;i<3;i++){const px=X-.3-i*.022,py=y-1.5+i*.062,o=ell(px,py,z,0,0,-.01,.15-i*.008,.115,.165-i*.01);add(Math.max(Math.abs(o)-.011,-.012-py-px*.25)*.85,-.012-py-px*.25>-.022?KTR:i%2?KST2:KST,.005)}
  // the pelt: over the back of the shoulders, with a wolf's head still on it
  add(ell(X,y,z,.13,1.53,-.12,.26,.085,.17)+fuzz(x,y,z)*1.4,FURG,.03);add(ell(x,y,z,0,1.4,-.2,.25,.22,.09)+fuzz(x,y,z)*1.4,FURG,.05);
  // cloak
  if(z<.1&&y<1.5){const w=.27+(1.5-y)*.2,h=.12+.09*Math.sin(x*17)+.05*Math.sin(x*41+1);add(Math.max(Math.abs(z+.215+(1.5-y)*.17+(.02+.014*(1.5-y))*Math.sin(x*19+Math.sin(y*3)*1.2)-.5*x*x)-.024,X-w,h-y)*.68,mixc(KCL,HEM,sst(.7,.1,y)*.5),.01)}};
const KSK2=col('#93a5ab',0,0,.25);
const kgT=B=>{mane(3600,.005,.12,.9,1.9,{y:[1.3,1.7]})(B);tatter(38,.14,.45,.22,.028)(B);if(B.lv===2)return;const R=B.R;
  // ice grown up out of the back and the shoulders
  for(const s of[-1,1])for(const[x,y,z,dx,dy,dz,l,q]of[[.3,1.58,-.04,.34,.94,-.1,.44,.042],[.38,1.53,-.02,.72,.68,.05,.27,.03],[.22,1.58,-.1,.16,.97,-.26,.36,.034],[.33,1.56,-.12,.55,.75,-.4,.3,.03],[.12,1.52,-.22,.14,.82,-.55,.4,.034],[.4,1.46,.05,.86,.35,.32,.17,.022]]){const k=l*(.8+R()*.4),j=(R()-.5)*.03;B.tube([[s*x,y-.05,z],[s*(x+dx*k*.35)+j,y+dy*k*.35,z+dz*k*.35],[s*(x+dx*k*.75)+j,y+dy*k*.75,z+dz*k*.75],[s*(x+dx*k),y+dy*k,z+dz*k]],q,.002,ICED,0,IPALE);for(let i=0;i<3;i++){const a=R()*6.283;B.tube([[s*x+Math.sin(a)*q,y-.03,z+Math.cos(a)*q],[s*(x+dx*.1)+Math.sin(a)*q*1.8,y+.07+R()*.05,z+dz*.1+Math.cos(a)*q*1.8]],q*.45,.001,ICED,0,IPALE)}}
  // the heart, and the ribs over it
  B.lump(-.08,1.262,.105,.05,.066,.042,ICH,0,.35);B.lump(-.05,1.305,.1,.03,.034,.03,ICH,0,-.4);for(const[a,b]of[[-.12,1.33],[-.045,1.36],[-.03,1.21],[-.13,1.2]])B.tube([[-.075,1.27,.11],[(a-.075)/2,(b+1.27)/2,.13],[a*1.25,b,.12]],.012,.004,ICH2,0,ICED);
  for(let i=0;i<5;i++){const y=1.372-i*.052,k=i===2?.6:1;B.tube([[-.215,y-.03,.07],[-.18,y-.004,.125],[-.18+.075*k,y+.004,.168],[-.18+.16*k,y-.014,.186]],.0135,.0095,KSK2,0,mixc(KSK2,ICED,.4))}
  // rivets, and icicles along the plates
  for(const s of[-1,1])for(let i=0;i<7;i++){const a=.25+i*.17;B.lump(s*Math.sin(a)*.23,1.012,Math.cos(a)*.2+.016,.008,.008,.008,KTR)}
  for(let i=0;i<34;i++){const a=(R()-.5)*3.6,q=.29+R()*.02,y=.76+R()*.03;B.tube([[Math.sin(a)*q/.84,y,Math.cos(a)*q],[Math.sin(a)*q/.84,y-.05-R()*.1,Math.cos(a)*q+.004]],.0065,.0008,ICED,.05,IPALE)}
  // frost running from the wound
  for(let i=0;i<(B.lv?5:9);i++){const a=i*.42+R();B.creep(-.088+Math.sin(a)*.13,1.265+Math.cos(a)*.16,.19,Math.sin(a),Math.cos(a),0,6+R()*9|0,.018,.0036,.0008,ICH2,.9,0,.2)}};
const kgH=(x,y,z)=>{headBase(x,y,z,1,KSK);const X=Math.abs(x),a=Math.atan2(x,z+.03),r=hy2(x*1.04,z+.03);
  // the crown: a band beaten onto the skull, with broken blades standing in it
  add(Math.max(Math.abs(r-.183)-.012,Math.abs(y-.118-.012*Math.cos(a*2))-.03)*.85,Math.abs(Math.abs(y-.118-.012*Math.cos(a*2))-.024)<.008?KTR:KST2,.008);
  for(let i=0;i<11;i++){const b=(i-5)*.571,H=[.2,.31,.16,.38,.3,.56,.27,.42,.13,.34,.24][i],sn=Math.sin(b),cs=Math.cos(b),u=x*cs-(z+.03)*sn,v=x*sn+(z+.03)*cs-.18-(y-.12)*.13;if(v<-.1||y<.09)continue;const t=(y-.12)/H,w=.043*(1-.25*t)*(H>.3?Math.min(1,(1.02-t)*3.4):1),th=.021,cu=H>.3?t-1:t-1+u*9*(i%2?1:-1);add(Math.max((Math.abs(u)*th+Math.abs(v)*w-w*th)/hy2(w,th),(cu)*H,.1-y)*.8,Math.abs(u)<.007?KST2:mixc(KST,IPALE,sst(.35,1,t)*.8),.004);add(bx(u,y,v,0,.158,0,.05,.011,.018,.005),KTR,.004)}
  add(sph(x,y,z,0,.128,.163,.021),ICH,.004);
  // a nose guard, and frozen blood down one cheek
  add(Math.max(bx(x,y,z,0,.055,.178,.014,.052,.009),-.2)*.9,KTR,.006);
  // beard: a mass of ice that swings with the jaw
  const bd=Math.min(chain(x,y,z,[[0,-.2,.115],[.008,-.32,.135],[-.006,-.46,.13]],.058,.012),chain(X,y,z,[[.052,-.17,.085],[.075,-.3,.105],[.066,-.4,.112]],.036,.008))+.007*Math.sin(x*130+y*20)+.004*Math.sin(x*260);add(bd,mixc(ICED,IPALE,sst(-.42,-.2,y)*.55+.2),.016);if(bd<.02&&y<-.13)sJ=Math.min(sJ,Math.max(0,bd))};
const kgHT=both(bite(5,BONE),locks(120,col('#aebac2'),{l:.4,e:-.15,h:.5,a:[1.15,5.13],r:1}),B=>{if(B.lv===2)return;const R=B.R;
  for(let i=0;i<(B.lv?26:58);i++){const t=(R()-.5)*2,x=t*.088,l=(.12+R()*.24)*(1-.45*t*t),z=.145-t*t*.07;B.tube([[x,-.165-R()*.03,z],[x*1.1+(R()-.5)*.02,-.2-l*.45,z+.018],[x*1.05+(R()-.5)*.03,-.2-l,z+.006]],.0105*(.6+R()*.7),.0009,mixc(ICED,IPALE,R()*.5),-1,IPALE)}
  for(let i=0;i<14;i++){const t=(i-6.5)/6.5;B.tube([[t*.055,-.083,.158-t*t*.035],[t*.07,-.115-R()*.02,.168-t*t*.04],[t*.076,-.15-R()*.05,.16-t*t*.04]],.0062,.0008,ICED,0,IPALE)}
  for(let i=0;i<20;i++){const a=(R()-.5)*5.6;B.tube([[Math.sin(a)*.19,.095,Math.cos(a)*.19-.03],[Math.sin(a)*.196,.095-.02-R()*(Math.cos(a)>.4?.018:.07),Math.cos(a)*.196-.03]],.0055,.0007,ICED,0,IPALE)}});
const kgU=(x,y,z)=>{const r=hy2(x,z);add(cap(x,y,z,0,0,0,0,-.38,0,.08,.05),KST2);add(ell(x,y,z,0,.0,0,.112,.1,.112),KST2,.012);for(let i=0;i<3;i++){const y0=-.06-i*.068;add(Math.max(Math.abs(r-(.09-i*.006+(y0-y)*.22))-.012,y-y0,y0-.082-y)*.85,y<y0-.068?KTR:KST,.005)}
  add(sph(x,y,z,0,-.355,-.005,.07),KST,.01);add(Math.max(hy2(y+.355,z+.005)-.088,Math.abs(Math.abs(x)-.052)-.011),KTR,.006);add(cap(x,y,z,0,-.35,-.05,0,-.31,-.2,.036,.003),mixc(KST,IPALE,sst(-.1,-.2,z)),.012)};
const kgF=(x,y,z)=>{claw(KSK)(x,y,z);const r=hy2(x,z),R_=.05+(-.04-y)*-.02+.05*sst(-.12,.02,y);add(Math.max(Math.abs(r-R_)-.011,y-.0-.02*Math.cos(Math.atan2(x,z)*2),-.265-y)*.85,y<-.245||y>-.018+.02*Math.cos(Math.atan2(x,z)*2)?KTR:KST,.005);add(cap(x,y,z,0,-.02,.085,0,-.25,.06,.013,.007),KST,.01);for(let i=0;i<3;i++)add(cap(x,y,z,.05,-.05-i*.07,0,.13-i*.018,.0-i*.07,-.02,.017,.002),mixc(KST,IPALE,.4),.006);
  for(let i=0;i<3;i++)add(ell(x,y,z,0,-.295-i*.033,.02,.044-i*.002,.022,.014),i%2?KST2:KST,.003)};
const kgL=(x,y,z)=>{const r=hy2(x,z);add(cap(x,y,z,0,.03,0,0,-.27,.012,.088,.055),KST2);add(cap(x,y,z,0,-.27,.012,0,-.53,-.012,.052,.042),KST,.012);for(let i=0;i<3;i++){const y0=.06-i*.09;add(Math.max(Math.abs(r-(.1-i*.01+(y0-y)*.1))-.011,y-y0,y0-.1-y)*.85,y<y0-.086?KTR:KST,.005)}
  add(ell(x,y,z,0,-.265,.048,.056,.062,.036),KST,.008);add(cap(x,y,z,0,-.262,.07,0,-.25,.125,.022,.003),KTR,.012);add(cap(x,y,z,0,-.33,.06,0,-.5,.04,.013,.01),KST,.02);add(hy2(r-.052,y+.5)-.011,KTR,.004);
  add(ell(x,y,z,0,-.56,.05,.052,.042,.115),KST,.014);for(let i=0;i<3;i++)add(Math.max(Math.abs(ell(x,y,z,0,-.56,.05,.056,.047,.12))-.006,Math.abs(z-.05-i*.035)-.011),KST2,.003);add(cap(x,y,z,0,-.57,.15,0,-.575,.205,.022,.005),KTR,.01);cut(y+.6,null,.004)};kgL.leg=1;kgL.fine=.82;kgU.fine=.86;kgF.fine=.86;
"""
span("// the Winter King: plate,","// draugr: horned helms",KING)
r("for(const f of[dgA,dgB,kgB])f.fine=.86;","for(const f of[dgA,dgB])f.fine=.86;kgB.fine=.76;kgB.ph=.9;")
span("const kingG={body:","const wLf=await","""const kingG={body:await lod(kgB,[-.62,.02,-.72],[.62,1.76,.62],.0235,hang,kgT),head:await lod(kgH,[-.27,-.52,-.29],[.27,.72,.29],.0125,0,kgHT),up:await lod(kgU,[-.17,-.46,-.23],[.17,.14,.17],.0135),fore:await lod(kgF,[-.16,-.71,-.13],[.17,.09,.15],.0098),leg:await lod(kgL,[-.15,-.63,-.15],[.15,.16,.25],.0135,0,legT)};
""")
r("mk(legG,s*.095,.62,0)}\n  const b=","mk(kingG.leg,s*.095,.62,0)}\n  const b=")
r("if(W&&type==='boss')m.color.setRGB(.72,1.12,1.95);","if(W&&type==='boss'){m.color.setRGB(.66,1.08,1.8);m.fx.fro.value=1}")
r("W?.7:1,type==='garg'?1:0","W?(type==='boss'?.4:.7):type==='boss'&&mapId===2?.3:1,type==='garg'?1:0")

FOUND=r"""// the Bellfounder: burnt to the muscle, his own bronze set over his shoulders, a furnace where his heart was
const FBN=col('#1f1412',0,1,.1),FBN2=col('#54261c',0,1,.3),FCH=col('#120b0a',0,1),MLT=col('#ff6a14',0,2.3),MLT2=col('#8a1c04',0,1.5),IRO=col('#3d3835',.75),APR=col('#1d1815',0,0,0,1),BRZ2=col('#b98a45',.85);
const bz=(x,y,z)=>mixc(BRZ2,VERD,sst(.42,.62,vn(x*13+40,y*11+z*10+60))*.8);
const bell=(x,y,z,a,b,c,s)=>{const h=(b-y)/s,r=hy2(x-a,z-c)/s;if(h<-.4||h>1.4||r>1)return 9;const w=.2+.16*sst(0,.3,h)+.2*Math.pow(clamp(h,0,1),3.2);return Math.min(Math.max(r-w,-h-.02,h-1),Math.max(r-w,Math.abs(h-.02)-.05),hy2(hy2(r,h+.12)-.09,0)-.035,hy3(x-a,y-(b-s*1.0),z-c)/s-.1)*s*.7};
const fdB=(x,y,z)=>{const X=Math.abs(x),a=Math.atan2(x,z),n=.012*(vn(x*17+40,y*17+z*13+60)-.5),v=vn(x*7+20,y*7+z*6+50),sk=mixc(mixc(FBN,FBN2,sst(.45,.7,v)),FCH,sst(.42,.25,v));
  robe(x,y,z,APR,{w:.92,r:.205,f:.13,s:5,hem:.3});sd=Math.max(sd,y-.95);
  // the bulk of him
  add(ell(X,y,z,0,1.2,-.03,.275,.32,.215)+n,sk,.02);add(ell(X,y,z,0,1.0,.03,.24,.19,.215)+n,sk,.06);add(ell(X,y,z,.125,1.37,.1,.135,.095,.095)+n,sk,.03);add(cap(X,y,z,.03,1.55,-.05,.27,1.49,-.03,.105,.115)+n,sk,.05);add(ell(X,y,z,0,1.45,-.16,.23,.19,.13)+n,sk,.06);add(cap(X,y,z,.23,1.36,-.02,.19,1.05,.0,.075,.05)+n,sk,.04);
  for(let i=0;i<3;i++)add(cap(X,y,z,.2,1.24-i*.06,.115,.255,1.2-i*.06,.03,.017)+n,sk,.022);
  add(cap(x,y,z,0,1.42,-.02,0,1.72,.0,.115,.1)+n,sk,.03);for(const s of[-1,1])add(cap(x,y,z,s*.09,1.68,.03,s*.05,1.48,.1,.017,.02),FBN2,.016);
  if(z>.05)for(let i=0;i<5;i++)cut(cap(X,y,z,.04+i*.045,1.44-i*.012,.2-i*.012,.1+i*.035,1.385-i*.02,.21-i*.02,.0045),FCH,.008);
  // the bronze, poured while he lived: over the shoulders, and set as it ran
  {const e=1.42-.03*Math.sin(a*3+1)-.17*Math.pow(Math.abs(Math.sin(a*3.5+.4)),7)-.1*Math.pow(Math.abs(Math.sin(a*6.1+1.1)),9),q=Math.min(ell(X,y,z,0,1.3,-.04,.285,.33,.235),cap(X,y,z,.03,1.55,-.05,.29,1.5,-.03,.125,.14),ell(X,y,z,0,1.46,-.16,.25,.21,.15),ell(X,y,z,.125,1.37,.1,.15,.11,.11))-.006;add(Math.max(q,(e-y)*.7),mixc(MLT,bz(x,y,z),sst(.0,.035,y-e)),.014)}
  // the furnace: a mouth in his chest with bars across it
  {const u=x,w=(y-1.16)*.82,q=hy2(u,w);if(z>0&&q<.22){cut(Math.max(q-.108,.1-z),MLT,.008);add(Math.max(q-.105,Math.abs(z-.09)-.02)+.012*Math.sin(x*60)*Math.sin(y*60),mixc(MLT,FCH,clamp(sst(1.08,1.24,y)+.5*sst(.45,.7,vn(x*24+30,y*24+30)),0,1)),.006);}}
  // belt, apron, and the tools of his trade
  add(Math.max(Math.abs(hy2(x*.86,z)-.228)-.016,Math.abs(y-.93)-.042),LEA,.008);add(bx(x,y,z,0,.93,.24,.055,.05,.018),BRZ2,.006);cut(bx(x,y,z,0,.93,.262,.034,.03,.02),LEA,.004);
  if(z>0&&y<.95){const w=.17+(.95-y)*.14,f=.245+(.95-y)*.2-x*x*.9+.008*Math.sin(x*35+y*8),e=.24+.045*Math.sin(x*19+1)+.02*Math.sin(x*47);add(Math.max(Math.abs(z-f+.01)-.026,X-w,e-y)*.7,hy2(x-.08,y-.62)<.04||hy2(x+.11,y-.5)<.05?FCH:APR,.006);cut(sph(x,y,z,-.11,.5,f,.034),FCH,.006)}
  for(const[p,b,q,s]of[[.25,.86,.12,.15],[-.3,.84,-.08,.17],[.3,.8,-.1,.13],[-.17,.86,-.24,.14],[.12,.84,-.27,.17]])add(bell(x,y,z,p,b,q,s),bz(x,y,z),.003);
  // his hammer, through the belt
  add(cap(x,y,z,-.265,1.0,.1,-.33,.56,.12,.017,.02),LEA,.006);add(bx(x,y,z,-.335,.55,.12,.045,.05,.1,.012),IRO,.006)};
const fdT=both(tatter(40,.24,.55,.2,.03),B=>{if(B.lv===2)return;const R=B.R;
  // chains over the shoulder and round the belly
  {const p=[];for(let i=0;i<=30;i++){const t=i/30,a=-2.3+t*3.7,y=1.5-t*.52+.05*Math.sin(t*3.14),q=.27+.03*Math.sin(t*3.14);p.push([Math.sin(a)*q*1.08,y,Math.cos(a)*q*.94])}B.links(p,IRN,.027,.0085)}
  for(const[x,y,z,l]of[[.25,.95,.12,.09],[-.3,.95,-.08,.1],[.3,.93,-.1,.12],[-.17,.95,-.24,.08],[.12,.95,-.27,.1]])B.tube([[x*.9,y,z*.9],[x,y-l+.02,z]],.006,.006,IRN);
  for(let i=0;i<12;i++){const a=i/12*6.283;B.lump(Math.sin(a)*.125,1.16+Math.cos(a)*.148,.25-.02*Math.abs(Math.sin(a))-.02*Math.cos(a),.0105,.0105,.01,BRZ2)}
  for(const s of[-1,1])for(let i=0;i<6;i++)B.lump(s*(.16+i*.013),.88-i*.1,.265+i*.018-(.16+i*.013)**2*.9,.008,.008,.008,BRZ2,.05);
  // the furnace door: a riveted ring, and bars gone soft with heat
  {const p=[];for(let i=0;i<=22;i++){const a=i/22*6.2832;p.push([Math.sin(a)*.125,1.16+Math.cos(a)*.148,.232-.02*Math.abs(Math.sin(a))-.02*Math.cos(a)])}B.tube(p,.021,.021,IRO)}
  for(let i=-1;i<2;i++)B.tube([[i*.052,1.02+.02*i*i,.225],[i*.06,1.12,.238],[i*.05,1.21,.232],[i*.055,1.3-.02*i*i,.2]],.0125,.0125,IRO,0,IRO);B.tube([[-.12,1.165,.212],[0,1.15,.236],[.12,1.165,.212]],.0115,.0115,IRO);
  // drops that never fell
  for(let i=0;i<(B.lv?6:10);i++){const j=B.find((x,y,z,a,b,c)=>y>1.28&&y<1.42&&Math.abs(b)<.7&&hy2(x,y-1.16)>.2);if(j<0)continue;const p=B.g.attributes.position.array;B.creep(p[j*3],p[j*3+1],p[j*3+2],0,-1,0,4+R()*5|0,.02,.013,.006,BRZ2,.35,.5,.2)}},
  emberT(26,(x,y,z)=>y>1&&y<1.5&&Math.abs(x)>.08&&Math.abs(x)<.31,7,.022,.0052,MLT,MLT2),emberT(12,(x,y,z)=>y>.98&&y<1.3&&z>.12&&hy2(x,y-1.16)<.24,6,.02,.0055,MLT,MLT2),vein(14,(x,y,z)=>y>1&&y<1.4,R=>[(R()-.5),-.4+R()*.8,(R()-.5)*.5],10,.005));
const fbH=(x,y,z)=>{headBase(x,y,z,1,FBN2);
  // the bell, jammed down over his brow and broken open across the eyes
  const h=clamp((y+.035)/.5,0,1),a=Math.atan2(x,z+.03),rr=hy2(x,z+.03),w=.128+.135*Math.pow(1-h,3.1)+.05*Math.sqrt(Math.max(0,1-h*h*.96)),ck=Math.abs(a-.42-.09*Math.sin(y*31)-.05*Math.sin(y*83))*rr;let d=Math.max(Math.abs(rr-w)-.0135,-.035-y,y-.465)*.78;d=Math.min(d,Math.max(rr-.15,Math.abs(y-.458)-.014)*.8,hy2(rr-w-.004,y+.026)-.018);for(const b of[.05,.075,.27,.295,.37])d=Math.min(d,(hy2(rr-w-.01,y-b)-.0075));
  const br=.034+.014*Math.sin(a*9+1)+.012*Math.sin(a*21);if(z>0)d=Math.max(d,-Math.max(Math.abs(a)*.2-.155-.012*Math.sin(y*50),y-br,-.2-y));d=Math.max(d,-Math.max(ck-.0125*(1-h*.75),y-.4),-(hy3(x+.16,y-.33,z-.12)-.045));
  add(d,ck<.034&&y<.41&&y>br-.01?mixc(MLT,bz(x,y,z),sst(.018,.034,ck)):z>0&&Math.abs(a)<.85&&y<br+.012&&y>br-.05?mixc(bz(x,y,z),BRZ2,.8):bz(x,y,z),.005);
  for(const s of[-1,1])add(chain(x,y,z,[[s*.03,.46,-.03],[s*.1,.5,-.03],[s*.09,.59,-.03],[0,.62,-.03]],.02,.02),bz(x,y,z),.012);add(chain(x,y,z,[[0,.46,.05],[0,.54,.06],[0,.62,-.03],[0,.54,-.12],[0,.46,-.11]],.018,.018),bz(x,y,z),.01);
  // what lights him from inside the mouth
  add(ell(x,y,z,0,-.13,.045,.036,.02,.04),MLT2,.004)};
const fbHT=both(bite(9,TOOTH2),B=>{const R=B.R;if(B.lv===2)return;
  // letters round the bell, and rivets
  for(let i=0;i<26;i++){const a=i/26*6.283+.1;if(Math.abs(((a+3.14)%6.283)-3.14-.42)<.12)continue;const y=.172,h=(y+.035)/.5,q=.128+.135*Math.pow(1-h,3.1)+.05*Math.sqrt(1-h*h*.96)+.013,s=Math.sin(a),c=Math.cos(a);B.lump(s*q,y,c*q-.03,.0045,.026,.006,BRZ2,0,0,0,-a);if(R()<.75)B.lump(s*q+c*.009,y+(R()-.5)*.036,c*q-.03-s*.009,.011,.0045,.006,BRZ2,0,0,0,-a)}
  // bronze that ran down his face, and what drips from his teeth
  for(let i=0;i<11;i++){const x=(i-5)*.021+(R()-.5)*.012,l=8+R()*9|0;B.creep(x,.1+R()*.02,.16,(R()-.5)*.2,-1,0,l,.014,.0088,.0045,BRZ2,.22,.4,.25)}
  for(let i=0;i<4;i++){const x=(i-1.5)*.024+(R()-.5)*.012,l=.02+R()*.07;B.tube([[x,-.175,.15],[x*1.04,-.19-l*.5,.156],[x*1.02,-.2-l,.152]],.004,.0014,MLT2,-1,MLT);B.lump(x*1.02,-.205-l,.152,.0055,.009,.0055,MLT,-1)}},
  emberT(9,(x,y,z)=>y<.02&&z>-.05&&hy2(x,z+.03)<.17,5,.014,.0034,MLT,MLT2),vein(8,(x,y,z)=>y<.05&&z>0,R=>[(R()-.5)*.6,.6-R(),0],6,.0036));
const fdU=(x,y,z)=>{const r=hy2(x,z),n=.008*(vn(x*30+30,y*24+z*20+70)-.5),v=vn(x*11+20,y*9+z*9+50),sk=mixc(mixc(FBN,FBN2,sst(.45,.7,v)),FCH,sst(.42,.25,v));add(cap(x,y,z,0,0,0,0,-.36,0,.075,.056)+n,sk);add(ell(x,y,z,.0,-.03,.0,.115,.12,.115)+n,sk,.03);add(ell(x,y,z,.012,-.18,.04,.062,.115,.05)+n,sk,.02);add(ell(x,y,z,-.006,-.17,-.045,.058,.13,.048)+n,sk,.02);add(sph(x,y,z,0,-.36,-.018,.056)+n,sk,.02);
  {const a=Math.atan2(x,z),e=-.02-.1*Math.pow(Math.abs(Math.sin(a*2.5+.7)),5)-.05*Math.pow(Math.abs(Math.sin(a*4+2)),7);add(Math.max(ell(x,y,z,0,-.02,0,.132,.135,.132),(e-y)*.75),mixc(MLT,bz(x,y,z),sst(0,.03,y-e)),.01)}
  add(Math.max(Math.abs(r-.088)-.012,Math.abs(y+.255)-.02),IRO,.006)};
const fdF=(x,y,z)=>{claw(FBN2)(x,y,z);const n=.006*(vn(x*40+30,y*30+z*30+70)-.5);add(ell(x,y,z,.012,-.09,.0,.058,.11,.056)+n,mixc(FBN,FBN2,.4),.02);add(Math.max(Math.abs(hy2(x,z)-.052)-.013,Math.abs(y+.255)-.03),IRO,.006);add(sph(x,y,z,0,-.255,.066,.017),IRO,.006);const h=sst(-.47,-.66,y);if(h>0&&!bare){sr+=(MLT[0]-sr)*h;sg+=(MLT[1]-sg)*h;sb+=(MLT[2]-sb)*h;sF+=(1.9-sF)*h}};
const fdL=(x,y,z)=>{const n=.006*(vn(x*40+30,y*30+z*30+70)-.5);add(cap(x,y,z,0,.03,0,0,-.27,.012,.098,.066)+n,APR);add(cap(x,y,z,0,-.27,.012,0,-.52,-.012,.062,.055)+n,LEA,.02);for(let i=0;i<3;i++)add(hy2(hy2(x,z)-.064,y+.32+i*.07)-.0105,i%2?IRO:LEA,.006);add(ell(x,y,z,0,-.55,.045,.062,.055,.12)+n,LEA,.014);add(Math.max(ell(x,y,z,0,-.55,.045,.069,.062,.128),.09-z),IRO,.006);add(ell(x,y,z,0,-.27,.052,.05,.055,.03),IRO,.008);cut(y+.6,null,.004)};
fdL.leg=1;fdL.fine=.85;fdB.fine=.76;fdB.ph=.9;fdU.fine=.86;fdF.fine=.86;
"""
span("const fbH=(x,y,z)=>{skullBase","fbH.far=2.4;",FOUND)
span("const founderG={...abbotG,","const kingG={body:","""const founderG={body:await lod(fdB,[-.56,.08,-.6],[.56,1.78,.6],.0235,hang,fdT),head:await lod(fbH,[-.33,-.36,-.36],[.33,.68,.33],.0125,0,fbHT),up:await lod(fdU,[-.17,-.46,-.17],[.17,.15,.17],.0135,0,emberT(7,()=>1,6,.02,.005,MLT,MLT2)),fore:await lod(fdF,[-.13,-.71,-.12],[.13,.09,.15],.0098,0,both(emberT(6,(x,y)=>y>-.3,6,.018,.0036,MLT,MLT2),B=>{if(B.lv<2){B.csw=.02;B.links([[0,-.27,.075],[.01,-.34,.1],[.03,-.41,.09],[.04,-.5,.1]],IRN,.017,.005);B.csw=0}})),leg:await lod(fdL,[-.15,-.63,-.15],[.15,.16,.22],.0135,0,emberT(4,(x,y)=>y<-.05,6,.02,.0045,MLT,MLT2))};
""")
r("mapId===2?[.95,.74,.58]:","mapId===2?[1.12,.98,.88]:")
# a cogwheel hung with bells behind him, where the Abbot has his spikes and skulls
r("const m=addM(bake(o),ironM,z.body);m.position.set(0,1.95,-.3);return m});","""if(mapId===2){o.length=0;o.push([new T.TorusGeometry(.7,.045,6,20,Math.PI),'#4a4440',0,0,0,0,0,-s*Math.PI/2],[new T.TorusGeometry(.57,.018,5,18,Math.PI),'#6d5433',0,0,0,0,0,-s*Math.PI/2]);for(let i=0;i<8;i++){const a=(i+.5)/8*Math.PI,q=i%3===1,x=s*Math.sin(a),y=Math.cos(a);if(!(q&&s>0))o.push([box,'#3d3835',x*.79,y*.79,0,0,0,-Math.atan2(x,y),.13,.12,.075]);o.push([ball,'#8a6a34',x*.7,y*.7,.045,0,0,0,.022]);if(i%2)o.push([cyl(.013,.013,.16,4),'#4a3a26',x*.63,y*.63,0,0,0,-Math.atan2(x,y)]);if(i>2){const X=x*.57,Y=y*.57,l=.1+.05*(i%3);o.push([cyl(.005,.005,l,4),'#2a2420',X,Y-l/2,.03],[cyl(.03,.058,.085,9),'#96733a',X,Y-l-.04,.03],[cyl(.06,.068,.018,9),'#7a5c2c',X,Y-l-.088,.03],[ball,'#2a2420',X,Y-l-.1,.03,0,0,0,.016])}}}
      const m=addM(bake(o),ironM,z.body);m.position.set(0,1.95,-.3);return m});""")
# the ice blade: a dead king's sword, grown over
r("const bladeG=(()=>{const o=new T.OctahedronGeometry(1);return bake([[o,'#bfe9ff',0,-.42,.98,0,0,0,.115,.035,.86],[o,'#e8f8ff',0,-.42,.9,0,0,0,.05,.05,.7],","""const bladeG=(()=>{const o=new T.OctahedronGeometry(1),s=new T.Shape();[[-.05,.2],[-.105,.34],[-.085,.52],[-.15,.66],[-.1,.78],[-.118,.98],[-.17,1.12],[-.09,1.24],[-.075,1.5],[0,1.88],[.06,1.56],[.1,1.42],[.082,1.2],[.14,1.06],[.098,.9],[.125,.7],[.08,.6],[.11,.4],[.05,.2]].forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));return bake([[ext(s,.05,.02),'#9fd4f2',0,-.42,0,Math.PI/2],[o,'#3b4a5c',0,-.42,.8,0,0,0,.034,.036,.72],[o,'#e8f8ff',0,-.42,1.1,0,0,0,.022,.045,.6],[o,'#cfeeff',.09,-.4,.3,.3,.5,0,.03,.03,.16],[o,'#cfeeff',-.09,-.44,.34,-.2,-.6,0,.032,.03,.18],[o,'#a5d8f2',.03,-.36,.5,-.5,.2,0,.022,.022,.13],""")
r("st*(isTouch?Math.max(1.05,fine*1.25):fine)","st*(isTouch?Math.max(fn.ph||1.05,fine*1.25):fine)")
# when he burns, the furnace itself flares behind its bars
r("z.core=addM(bake(o),new T.MeshBasicMaterial({vertexColors:true}),z.body,false);z.core.position.set(0,1.17,.325);","if(mapId===2){o.length=0;o.push([ball,'#ff5a0c',0,0,0,0,0,0,.1,.125,.03],[ball,'#ffc04a',0,-.03,.014,0,0,0,.066,.07,.024])}z.core=addM(bake(o),new T.MeshBasicMaterial({vertexColors:true}),z.body,false);z.core.position.set(0,mapId===2?1.155:1.17,mapId===2?.175:.325);")
