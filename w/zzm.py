# ---- THE DEAD, REBUILT: grown men's proportions, arms with muscle and tendon, rags and chain and veins laid on in their own right, sharper skin, cloth and iron, light that picks them out of the dark, eyes that burn ----
def span(a,b,new):
    global s
    if s.count(a)!=1: raise SystemExit(f'SPAN {s.count(a)}: {a[:90]}')
    i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+new+s[j:]
# ---- edges catch the light and creases go dark, worked out from the shape itself
r("let o=0;for(const d of[.025,.08])o+=Math.max(0,d-f(x+a*d,y+b*d,z+g*d))/d;const k=clamp(1-o*.45,.12,1)*","let o=0;for(const d of[.025,.08])o+=Math.max(0,d-f(x+a*d,y+b*d,z+g*d))/d;const cv=clamp((.016+f(x-a*.016,y-b*.016,z-g*.016))/.016,0,1),cw=clamp((.011-f(x+a*.011,y+b*.011,z+g*.011))/.011,0,1),k=clamp(1-o*.47-cw*.3,.08,1)*(1+.3*cv)*")
# ---- things laid on a finished shape: strips of cloth, cords that follow the skin, chain
r("    // hair: thin blades rooted on the shape.","""    // the nearest point of the shape, and a random one that suits
    near(x,y,z){const p=A.position.array;if(!B.gr){B.gr=new Map();for(let i=0;i<n0;i++){const k=((p[i*3]+4)/.04|0)*40000+((p[i*3+1]+4)/.04|0)*200+((p[i*3+2]+4)/.04|0),l=B.gr.get(k);l?l.push(i):B.gr.set(k,[i])}}let b=-1,m=.0064;const X_0=(x+4)/.04|0,Y_0=(y+4)/.04|0,Z_0=(z+4)/.04|0;for(let a=-1;a<2;a++)for(let c=-1;c<2;c++)for(let e=-1;e<2;e++){const l=B.gr.get((X_0+a)*40000+(Y_0+c)*200+Z_0+e);if(l)for(const i of l){const d=(p[i*3]-x)**2+(p[i*3+1]-y)**2+(p[i*3+2]-z)**2;if(d<m){m=d;b=i}}}return b},
    find(ok){const p=A.position.array,m=A.normal.array,k=A.knd.array;for(let t=0;t<400;t++){const i=R()*n0|0;if(ok(p[i*3],p[i*3+1],p[i*3+2],m[i*3],m[i*3+1],m[i*3+2],k[i*3],k[i*3+2]))return i}return-1},
    // a cord that creeps over the skin from a point: a vein, a tendon, a run of blood
    creep(x,y,z,dx,dy,dz,n,st,r0,r1,k,wan=.5,fall=0,sink=.3){const p=A.position.array,m=A.normal.array,o=[],sw=[];for(let i=0;i<n;i++){const j=B.near(x,y,z);if(j<0)break;const a=m[j*3],b=m[j*3+1],c=m[j*3+2],h=(p[j*3]-x)*a+(p[j*3+1]-y)*b+(p[j*3+2]-z)*c;x+=a*h;y+=b*h;z+=c*h;o.push([x+a*r0*sink,y+b*r0*sink,z+c*r0*sink]);sw.push(A.sway.array[j]);dx+=(R()-.5)*wan;dy+=(R()-.5)*wan-fall;dz+=(R()-.5)*wan;const q=dx*a+dy*b+dz*c;dx-=a*q;dy-=b*q;dz-=c*q;const l=hy3(dx,dy,dz)||1;dx/=l;dy/=l;dz/=l;x+=dx*st;y+=dy*st;z+=dz*st}
      if(o.length>2){const s_=sw.reduce((a,b)=>a+b,0)/sw.length;B.tube(o,r0,r1,k,s_<0?Math.min(...sw):s_)}},
    // a torn strip, hung from a point and lying along a normal, frayed at the end
    rag(p,nx,ny,nz,w,k,sw){const o=[],n=p.length;for(let i=0;i<n;i++){const a=p[Math.max(0,i-1)],b=p[Math.min(n-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2];let sx=dy*nz-dz*ny,sy=dz*nx-dx*nz,sz=dx*ny-dy*nx;const l=hy3(sx,sy,sz)||1,t=i/(n-1),h=w*(1-.55*t*t)*(.82+.36*R())/l,c=(R()-.5)*w*.7;sx*=h;sy*=h;sz*=h;o.push(v(p[i][0]-sx+nx*c,p[i][1]-sy,p[i][2]-sz+nz*c,nx-sx/w*.5,ny,nz-sz/w*.5,k,1-.35*t,sw(t)),v(p[i][0]+sx,p[i][1]+sy,p[i][2]+sz,nx+sx/w*.5,ny,nz+sz/w*.5,k,1-.35*t,sw(t)))}
      for(let i=0;i<n-1;i++){const a=i*2;X.push(o[a],o[a+1],o[a+2],o[a+1],o[a+3],o[a+2])}},
    // oval links along a line, every other one turned on its side
    links(p,k,l=.021,r=.0062){let L=0;const at=[0];for(let i=1;i<p.length;i++)at.push(L+=hy3(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1],p[i][2]-p[i-1][2]));const n=L/(l*1.45)|0;for(let i=0;i<n;i++){const d=(i+.5)/n*L;let j=1;while(at[j]<d)j++;const a=p[j-1],b=p[j],t=(d-at[j-1])/(at[j]-at[j-1]),c=[0,1,2].map(q=>a[q]+(b[q]-a[q])*t);let u=[0,1,2].map(q=>b[q]-a[q]);const m=hy3(...u);u=u.map(q=>q/m);let w=[-u[2],0,u[0]];const e=hy3(...w)||1;w=w.map(q=>q/e);const h=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]],f=i%2?w:h,o=[],N_=lv?6:8;for(let g=0;g<=N_;g++){const a=g/N_*6.2832,s=Math.sin(a)*l,z=Math.cos(a)*l*.62;o.push([0,1,2].map(q=>c[q]+u[q]*s+f[q]*z))}B.tube(o,r,r,k,typeof B.csw==='number'?B.csw:0)}},
    // hair: thin blades rooted on the shape.""")
# ---- arms and hands with something under the skin
span("const claw=(b,arm,hewn)=>(x,y,z)=>{","const legF=","""const claw=(b,arm,hewn)=>(x,y,z)=>{const n=.005*(vn(x*50+30,y*40+z*30+70)-.5);
  add(cap(x,y,z,0,0,0,0,-.3,0,.034,.0215)+n,b);add(ell(x,y,z,.014,-.085,.006,.031,.088,.036)+n,b,.014);add(ell(x,y,z,-.016,-.07,-.01,.026,.075,.032)+n,b,.012);add(sph(x,y,z,-.021,-.292,-.012,.0135),b,.012);add(sph(x,y,z,0,.004,-.024,.028),b,.014);
  for(const q of[-1,1])add(cap(x,y,z,q*.012,-.17,.02,q*.007,-.32,.0175,.0052),b,.006);cut(cap(x,y,z,0,-.16,.037,0,-.28,.031,.0045),b,.008);
  if(arm){add(Math.max(hy2(x,z)-(.058-y*-.05),Math.abs(y+.14)-.12),STEEL,.008);for(const q of[-.05,-.14,-.23])add(hy2(hy2(x,z)-(.06-q*-.05),y-q)-.0055,GOLD,.003);add(cap(x,y,z,0,-.03,.058,0,-.25,.047,.011,.008),STEEL,.008)}else if(hewn){add(ell(x,y,z,0,-.1,0,.062,.12,.055),b,.02);add(cap(x,y,z,0,-.05,-.05,0,-.16,-.12,.026,.004),GS2,.01)}else{cut(ell(x,y,z,.024,-.165,.03,.023,.075,.024),RAW,.007);add(cap(x,y,z,.017,-.08,.012,.013,-.26,.012,.0105),BONE,.004);for(let i=0;i<3;i++)add(cap(x,y,z,.027-i*.008,-.095,.024,.018-i*.006,-.235,.023,.0036),i%2?RAW:GUT,.003)}
  add(ell(x,y,z,0,-.342,.003,.041,.05,.0155)+n,b,.016);cut(ell(x,y,z,.004,-.35,.031,.022,.03,.012),b,.012);
  for(let i=0;i<4;i++){const a=(i-1.5)*.0255,s=i===0?.8:i===3?.88:1,k=a*1.85,p=[[a,-.385,.004],[a*1.4,-.45*s-.012,.032],[k,-.515*s-.012,.044],[k*1.08,-.575*s-.012,.03]];add(cap(x,y,z,a*.45,-.305,-.004,a,-.385,.002,.0085,.0095),b,.009);add(chain(x,y,z,p,.0112,.0088),b,.006);add(sph(x,y,z,p[0][0],p[0][1],-.004,.0145),b,.006);for(let j=1;j<3;j++)add(sph(x,y,z,...p[j],.0135),b,.004);add(cap(x,y,z,k*1.08,-.575*s-.012,.03,k*1.16,-.66*s-.012,.068,.0092,.0016),NAIL,.003)}
  add(ell(x,y,z,.03,-.335,.012,.016,.03,.016),b,.014);add(chain(x,y,z,[[.034,-.325,.012],[.072,-.375,.037],[.076,-.43,.058]],.0135,.0088),b,.01);add(sph(x,y,z,.072,-.375,.037,.0145),b,.004);add(cap(x,y,z,.076,-.43,.058,.068,-.5,.092,.009,.0016),NAIL,.003)},NAIL=col('#2b2118',0,0,.35);
""")
r("(x,y,z)=>{add(cap(x,y,z,0,0,0,0,-.35,0,.05,.031),PALE);add(ell(x,y,z,.012,-.12,.014,.046,.095,.046),PALE,.03);add(sph(x,y,z,0,-.365,-.01,.043),BONE,.024);","(x,y,z)=>{add(cap(x,y,z,0,0,0,0,-.35,0,.038,.027),PALE);add(ell(x,y,z,.0,-.03,.004,.056,.075,.055),PALE,.018);add(ell(x,y,z,.008,-.16,.022,.03,.085,.031),PALE,.014);add(ell(x,y,z,-.004,-.15,-.025,.029,.1,.027),PALE,.014);add(sph(x,y,z,0,-.365,-.014,.036),BONE,.018);for(const q of[-1,1])add(sph(x,y,z,q*.03,-.35,.0,.016),PALE,.014);")
# ---- a face that means it: lids that slant down to the nose, deeper sockets, a hard brow
r("cut(ell(X,y,z,.059,.02,.146,.036,.027,.038),dk,.016);","cut(ell(X,y,z,.06,.018,.148,.038,.029,.045),dk,.014);")
r("cut(ell(X,y,z,.059,.0205-(x*(s?1:-1)>0?.002:0),.134,.0225,x*(s?1:-1)>0?.0085:.0115,.024),RAW,.0035)","cut(ell(X,y-(X-.059)*.34,z,.059,.0195-(x*(s?1:-1)>0?.0025:0),.134,.0215,x*(s?1:-1)>0?.0072:.0098,.024),RAW,.003);add(cap(X,y,z,.03,.0325,.137,.082,.05,.113,.0062,.0045),mixc(b,BRU,.5),.005)")
r("add(cap(X,y,z,.013,.058,.146,.088,.074,.096,.021,.015),b,.02);","add(cap(X,y,z,.012,.05,.15,.09,.078,.098,.0185,.0145),b,.014);cut(ell(X,y,z,.045,.115,.15,.05,.018,.02),b,.02);add(cap(X,y,z,.088,.0,.112,.112,.004,.055,.012,.01),b,.012);")
# ---- cords in the neck
r("add(cap(x,y,z,0,1.42,-.03,0,1.72,-.02,.066,.058),PALE,.04);","add(cap(x,y,z,0,1.42,-.03,0,1.72,-.02,.056,.052),PALE,.03);add(cap(X,y,z,.018,1.475,.075,.062,1.7,-.0,.0125,.014),PALE,.01);add(cap(x,y,z,0,1.47,.045,0,1.7,.038,.016),PALE,.012);add(cap(X,y,z,.045,1.62,-.05,.2,1.5,-.035,.032,.028),PALE,.03);for(let i=0;i<3;i++)add(cap(X,y,z,.03+i*.026,1.4-i*.02,.108-i*.012,.17,1.475-i*.018,.04,.009),i%2?RAW:PALE,.008);")
r("add(cap(x,y,z,0,1.42,-.03,0,1.72,-.02,.075,.062),ROT,.03)},","add(cap(x,y,z,0,1.42,-.03,0,1.72,-.02,.06,.055),ROT,.03);add(cap(Math.abs(x),y,z,.018,1.5,.075,.062,1.7,-.0,.013,.015),ROT,.01);add(cap(x,y,z,0,1.48,.05,0,1.7,.04,.017),ROT,.012)},")
r("add(cap(x,y,z,0,1.4,-.03,0,1.72,-.02,.08,.07),PALE,.03);robe(x,y,z,CL[1]","add(cap(x,y,z,0,1.4,-.03,0,1.72,-.02,.064,.058),PALE,.03);add(cap(Math.abs(x),y,z,.018,1.5,.07,.062,1.7,-.0,.013,.015),PALE,.01);robe(x,y,z,CL[1]")
r("add(hy2(q,v)-.021-.007*Math.sin(a*34),RUST,.006)}","add(hy2(q+.004,v)-.009,col('#1d1310',.2),.004)}")
# ---- what each of them wears and drags
r("const zGeo=[];const foreG=","""const BLD=col('#360404',0,.3,1),VNK=col('#3a2a35',0,1,.2),IRN=col('#5c5450',.9),
 // strips torn from any cloth between two heights; threads too
 tatter=(n,y0,y1,len,w,o={})=>B=>{if(B.lv===2)return;const R=B.R,p=B.g.attributes.position.array,c=B.g.attributes.color.array,m=B.lv?n*.5|0:isTouch?n*.65|0:n;for(let i=0;i<m;i++){const j=B.find((x,y,z,a,b,d,F,C)=>y>y0&&y<y1&&(o.skin?F>.6:C>.6)&&Math.abs(b)<.8&&(!o.ok||o.ok(x,y,z)));if(j<0)continue;const x=p[j*3],y=p[j*3+1],z=p[j*3+2],q=hy2(x,z)||1,nx=x/q,nz=z/q,l=len*(.45+R()),t0=(R()-.5)*.09,u=.03+R()*.05,P_=[],e=[c[j*3]*1.15,c[j*3+1]*1.15,c[j*3+2]*1.15,0,o.skin?1:0,o.skin?.5:0,o.skin?0:1],thr=i%3===2,N=B.lv?3:5;for(let k=0;k<N;k++){const t=k/(N-1);P_.push([x+nx*(.006+u*t*(1-t*.6))+nz*t0*t+Math.sin(t*5+i)*.008*t,Math.max(o.floor??.045,y-l*t+(k?0:.012)),z+nz*(.006+u*t*(1-t*.6))-nx*t0*t])}
   const s0=o.sw??Math.max(0,hang(0,y));if(thr)B.tube(P_,.0034,.0011,e,s0*.8+.1);else B.rag(P_,nx,0,nz,w*(.6+R()*.8),e,t=>Math.min(o.skin?.1:.62,s0*.55+.1+(o.sw0??.3)*t))}},
 // blood that has run down from a wound
 trickle=(n,at)=>B=>{if(B.lv===2)return;const R=B.R;for(let i=0;i<(B.lv?n*.5:n);i++){const[x,y,z,l]=at(R,i);B.creep(x,y,z,(R()-.5)*.3,-1,0,(l||8)+R()*7|0,.021,.0062,.0022,BLD,.35,.45,.1)}},
 // veins standing under the skin
 vein=(n,ok,dir,len=9,r0=.0048)=>B=>{if(B.lv)return;const R=B.R,p=B.g.attributes.position.array;for(let i=0;i<n;i++){const j=B.find((x,y,z,a,b,c,F)=>F>.7&&ok(x,y,z,a,b,c));if(j<0)continue;const d=dir(R);B.creep(p[j*3],p[j*3+1],p[j*3+2],...d,len+R()*5|0,.017,r0*(.7+R()*.6),.0012,VNK,.75,0,-.25)}},
 mouthB=trickle(5,R=>[(R()-.5)*.075,-.17-R()*.02,.15,5]),temple=vein(9,(x,y,z)=>Math.abs(x)>.07&&y>.02&&y<.17&&z>-.06,R=>[(R()-.5)*.6,.8-R()*.7,(R()-.5)],7,.0038),
 // cords and strings of flesh stretched over an open wound
 sinews=(n,x0,x1,y0,y1,z0,z1)=>B=>{if(B.lv===2)return;const R=B.R;for(let i=0;i<(B.lv?n*.5:n);i++){const a=x0+R()*(x1-x0),b=y0+R()*(y1-y0),l=.05+R()*.13,x=a+(R()-.5)*.12,z=z0+R()*(z1-z0);B.tube([[a,b,z],[(a+x)/2,b-l*.5,z+.012],[x,b-l,z+(R()-.5)*.03]],.0048*(.6+R()),.0022,R()<.4?RAW:R()<.7?GUT:mixc(PALE,RAW,.4),0)}},
 armT=both(vein(9,(x,y,z)=>y<-.04&&y>-.2,R=>[(R()-.5)*.3,-1,(R()-.5)*.3],14,.0042),vein(6,(x,y,z,a,b,c)=>y<-.28&&y>-.33&&c<.2,R=>[(R()-.5)*.8,-1,0],7,.0034),trickle(4,R=>[.02+(R()-.5)*.02,-.2,.05,8])),
 bodyT=[both(tatter(34,.2,.5,.2,.026),tatter(18,1.12,1.5,.17,.02,{sw:.12,sw0:.22}),tatter(10,.9,1.25,.13,.015,{sw:.1,ok:(x,y,z)=>z>.08}),sinews(16,-.12,.09,1.12,1.4,.1,.15),trickle(9,(R,i)=>[(R()-.5)*.2,.98+R()*.1,.24,9])),
  both(tatter(36,.18,.48,.2,.026),tatter(26,1.12,1.4,.15,.022,{sw:.12,sw0:.22}),trickle(5,R=>[-.06+(R()-.5)*.1,.8,.3,8]),B=>{if(B.lv===2)return;for(const[k,o]of[[.55,1.16],[-.5,1.2]]){const p=[];for(let i=0;i<=44;i++){const a=i/44*6.2832;let R_=.217,x=Math.sin(a)*R_/.86,y=o+x*k;R_=.217+(1.25-y)*.05;x=Math.sin(a)*R_/.86;p.push([x,o+x*k,Math.cos(a)*R_])}B.links(p,IRN)}for(const[x,z,n]of[[.13,.24,.42],[-.16,.2,.3]]){B.csw=.32;B.links([[x,.93,z],[x*1.05,.93-n*.5,z+.035],[x*1.02,.93-n,z+.05]],IRN);B.csw=0}}),
  both(tatter(30,.45,.72,.24,.024),tatter(9,1.15,1.45,.1,.011,{skin:1,sw:0,sw0:.08}),sinews(20,-.11,.12,1.02,1.22,.09,.13),vein(12,(x,y,z)=>y>1.25&&Math.abs(x)>.04,R=>[(R()-.5),-.4+R()*.8,(R()-.5)*.5],10,.0044),trickle(9,(R,i)=>[(R()-.5)*.2,1.2+R()*.2,.13,9])),
  both(tatter(36,.28,.56,.2,.03),tatter(12,.7,.95,.16,.02,{sw:.2}),trickle(6,(R,i)=>[i%2?.12:-.14,1.2+(i%2)*.1,.2,9]),B=>{if(B.lv===2)return;const R=B.R;for(let i=0;i<14;i++){const a=(i-6.5)*.21;B.lump(Math.sin(a)*.232,1.055+.012*Math.cos(a*2),Math.cos(a)*.2,.0085,.0085,.0085,mixc(GOLD,RUST,R()*.6))}for(const s of[-1,1])for(let i=0;i<5;i++)B.lump(s*(.275+.018*i),1.565-i*.03,.085-i*.006,.0075,.0075,.0075,GOLD)})],
 cuff=tatter(12,-.4,-.24,.12,.017,{floor:-9,sw:.12,sw0:.25}),legT=both(tatter(12,-.36,-.2,.09,.013,{floor:-.5,sw:.05,sw0:.1}),vein(5,(x,y,z)=>y<-.32&&y>-.45,R=>[(R()-.5)*.4,-1,0],8,.0034));
const zGeo=[];const foreG=""")
r("lod(claw(ROT),...FB,.0098)","lod(fine_(claw(ROT)),...FB,.0098,0,armT)")
r("lod(claw(BONE),...FB,.0098)","lod(fine_(claw(BONE)),...FB,.0098,0,trickle(5,R=>[.02,-.2,.05,8]))")
r("const carve=[],lod=","const fine_=f=>{f.fine=.8;return f},carve=[],lod=")
r("legG=await lod(legF,[-.11,-.63,-.11],[.11,.12,.21],.014)","legG=await lod(legF,[-.11,-.63,-.11],[.11,.12,.21],.014,0,legT)")
r("lod(bodies[i],...BB,.0205,hang)","lod(bodies[i],...BB,.0205,hang,bodyT[i])")
r("lod(uppers[i],...AB,.0135)","lod(uppers[i],...AB,.0135,0,i===2?vein(8,(x,y,z)=>y<-.02,R=>[(R()-.5)*.3,-1,0],10,.0044):cuff)")
r("const headT=[both(bite(0),","const headT=[both(mouthB,temple,bite(0),");r(",bite(3),both(bite(5,BONE),",",both(mouthB,temple,bite(3)),both(mouthB,bite(5,BONE),")
r("lod(abB,[-.62,-.02,-.6],[.62,1.78,.66],.024,hang)","lod(abB,[-.62,-.02,-.6],[.62,1.78,.66],.024,hang,both(tatter(46,.1,.4,.2,.034),tatter(26,1.05,1.22,.1,.014,{sw:.15}),trickle(10,(R,i)=>[(R()-.5)*.12,1.5,.2,12]),B=>{B.csw=.25;if(B.lv<2)for(const s of[-1,1])B.links([[s*.2,.98,.36],[s*.24,.78,.42],[s*.2,.6,.44]],GOLD,.017,.005);B.csw=0}))")
r("lod(abU,[-.27,-.5,-.27],[.27,.15,.27],.0165)","lod(abU,[-.27,-.5,-.27],[.27,.15,.27],.0165,0,tatter(20,-.44,-.3,.13,.02,{floor:-9,sw:.12,sw0:.25}))")
r("[.46,1.78,.5],.0215,hang,seam)","[.46,1.78,.5],.0215,hang,both(seam,tatter(24,.2,.8,.2,.026),tatter(10,.95,1.35,.09,.014,{skin:1,sw:0,sw0:.08}),vein(26,(x,y,z,a,b,c)=>y>.82&&y<1.45&&c>-.3,R=>[(R()-.5),(R()-.5)*1.4,(R()-.5)],12,.0062),trickle(12,(R,i)=>[(R()-.5)*.24,.86+R()*.2,.4,9])))")
r("lod(dgA,[-.46,.05,-.44],[.46,1.78,.46],.0215,hang,","lod(dgA,[-.46,.05,-.44],[.46,1.78,.46],.0215,hang,both(tatter(34,.42,.75,.2,.026),trickle(6,R=>[(R()-.5)*.14,1.35,.24,10]),");r("{y:[1.28,1.7]})),head:await lod(dgH","{y:[1.28,1.7]}))),head:await lod(dgH")
r("lod(dgB,[-.46,.05,-.44],[.46,1.78,.46],.0215,hang,","lod(dgB,[-.46,.05,-.44],[.46,1.78,.46],.0215,hang,both(tatter(34,.5,.8,.2,.026),trickle(8,R=>[.1+(R()-.5)*.06,1.17,.2,10]),");r("{y:[1.42,1.72]})),head:await lod(dgK","{y:[1.42,1.72]}))),head:await lod(dgK")
r("both(bite(7),drip,rime(9,","both(bite(7),mouthB,temple,drip,rime(9,");r("both(bite(6),mane(900,","both(bite(6),mouthB,mane(900,")
# ---- a head the right size for the body under it
r("  const hd=dog;z.eg=","  if(z.walks!==0&&!dog&&type!=='wraith'){z.hs=type==='garg'?.84:type==='zed'?.8:type==='bloat'?.86:type==='caster'?.84:type==='abbot'?.86:.9;z.head.scale.setScalar(z.hs);if(type!=='garg')z.head.position.y=1.77-(1-z.hs)*.2}\n  const hd=dog;z.eg=")
r("z.head.scale.set(rnd(.95,1.06)/q,rnd(.94,1.09),1)","{const h=z.hs||1;z.head.scale.set(rnd(.95,1.06)/q*h,rnd(.95,1.07)*h,h)}")
r("put(G.head,0,1.77,.03,w,up?-.12:.1,up?.12:back?.55:-.7);","put(G.head,0,1.73,.03,w,up?-.12:.1,up?.12:back?.55:-.7).scale.setScalar(.8);")
r("m.fore.geometry:null,z,z.scale);","m.fore.geometry:null,z,z.scale*(kind_==='hea'?z.hs||1:1));")
r("king.h=mk(kingG.head,0,1.77,.03);","king.h=mk(kingG.head,0,1.75,.03);king.h.scale.setScalar(.9);")
# ---- skin, cloth and iron
r("float lo=texture2D(dt,vec2(vOP.x+vOP.z*.6,vOP.y)*.8+seed).b;","float lo=clamp(texture2D(dt,vec2(vOP.x+vOP.z*.6,vOP.y)*.8+seed).b+(zq.r-.5)*.2+(zf.a-.5)*.16,0.,1.);zNr=1.-smoothstep(1.4,4.6,length(vViewPosition));if(zNr>0.){vec4 zn=texture2D(zt,one(vOP*17.+seed,normalize(vON)));zGr=mix(zn.r,zn.b,zC*(1.-zF));}")
r("float zF=clamp(vK.x,0.,1.),","zNr=0.;zGr=.5;zRu=0.;float zF=clamp(vK.x,0.,1.),")
r("uniform sampler2D zt;varying vec3 vK;varying float vTear;\n#endif\nvec4 tri(","uniform sampler2D zt;varying vec3 vK;varying float vTear;float zNr,zGr,zRu;\n#endif\nvec4 tri(")
r("#ifdef ZED\nvec2 one(vec3 p,vec3 n)","#ifdef ZED\nvec2 one(vec3 p,vec3 n)")
r("b=mix(b,fl,zF);b=mix(b,cl,zC);","fl=mix(fl,vec3(dot(fl,vec3(.34)))*vec3(1.02,1.05,.86),.32*(1.-hr))*(1.62-.36*hr);cl*=1.12;fl*=mix(1.,.42+1.12*zGr,zNr);cl*=mix(1.,.4+1.15*zGr,zNr*.8);b=mix(b,fl,zF);b=mix(b,cl,zC);if(vMet>.3&&hide.y<.5){float go=step(b.b*1.7,b.r);zRu=smoothstep(.5,.64,lo*.62+zf.a*.4)*(1.-.65*go);float sc=smoothstep(.022,.0,abs(texture2D(dt,vec2(vOP.x+vOP.z*.7,vOP.y*.22)*4.+seed).r-.52));b*=(.5+.35*zq.r+.4*zf.r)*(1.-.35*smoothstep(.6,.35,lo));b=mix(b,mix(vec3(.05,.021,.011),vec3(.15,.056,.02),zf.r)*(.55+.9*zq.a),zRu*.9);b+=b*sc*1.1*(1.-zRu);}")
r("+.16*zq.a):0.;\nb=mix(b,vec3(.085","+.2*zq.a+.12*zf.r-.04):0.;\nb=mix(b,vec3(.085")
r("+.12*dq.g)*(1.-.6*vMet)","+.12*dq.g+.14*(zf.a-.4))*(1.-.6*vMet)")
r("metalnessFactor=vMet;roughnessFactor=mix(roughnessFactor,.28+dq.r*.3,vMet);","metalnessFactor=vMet;roughnessFactor=mix(roughnessFactor,.28+dq.r*.3,vMet);\\n#ifdef ZED\\nmetalnessFactor*=1.-.85*zRu;roughnessFactor=mix(roughnessFactor,.92,zRu);\\n#endif")
r("+hide.z*.004*zq.r;\n#endif","+hide.z*.004*zq.r+zNr*zGr*(.0015*zF+.0013*zC)*(1.-hide.y)-vMet*zRu*.0025*(1.-zq.a);\n#endif")
# ---- light from the sky behind them runs along the shoulders and the crown
r("totalEmissiveRadiance+=vec3(9.,2.2,.4)*smoothstep(.09,0.,bn-dis)","{vec3 up=(viewMatrix*vec4(0.,1.,0.,0.)).xyz;vec3 rn=normalize(normal*.4+(gl_FrontFacing?1.:-1.)*normalize(vNormal));float nv=clamp(dot(rn,normalize(vViewPosition)),0.,1.),ed=pow(1.-nv,2.7)*smoothstep(-.25,.75,dot(rn,up)+.3*abs(rn.x)),oc=clamp(dot(vColor,vec3(1.6)),.25,1.);totalEmissiveRadiance+=mix(vec3(.85,.36,.22),vec3(.28,.55,.85),cold)*ed*oc*(1.-.72*hr)*(1.-ice)*(.55+.45*zW);}\ntotalEmissiveRadiance+=vec3(9.,2.2,.4)*smoothstep(.09,0.,bn-dis)")
# ---- eyes: a ring of fire in a dark, bloodshot ball
r("vec3 e=mix(ir,sc,smoothstep(.56,.64,c));","sc*=mix(vec3(.42,.3,.26),vec3(.72),uHr);ir*=mix(.5,1.,uHr);vec3 e=mix(ir,sc,smoothstep(.56,.64,c));float rg=smoothstep(.62,.46,c)*smoothstep(.13,.27,c)*(.3+1.1*fib)*(.75+.35*en2(vec2(an*5.,uT*2.)))*(1.-uHr);")
r("e*li+vec3(1.5)*sp,smoothstep(0.,.75,vN));}","e*li+vec3(1.5)*sp+diffuse*.3*rg,smoothstep(0.,.75,vN));}")
r("h+bow>0?mixc(ear,RAW,.3):ear,.01)","h+bow>0?mixc(ear,PIT,.55):mixc(ear,fur,.6),.01)")
r("[ext(s,.05,.012),'#8b9aa8',0,-.42,.68,0,-Math.PI/2,0],[ext(s,.05,.012),'#8b9aa8',0,-.42,.68,0,Math.PI/2,0]","Object.assign([ext(s,.05,.012),'#8b9aa8',0,-.42,.68,0,-Math.PI/2,0],{k:2}),Object.assign([ext(s,.05,.012),'#8b9aa8',0,-.42,.68,0,Math.PI/2,0],{k:2})")
# ---- the gargoyle: narrow burning slits under a heavy brow, and cracks through the stone
r("cut(ell(X,y,z,.059,.019,.134,.0225,.0105,.024),PIT,.003);","cut(ell(X,y-(X-.059)*.4,z,.059,.016,.136,.022,.0085,.026),PIT,.002);add(cap(X,y,z,.014,.026,.168,.105,.066,.108,.0145,.0125),GS2,.006);add(cap(X,y,z,.03,-.004,.142,.086,.004,.116,.008,.007),GS,.004);")
r("const eyeB=eyePair(","const eyeS=eyePair(.059,.017,.1125,.0125,1),eyeB=eyePair(")
r("z.eg=type==='wraith'?eyeG:null;","z.eg=type==='wraith'?eyeG:type==='garg'?eyeS:null;")
r("z.eye=addM(z.eg||(hd?houndEyeB:eyeB),z.eg?eyeGM:","z.eye=addM(z.eg||(hd?houndEyeB:eyeB),type==='wraith'?eyeGM:")
r("ggH.fine=.76;","const crackT=(n,len)=>B=>{if(B.lv)return;const R=B.R,p=B.g.attributes.position.array;for(let i=0;i<n;i++){const j=B.find(()=>true);if(j>=0)B.creep(p[j*3],p[j*3+1],p[j*3+2],R()-.5,R()-.7,R()-.5,len+R()*6|0,.017,.0034,.0012,PIT,1.1,0,-.35)}};ggH.fine=.66;")
r("body:await lod(ggB,[-.44,.38,-.96],[.44,1.72,.42],.0205)","body:await lod(ggB,[-.44,.38,-.96],[.44,1.72,.42],.0205,0,crackT(26,10))")
r("[.34,.54,.3],.0125,0,ggT)","[.34,.54,.3],.0125,0,both(ggT,crackT(7,6)))")
r("up:await lod(ggU,[-.13,-.45,-.22],[.13,.13,.14],.0145)","up:await lod(ggU,[-.13,-.45,-.22],[.13,.13,.14],.0145,0,crackT(5,8))")
