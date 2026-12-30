# ---- THE DEAD, SEEN CLOSE: faces with lids, noses and separate teeth, real strands of hair and fur, finer cloth, bone that looks like bone ----
def span(a,b,new):
    global s
    if s.count(a)!=1: raise SystemExit(f'SPAN {s.count(a)}: {a[:90]}')
    i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+new+s[j:]
# ---- parts too fine to sculpt (teeth, strands, claws, stitches) are laid on the finished shape as their own small meshes
r("const carve=[],lod=async(fn,lo,hi,st,sway)=>{const lg=fn===legF?1:sway===hang?2:0,far=lgOf(sculpt(fn,lo,hi,st*1.95,sway,.003),lg),g=[far,far,lgOf(sculpt(fn,lo,hi,st*3.3,sway,.007),lg)];g.lg=lg;carve.push([g,()=>sculptG(fn,lo,hi,st*(isTouch?1.18:.95),sway)]);",
"""const dress=(g,fn,lv)=>{if(!fn)return g;let q=7;const R=()=>(q=q*16807%2147483647)/2147483647,A=g.attributes,n0=A.position.count,P=[],N=[],K=[],M=[],W=[],D=[],X=[];
  const v=(x,y,z,a,b,c,k,l,sw)=>{P.push(x,y,z);N.push(a,b,c);K.push(k[0]*l,k[1]*l,k[2]*l);M.push(k[3]||0);D.push(k[4]||0,k[5]||0,k[6]||0);W.push(sw);return n0+P.length/3-1};
  const B={lv,R,g,
    // a round-cornered lump: a tooth, a bead, a rivet. rz leans it sideways, rx forward
    lump(x,y,z,a,b,c,k,sw=0,rz=0,rx=0,ry=0){const nu=lv?5:7,nv=lv?3:5,o=[],cz=Math.cos(rz),sz=Math.sin(rz),cx=Math.cos(rx),sx=Math.sin(rx),cy=Math.cos(ry),sy=Math.sin(ry),f=(p)=>Math.sign(p)*Math.pow(Math.abs(p),.62);for(let j=0;j<=nv;j++)for(let i=0;i<nu;i++){const t=j/nv*Math.PI,u=i/nu*6.2832,X0=Math.sin(t)*Math.cos(u),Y0=Math.cos(t),Z0=Math.sin(t)*Math.sin(u),w=(p,q_,r_)=>{let e=p*cz-q_*sz,h=p*sz+q_*cz,l=h*sx+r_*cx;h=h*cx-r_*sx;return[e*cy+l*sy,h,l*cy-e*sy]},p=w(f(X0)*a,f(Y0)*b,f(Z0)*c),m=w(X0/a,Y0/b,Z0/c),l=hy3(...m)||1;o.push(v(x+p[0],y+p[1],z+p[2],m[0]/l,m[1]/l,m[2]/l,k,.8+.3*(j/nv),sw))}
      for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a0=o[j*nu+i],b0=o[j*nu+(i+1)%nu],c0=o[(j+1)*nu+i],d0=o[(j+1)*nu+(i+1)%nu];X.push(a0,b0,c0,b0,d0,c0)}},
    // a tapering tube along points: a claw, a cord, a vein, a lock of hair
    tube(p,r0,r1,k,sw=0,k1=k){const ns=lv?4:6,o=[];for(let i=0;i<p.length;i++){const a=p[Math.max(0,i-1)],b=p[Math.min(p.length-1,i+1)];let dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],l=hy3(dx,dy,dz)||1;dx/=l;dy/=l;dz/=l;let ux=Math.abs(dy)<.9?-dz:0,uy=Math.abs(dy)<.9?0:dz,uz=Math.abs(dy)<.9?dx:-dy;l=hy3(ux,uy,uz)||1;ux/=l;uy/=l;uz/=l;const wx=dy*uz-dz*uy,wy=dz*ux-dx*uz,wz=dx*uy-dy*ux,t=i/(p.length-1),r=r0+(r1-r0)*t,kk=mixc(k,k1,t);for(let j=0;j<ns;j++){const c=Math.cos(j/ns*6.2832),h=Math.sin(j/ns*6.2832),nx=ux*c+wx*h,ny=uy*c+wy*h,nz=uz*c+wz*h;o.push(v(p[i][0]+nx*r,p[i][1]+ny*r,p[i][2]+nz*r,nx,ny,nz,kk,1,typeof sw==='function'?sw(p[i][1]):sw))}}
      for(let i=0;i<p.length-1;i++)for(let j=0;j<ns;j++){const a=o[i*ns+j],b=o[i*ns+(j+1)%ns],c=o[(i+1)*ns+j],d=o[(i+1)*ns+(j+1)%ns];X.push(a,b,c,b,d,c)}},
    // hair: thin blades rooted on the shape. where(x,y,z,nx,ny,nz) says how long (0 for none), way says which way they lie
    hair(n,w,where,way,shade=1,bend=.35){if(lv===2)return;n=n*(isTouch?.4:1)*(lv?.3:1)|0;if(lv)w*=1.7;const p=A.position.array,m=A.normal.array,k=A.color.array,s0=A.sway.array;let left=n*14;while(n>0&&left-->0){const i=R()*n0|0,x=p[i*3],y=p[i*3+1],z=p[i*3+2],nx=m[i*3],ny=m[i*3+1],nz=m[i*3+2],L=where(x,y,z,nx,ny,k[i*3]/(k[i*3+2]+1e-5));if(!L)continue;n--;const len=L*(.6+R()*.7);let[dx,dy,dz]=way(x,y,z,nx,ny,nz);dx+=(R()-.5)*.5;dy+=(R()-.5)*.5;dz+=(R()-.5)*.5;let l=hy3(dx,dy,dz)||1;dx/=l;dy/=l;dz/=l;let sx=dy*nz-dz*ny,sy=dz*nx-dx*nz,sz=dx*ny-dy*nx;l=hy3(sx,sy,sz)||1;const h=w*(.7+R()*.6)/l;sx*=h;sy*=h;sz*=h;
      const tn=shade*(.62+R()*.75),c=typeof where.c==='function'?where.c(x,y,z,R()):[k[i*3],k[i*3+1],k[i*3+2],0,0,.12,0],lift=bend,jx=(R()-.5)*.006,jz=(R()-.5)*.006,q0=[x-nx*.004+jx,y-ny*.004,z-nz*.004+jz],q1=[q0[0]+dx*len*.5+nx*len*lift*.6,q0[1]+dy*len*.5+ny*len*lift*.6,q0[2]+dz*len*.5+nz*len*lift*.6],q2=[q0[0]+dx*len+nx*len*lift*.35,q0[1]+dy*len+ny*len*lift*.35,q0[2]+dz*len+nz*len*lift*.35],sw=s0[i];
      const a=v(q0[0]-sx,q0[1]-sy,q0[2]-sz,nx,ny,nz,c,tn*.62,sw),b=v(q0[0]+sx,q0[1]+sy,q0[2]+sz,nx,ny,nz,c,tn*.62,sw),e=v(q1[0]-sx*.8,q1[1]-sy*.8,q1[2]-sz*.8,nx,ny,nz,c,tn,sw),f=v(q1[0]+sx*.8,q1[1]+sy*.8,q1[2]+sz*.8,nx,ny,nz,c,tn,sw),t=v(q2[0],q2[1],q2[2],nx,ny,nz,c,tn*1.25,sw);X.push(a,b,e,b,f,e,e,f,t)}}};
  fn(B);if(!P.length)return g;const add_=(k,z,T_)=>{const a=A[k].array,o=new T_(a.length+z.length);o.set(a);o.set(z,a.length);g.setAttribute(k,new T.BufferAttribute(o,A[k].itemSize))},ix=g.index.array,o=new Uint32Array(ix.length+X.length);for(const[k,z]of[['position',P],['normal',N],['color',K],['met',M],['sway',W],['knd',D]])add_(k,z,Float32Array);o.set(ix);o.set(X,ix.length);g.setIndex(new T.BufferAttribute(o,1));return g};
// fine: how much closer the near shape is cut, trim: what is laid on it
const carve=[],lod=async(fn,lo,hi,st,sway,trim)=>{const fine=fn.fine||.95,lg=fn===legF?1:sway===hang?2:0,far=lgOf(dress(sculpt(fn,lo,hi,st*1.85,sway,.0025),trim,1),lg),g=[far,far,lgOf(dress(sculpt(fn,lo,hi,st*(fn.far||3.3),sway,fn.far?.0085:.007),trim,2),lg)];g.lg=lg;g.trim=trim;carve.push([g,()=>sculptG(fn,lo,hi,st*(isTouch?Math.max(1.05,fine*1.25):fine),sway)]);""")
r("const g=j[0];g[0]=lgOf(r.value,g.lg);","const g=j[0];g[0]=lgOf(dress(r.value,g.trim,0),g.lg);")

# ---- the face. Sockets that hold the eye, lids over it, a rotted nose, one cheek gone, a jaw with a chin
span("const headBase=(x,y,z,s,b=ROT)=>{","const ribs=","""const SOC=col('#38191b',0,1,.35),LIP=col('#3d1c1e',0,.8,.55),BRU=col('#54424a',0,1,.1);
const skullBase=(x,y,z,s=0,b=BONE)=>{const X=Math.abs(x),n=.004*(vn(x*40+40,y*40+z*30+60)-.5);
  add(ell(X,y,z,0,.092,-.04,.137,.146,.17)+n,b);add(ell(X,y,z,0,.07,.045,.1,.088,.09)+n,b,.04);add(ell(X,y,z,0,-.04,.05,.07,.075,.085)+n,b,.03);
  cut(ell(X,y,z,.15,.035,.05,.034,.062,.055),b,.03);
  add(cap(X,y,z,.014,.057,.14,.088,.062,.1,.0155,.0125),b,.016);
  add(cap(X,y,z,.05,-.036,.118,.104,-.022,.078,.0165,.0125),b,.014);add(cap(X,y,z,.104,-.022,.078,.128,-.002,-.02,.0115,.009),b,.012);
  cut(ell(X,y,z,.057,.017,.146,.0345,.031,.052),PIT,.009);add(sph(X,y,z,.059,.0205,.1,.0262),mixc(b,RAW,.6),.007);cut(ell(X,y,z,.059,.0205,.13,.0215,.0115,.024),PIT,.004);for(let i=0;i<3;i++)add(cap(X,y,z,.059+Math.sin(i*2.1+1)*.03,.02+Math.cos(i*2.1+1)*.027,.11,.059,.02,.1,.0035,.006),RAW,.003);
  add(cap(X,y,z,0,.046,.147,0,.012,.163,.012,.008),b,.012);cut(cap(X,y,z,.003,-.002,.172,.0115,-.034,.166,.007,.0105),PIT,.004);add(cap(X,y,z,0,-.03,.15,0,-.045,.165,.004,.004),b,.006);
  add(ell(X,y,z,0,-.075,.09,.055,.035,.066)+(y<-.06&&z>.06?.0018*Math.sin(x*330):0),b,.02);
  cut(ell(X,y,z,0,-.126,.142,.055,.034,.08),PIT,.006);cut(ell(X,y,z,.095,-.09,.05,.022,.045,.045),PIT,.012);add(cap(X,y,z,0,-.1,.146,.048,-.103,.114,.0078,.0065),mixc(b,GUM,.6),.005);
  for(const[a,c,d,e,f,g]of[[.02,.2,.1,.045,.165,.13],[.045,.165,.13,.035,.12,.147],[.035,.12,.147,.06,.085,.145],[-.09,.19,.03,-.06,.215,-.03],[-.06,.215,-.03,-.085,.2,-.08]])if(y>.05)cut(cap(x*(s?-1:1),y,z,a,c,d,e,f,g,.0032),PIT,.003);
  for(let i=0;i<4;i++)add(cap(X,y,z,.1-i*.013,-.03,.055+i*.014,.08-i*.008,-.155,.06+i*.012,.0045,.0032),i%2?GUT:RAW,.004);
  const jd=Math.min(cap(X,y,z,.096,-.055,-.005,.074,-.165,.05,.0145,.0155),cap(X,y,z,.074,-.165,.05,.03,-.198,.125,.0165,.0165),cap(X,y,z,0,-.202,.135,.03,-.198,.125,.0175,.0165));if(jd<.08){add(jd+n,b,.01);const gd=cap(X,y,z,0,-.178,.14,.046,-.168,.106,.0085,.0075);add(gd,mixc(b,GUM,.6),.005);const to=ell(x,y,z,.005,-.16,.075,.024,.011,.05);add(to,GUT,.005);sJ=Math.min(jd,gd,to)}
  add(cap(x,y,z,0,-.1,-.05,0,-.33,-.05,.027,.033)+.004*Math.sin(y*170),b,.02);for(const q of[-1,1])add(cap(x,y,z,q*.05,-.09,-.03,q*.02,-.33,.0,.0085,.0095),RAW,.008)};
skullBase.fine=.8;
const headBase=(x,y,z,s,b=ROT)=>{const X=Math.abs(x),q=s?x:-x,skin=b[4]>.5,dk=skin?mixc(b,SOC,.62):mixc(b,PIT,.7),n=.010*(vn(x*26+40,y*26+z*19+60)-.5)+(skin&&z>0?.0026*Math.sin(y*165+X*34+3*vn(x*30+9,y*30+9))*sst(.075,.105,y)*sst(.2,.15,y)+.0016*Math.sin(y*260-X*120)*sst(.05,.09,X):0);
  add(ell(X,y,z,0,.085,-.035,.137,.15,.17)+n,b);add(ell(X,y,z,0,-.012,.038,.099,.13,.106)+n,b,.045);
  cut(ell(X,y,z,.142,.072,.06,.03,.055,.055),b,.045);
  add(cap(X,y,z,.013,.058,.146,.088,.074,.096,.021,.015),b,.02);cut(cap(X,y,z,0,.075,.172,0,.052,.18,.008,.006),b,.012);
  add(cap(X,y,z,.05,-.032,.121,.121,-.006,.04,.021,.015),b,.02);
  cut(ell(X,y,z,.059,.02,.146,.036,.027,.038),dk,.016);
  if(skin){add(sph(X,y,z,.059,.021,.1035,.0268),mixc(b,BRU,.55),.006);cut(ell(X,y,z,.059,.0205-(x*(s?1:-1)>0?.002:0),.134,.0225,x*(s?1:-1)>0?.0085:.0115,.024),RAW,.0035);add(cap(X,y,z,.034,-.004,.137,.08,.0,.113,.0065,.004),mixc(b,BRU,.7),.009)}
  add(cap(X,y,z,0,.048,.149,0,.006,.171,.0135,.0125),b,.016);
  if(s){cut(ell(X,y,z,.0115,-.018,.175,.0095,.02,.026),PIT,.006)}else{add(ell(X,y,z,0,-.012,.166,.0195,.015,.019),b,.012);add(sph(X,y,z,.0165,-.02,.154,.0105),b,.008);cut(ell(X,y,z,.0085,-.029,.166,.0058,.009,.011),PIT,.003)}
  add(ell(X,y,z,0,-.068,.092,.061,.045,.067),b,.026);
  cut(cap(X,y,z,.026,-.03,.158,.06,-.092,.112,.0055,.004),dk,.011);
  // one cheek eaten away to the sinew, the other sunk to the bone
  cut(ell(q,y,z,-.108,-.075,.066,.026,.045,.05),b,.04);cut(ell(q,y,z,.104,-.088,.07,.038,.048,.056),RAW,.014);if(q>.04&&y<0)for(let i=0;i<4;i++)add(cap(q,y,z,.104-i*.0125,-.036,.046+i*.02,.083-i*.011,-.15,.062+i*.0165,.0052,.0036),i%2?GUT:RAW,.004);
  cut(ell(X,y,z,0,-.126,.142,.055,.0365,.08),PIT,.008);
  add(cap(X,y,z,0,-.09,.162,.046,-.099,.129,.0088,.007),LIP,.008);add(cap(X,y,z,0,-.1,.147,.048,-.103,.116,.0085,.007),GUM,.005);
  if(X>.1&&z<.05&&z>-.12&&y>-.08&&y<.09){add(ell(X,y,z,.144,.014,-.03,.012,.04,.027),b,.012);cut(ell(X,y,z,.158,.016,-.022,.01,.025,.014),dk,.006)}
  if(s){cut(ell(x,y,z,-.075,.172,.06,.045,.036,.045),RAW,.009);add(ell(x,y,z,-.062,.147,.045,.05,.052,.055),BONE,.004);if(x<0&&y>.12)cut(cap(x,y,z,-.03,.2,.07,-.09,.17,.1,.0035),PIT,.003)}else if(y>.05){cut(cap(x,y,z,.03,.17,.112,.085,.075,.127,.0075),RAW,.007)}
  // the jaw: these points swing when it opens
  const jd=Math.min(cap(X,y,z,.095,-.062,.0,.058,-.176,.088,.019,.0215),cap(X,y,z,0,-.204,.132,.052,-.185,.098,.0245,.0225));if(jd<.09){add(jd+n*.5,b,.014);const cd=ell(X,y,z,0,-.212,.148,.024,.017,.016);add(cd,b,.014);const li=cap(X,y,z,0,-.183,.155,.046,-.173,.118,.008,.0065);add(li,LIP,.007);const gd=cap(X,y,z,0,-.176,.142,.046,-.166,.108,.0095,.008);add(gd,GUM,.005);const to=Math.min(ell(x,y,z,.006,-.156,.088,.029,.0125,.06),cap(x,y,z,.01,-.152,.13,.022,-.163,.158,.013,.009));add(to,GUT,.006);sJ=Math.min(jd,cd,li,gd,to)}
  add(cap(x,y,z,0,-.13,-.03,0,-.32,-.05,.045,.053),b,.03);add(cap(x,y,z,0,-.2,.012,0,-.34,.0,.019,.017)+.0022*Math.sin(y*190),b,.014);for(const q of[-1,1])add(cap(x,y,z,q*.066,-.1,-.03,q*.02,-.33,.012,.012,.011),b,.01)};
headBase.fine=.8;
// teeth: long in the root where the gum has drawn back, some snapped, some gone
const TOOTH2=col('#8f7440',0,0,.55),NICO=col('#4b3418',0,0,.5);
const bite=(s=0,k0=TOOTH,o={})=>B=>{const R=B.R;for(let i=0;i<s*3+2;i++)R();const up=o.up??11,x0=o.w??.047;
  for(let j=0;j<2;j++)for(let i=0;i<up-j;i++){const t=(i+.5)/(up-j)*2-1,a=t*x0,m=Math.abs(t),r1=R(),r2=R(),r3=R();if(r1<(m<.15?.04:.13))continue;const snap=r1>.86?.5:1,l=(m>.25&&m<.5?.0165:m<.25?.0145:.0115)*snap*(.85+.3*r2),k=mixc(mixc(k0,TOOTH2,.25+.6*r3),NICO,r2>.86?.6:.12),dn=j?-1:1,y=j?-.1665:-.108,z=.1535-t*t*(j?.036:.033)-(j?.009:0);
    B.lump(a,y-dn*l*.55,z,(m<.25&&!j?.0062:.0049)*(.9+.25*r2),l,.0046,k,j?-1:0,(r3-.5)*.28,(j?-.05:.08)+(r2-.5)*.2,t*.75)}
  // strings of spit and gum from lip to lip
  if(B.lv<2)for(let i=0;i<3;i++){const a=(R()-.5)*.07,b=a+(R()-.5)*.02;B.tube([[a,-.106,.148-a*a*14],[(a+b)/2,-.13,.15-a*a*14],[b,-.158,.139-b*b*14]],.0016,.0011,mixc(GUT,LIP,R()),-.5)}};
// thin dirty hair that hangs from a scalp
const locks=(n,k,o={})=>B=>{if(B.lv===2)return;const R=B.R,m=B.lv?n*.45|0:isTouch?n*.6|0:n;for(let i=0;i<m;i++){const a=o.a?o.a[0]+R()*(o.a[1]-o.a[0]):.55+R()*5.18,e=(o.e??.15)+R()*(o.h??1.1),r=.142,x=Math.sin(a)*r*Math.cos(e*.8),z=Math.cos(a)*.17*Math.cos(e*.8)-.035,y=.085+.15*Math.sin(e*.9)*.95,l=(o.l??.2)*(.5+R()*.9),ox=Math.sin(a),oz=Math.cos(a),j=(R()-.5)*.03;
    B.tube([[x*.97,y,z*.97],[x+ox*.016+j,y-l*.22,z+oz*.014],[x*1.03+ox*.018+j*2,y-l*.62,z+oz*.012-.006],[x+ox*.008+j*3.4,y-l,z-.012]],(B.lv?.0085:.0055)*(o.r||1),.0009,mixc(k,HEM,R()*.55),.0)}};
const both=(...f)=>B=>f.forEach(q=>q&&q(B));
""")
# the eyes sit inside the lids: smaller, clouded, and never scaled about the middle of the head
r("eyeB=eyePair(.06,.026,.112,.0245,1),eyeH=eyePair(.06,.024,.109,.0175,1,.8)","eyeB=eyePair(.059,.021,.1045,.0215,1),eyeH=eyePair(.059,.021,.1045,.0215,1,.9),eyeW=eyePair(.059,.021,.108,.034,1)")
r("z.eye.scale.setScalar(S.hor?1.18:1);z.stalk=false","z.stalk=false")
r("z.eye.scale.setScalar((S.hor?1.18:1)*(z.cast>0?1.9:1));","z.eye.geometry=z.cast>0?eyeW:S.hor?eyeH:eyeB;")
r("vec3 ir=mix(vec3(.5,.5,.44),diffuse*.05,.45)*fib*smoothstep(.62,.5,c)+diffuse*.05*smoothstep(.34,.17,c);","vec3 ir=mix(vec3(.46,.47,.4),diffuse*.05,.4)*(.45+.55*fib)*smoothstep(.62,.5,c)+diffuse*.05*smoothstep(.34,.17,c);ir=mix(ir,vec3(.4,.41,.36),.4*en2(vec2(n.x*30.,n.y*30.)));")
r("e*=smoothstep(.13,.19,c);","e*=.1+.9*smoothstep(.12,.24,c);")
# ---- each head gets its own teeth and hair
r("for(let i=0;i<4;i++)zGeo.push({body:await lod(bodies[i],...BB,.0205,hang),head:await lod(heads[i],...HB,.0118),","for(const h of heads){h.fine=.8;h.far=2.6}for(const b of bodies)b.fine=.88;\nconst headT=[both(bite(0),locks(46,col('#2a1c16'),{l:.13,e:.1,h:.5,a:[.95,5.33]})),bite(3),both(bite(5,BONE),locks(34,col('#6b6456'),{l:.3,e:.1,h:.9,a:[1.3,4.9]})),null];\nfor(let i=0;i<4;i++)zGeo.push({body:await lod(bodies[i],...BB,.0205,hang),head:await lod(heads[i],...HB,.0118,0,headT[i]),")
# ---- skin, cloth and bone. Threads a third the size, veins that stay under the skin, bone with cracks and old stains
r("vec4 zq=triz(vOP*3.3+seed,normalize(vON));","vec4 zq=triz(vOP*3.3+seed,normalize(vON)),zf=triz(vOP*7.+seed,normalize(vON));if(knit>.0)zq.b=mix(zq.b,zf.b,.62);")
s=s.replace("if(knit>.0)zq.b=mix(","if(vK.z>.3)zq.b=mix(")
r("fl=mix(fl,vec3(.035,.02,.05),zq.g*.62*(1.-zW));","fl=mix(fl,vec3(.05,.025,.055),zq.g*.36*(1.-zW));{float po=zf.r;fl*=.62+.72*po;zq.r=mix(zq.r,po,.45);}")
r("b=mix(b,fl,zF);b=mix(b,cl,zC);","b=mix(b,fl,zF);b=mix(b,cl,zC);{float bo=(1.-zF)*(1.-zC)*(1.-zW)*(1.-vMet)*step(hide.y+hide.z,.01);vec3 bn=b*(.5+.75*zq.a)*(.7+.55*zq.r);bn*=mix(vec3(1.08,1.04,.96),vec3(.6,.44,.27),smoothstep(.2,1.,lo)*.75);b=mix(b,bn,bo);}")
r("float bl=smoothstep(.66,.8,","float bl=smoothstep(.7,.86,")
# ---- the starved one, the abbots, the king and the caged dead have real skulls
r("(x,y,z)=>{headBase(x,y,z,1,BONE);cut(ell(x,y,z,.07,.18,.0,.06,.05,.07),PIT,.012);","(x,y,z)=>{skullBase(x,y,z,1);if(x>0&&y>.05){cut(ell(x,y,z,.075,.185,.0,.05,.04,.06),PIT,.006);add(ell(x,y,z,.06,.15,-.005,.05,.045,.06),GORE,.006)}if(z<.09)add(Math.max(ell(X_(x),y,z,0,.09,-.045,.141,.15,.17),-(ell(x,y,z,.03,.1,.05,.13,.17,.13)+.05*vn(x*18+30,y*18+z*12+30))),ROT,.004);")
r("const heads=[\n","const X_=Math.abs,heads=[\n")
r("const abH=(x,y,z)=>{headBase(x,y,z,0,BONE);","const abH=(x,y,z)=>{skullBase(x,y,z,0);")
r("const kgH=(x,y,z)=>{headBase(x,y,z,0,BONE);","const kgH=(x,y,z)=>{skullBase(x,y,z,0);")
r("g=sculpt((x,y,z)=>headBase(x,y,z,1,BONE),[-.27,-.255,-.3],[.27,.36,.27],.014)","g=dress(sculpt((x,y,z)=>skullBase(x,y,z,1),[-.27,-.255,-.3],[.27,.36,.27],.012),bite(5,BONE),0)")
r("headBase((x-.07)*.95+(y-1.16)*.3,(y-1.16)*.95-(x-.07)*.3,z-.09,1,BONE)}","skullBase((x-.07)*.95+(y-1.16)*.3,(y-1.16)*.95-(x-.07)*.3,z-.09,1)}")
# the monk's bowl of felt is a scalp now: stubble, a scabbed crown and a ring of hair
r("if(y>.1)add(ell(x,y,z,.02,.075,-.03,.153,.168+.012*t,.18),col0,.004);","if(y>.03)add(Math.max(ell(x,y,z,.0,.082,-.036,.1405,.153+.004*t,.1735),z-.075-.03*t),mixc(ROT,col0,.45+.4*t),.006);")
r("locks(46,col('#2a1c16'),{l:.13,e:.1,h:.5,a:[.95,5.33]})","locks(86,col('#33241b'),{l:.12,e:.12,h:.75,a:[.95,5.33]})")
r("head:await lod(abH,[-.27,-.36,-.28],[.27,.82,.27],.0135)","head:await lod(abH,[-.27,-.36,-.28],[.27,.82,.27],.0135,0,both(bite(2,BONE),locks(80,col('#8d8676'),{l:.24,e:0,h:.4,a:[1.5,4.8],r:.45})))")

# ---- hounds and wolves: one real dog's skull under both, lips drawn back off the teeth, ears that are thin and torn, a coat of hair
span("const hdB=(x,y,z)=>{","// each part comes in a close-up","""const NOSE=col('#0d0a0b',0,.2,.9),HSK=col('#35231f',0,.8,.25);
const dogHead=(fur,pale,ear,w)=>(x,y,z)=>{const X=Math.abs(x),c=mixc(pale,fur,sst(-.07,.045,y)),n=.004*(vn(x*45+z*30+40,y*45+60)-.5);
  add(ell(X,y,z,0,.035,-.03,.098*w,.088,.118)+n,c);add(ell(X,y,z,.066*w,-.012,-.012,.042,.066,.072)+n,c,.03);add(cap(X,y,z,0,.02,-.06,0,-.03,-.16,.1*w,.115*w)+n,c,.05);
  add(cap(X,y,z,0,.026,.08,0,.004,.325,.05,.028),c,.03);add(cap(X,y,z,.024,-.012,.13,.017,-.02,.33,.031,.02),c,.02);
  add(cap(X,y,z,.018,.077,.088,.077*w,.074,.066,.0165,.013),c,.016);cut(cap(X,y,z,0,.08,.1,0,.06,.16,.009,.005),c,.014);
  cut(ell(X,y,z,.066,.045,.122,.0235,.0175,.026),SOC,.012);add(sph(X,y,z,.0605,.048,.098,.0186),mixc(c,PIT,.6),.004);cut(ell(X,y,z,.066,.0485,.121,.0155,.0082,.02),PIT,.003);
  for(let i=0;i<4;i++)add(cap(X,y,z,.004,.036-i*.007,.165+i*.034,.034,.008-i*.004,.15+i*.036,.0042,.003),mixc(c,PIT,.2),.005);
  add(ell(X,y,z,0,.008,.352,.0235,.0185,.018),NOSE,.006);cut(ell(X,y,z,.0115,.006,.369,.0055,.0062,.01),PIT,.002);cut(cap(X,y,z,0,-.004,.372,0,-.035,.352,.0025),PIT,.002);
  cut(ell(X,y,z,0,-.069,.235,.041,.0235,.15),PIT,.007);add(cap(X,y,z,.013,-.041,.335,.043,-.047,.13,.0075,.008),GUM,.005);
  const jd=Math.min(cap(X,y,z,.06*w,-.055,-.01,.034,-.112,.14,.03,.021),cap(X,y,z,.034,-.112,.14,.014,-.112,.3,.0195,.0155),cap(X,y,z,0,-.112,.305,.014,-.112,.3,.0155));if(jd<.08){add(jd+n,mixc(c,pale,.5),.014);const g=cap(X,y,z,.014,-.099,.3,.037,-.094,.13,.007),t=cap(X,y,z,.006,-.082,.1,.007,-.083,.285,.017,.0135);add(g,GUM,.005);add(t,GUT,.005);sJ=Math.min(jd,g,t)}
  // ears: a thin leaf, hollow in front
  const ex=X-.071*w,ey=y-.085,ez=z+.035,u=ey*.93+ex*.36,p=ex*.93-ey*.36,h=ez+u*.35;if(u>-.05&&u<.2){const wd=.040*Math.sqrt(Math.max(0,1-u/.165))*(1-.25*sst(.1,.16,u)),bow=.55*p*p/.04;add(Math.max(hy2(Math.max(0,Math.abs(p)-wd),h+bow)-.0085,-.03-u)*.8,h+bow>0?mixc(ear,RAW,.3):ear,.01)}};
const fangs=B=>{const R=B.R;for(const s of[-1,1]){for(let j=0;j<2;j++){const sw=j?-1:0,d=j?1:-1,y=j?-.1:-.044,x=s*(j?.018:.0235),z=j?.302:.322;B.tube([[x,y,z],[x*1.12,y+d*.02,z+.004],[x*1.12,y+d*.037,z-.004],[x*1.02,y+d*(j?.043:.052),z-.014]],.0068,.0008,TOOTH,sw,mixc(TOOTH,BONE,.3));for(let i=0;i<5;i++){const Z=z-.036-i*.029,q=s*(j?.021+i*.0036:.026+i*.0038);B.tube([[q,y-d*.003,Z],[q*1.03,y+d*.011,Z-.001],[q,y+d*(.019-(i%3)*.004+R()*.004),Z-.004]],.0068,.0012,mixc(TOOTH,TOOTH2,R()*.7),sw)}
    for(let i=0;i<3;i++)B.lump(s*(.003+i*.0056),y+d*.006,z+.016-i*.003,.0027,.0075,.003,mixc(TOOTH,TOOTH2,R()*.6),sw)}
    for(let i=0;i<5;i++){const a=.2+i*.05;B.tube([[s*.03,-.012+(i%2)*.008,a+.06],[s*(.055+i*.004),-.012+(i%2)*.012,a+.03],[s*(.078+i*.006),-.03,a-.01]],.0009,.0003,HEM)}}
  for(let i=0;i<3;i++){const a=(R()-.5)*.05;B.tube([[a,-.055,.27+R()*.05],[a*1.05,-.08,.29],[a*1.1,-.105,.29]],.0014,.0009,mixc(GUT,LIP,.4),-.5)}};
const coat=(n,w,len,o={})=>B=>{B.hair(n,w,len,o.way||((x,y,z,nx,ny,nz)=>[nx*.25,-.35+ny*.1,-1]),o.shade||1,o.bend??.3)};
// a starved hound: hide over ribs, one flank torn open, spines of cold fire along its back
const hdB=(x,y,z)=>{const X=Math.abs(x),f=.006*(vn(x*30+40,y*30+z*24+60)-.5),c=mixc(FUR,HSK,sst(.72,.55,y)*.8);add(ell(X,y,z,0,.63,.2,.13,.2,.25)+f,c);add(cap(X,y,z,0,.69,.05,0,.735,-.4,.112,.07)+f,c,.06);add(ell(X,y,z,.08,.61,-.47,.072,.165,.125)+f,c,.045);add(ell(X,y,z,.098,.62,.3,.062,.19,.1)+f,c,.035);add(cap(X,y,z,0,.72,.32,0,.875,.56,.108,.078)+f,c,.05);add(cap(X,y,z,.05,.62,.42,.045,.8,.56,.02,.016),c,.014);add(cap(X,y,z,0,.8,.3,0,.79,-.5,.03,.026),c,.025);
  for(let i=0;i<8;i++){const Z=.27-i*.058;add(chain(X,y,z,[[.03,.81,Z+.01],[.112-i*.004,.74,Z],[.124-i*.005,.62,Z+.012],[.07,.5+i*.012,Z+.05]],.0095,.0075),c,.011)}
  cut(ell(x,y,z,.13,.62,-.02,.05,.085,.12),GORE,.012);if(x>0)for(let i=2;i<6;i++){const Z=.27-i*.058;add(chain(x,y,z,[[.1,.74,Z],[.117,.62,Z+.012],[.08,.53,Z+.04]],.0085,.007),BONE,.004)}
  cut(cap(x,y,z,-.13,.78,.3,-.12,.6,.2,.013,.008),RAW,.006);
  for(let i=0;i<9;i++){const Z=.42-i*.115,a=.82-Math.max(0,-.1-Z)*.1+Math.max(0,Z-.15)*.25;add(ell(x,y,z,0,a-.01,Z,.022,.022,.034),BONE,.012);add(cap(x,y,z,0,a,Z,0,a+.14-Math.abs(i-3)*.012,Z-.09,.0165,.002),CY,.007)}add(chain(x,y,z,[[0,.77,-.55],[0,.74,-.75],[0,.62,-.95],[.03,.62,-1.12]],.028,.009)+.003*Math.sin(z*130),HSK,.03)};
const hdH=dogHead(FUR,HSK,FUR2,.94);
const dogLeg=(c,p,w)=>(x,y,z)=>{const n=.004*(vn(x*40+40,y*40+z*30+60)-.5);add(cap(x,y,z,0,.05,.01,0,-.17,-.035,.066*w,.04*w)+n,c);add(ell(x,y,z,0,-.06,-.02,.05*w,.11,.062*w)+n,c,.02);add(cap(x,y,z,0,-.17,-.035,0,-.26,-.07,.036*w,.024),c,.014);add(cap(x,y,z,0,-.26,-.07,0,-.43,.012,.0215,.0185),p,.012);add(cap(x,y,z,0,-.2,-.082,0,-.4,-.02,.0065),p,.008);add(sph(x,y,z,0,-.262,-.07,.026),p,.012);
  add(ell(x,y,z,0,-.455,.035,.033*w,.026,.045),p,.015);for(let i=0;i<4;i++){const a=(i-1.5)*.021*w;add(ell(x,y,z,a,-.468,.082-Math.abs(i-1.5)*.012,.0125,.0165,.03),p,.006)}add(ell(x,y,z,0,-.487,.045,.026,.008,.036),NOSE,.006)};
const paw=(w,k)=>B=>{for(let i=0;i<4;i++){const a=(i-1.5)*.021*w,z=.106-Math.abs(i-1.5)*.012;B.tube([[a,-.463,z],[a*1.05,-.464,z+.018],[a*1.1,-.482,z+.034]],.0058,.0008,k)}};
const hdL=dogLeg(FUR,HSK,1);
""")
r("const houndG={body:await lod(hdB,[-.24,.3,-1.2],[.24,1.12,.74],.0165),head:await lod(hdH,[-.2,-.22,-.22],[.2,.3,.44],.0105),leg:await lod(hdL,[-.12,-.54,-.17],[.12,.15,.2],.0125)};","""hdB.fine=.8;hdH.fine=.74;hdL.fine=.8;
const mange=(x,y,z)=>vn(x*9+z*7+40,y*9+z*5+60);
const houndG={body:await lod(hdB,[-.24,.3,-1.2],[.24,1.12,.74],.0165,0,coat(2600,.0042,(x,y,z,nx,ny)=>y<.56||Math.abs(x)<.03&&y>.86||mange(x,y,z)>(y>.7?.68:.45)||x>.06&&y<.74&&y>.52&&z<.1&&z>-.14?0:(y>.74?.085:.05)+(z>.3?.035:0))),head:await lod(hdH,[-.2,-.22,-.22],[.2,.3,.44],.0105,0,both(fangs,coat(1000,.0028,(x,y,z)=>z>.09&&!(y<-.12&&z<.2)||y>.11||mange(x,y,z)>.62?0:.045))),leg:await lod(hdL,[-.12,-.54,-.17],[.12,.15,.2],.0125,0,both(paw(1,BONE),coat(260,.003,(x,y,z)=>y<-.2||mange(x,y,z)>.55?0:.035,{way:()=>[0,-1,-.4]})))};""")
span("const wfB=(x,y,z)=>{","const HB2=","""const wfB=(x,y,z)=>{const X=Math.abs(x),f=.008*(vn(x*26+40,y*26+z*20+60)-.5),c=mixc(WL,mixc(WF,WD,sst(.7,.88,y)),sst(.48,.66,y));add(ell(X,y,z,0,.63,.2,.16,.225,.28)+f,c);add(cap(X,y,z,0,.69,.1,0,.71,-.45,.135,.1)+f,c,.08);add(ell(X,y,z,.07,.635,-.46,.088,.165,.15)+f,c,.05);add(ell(X,y,z,.105,.62,.3,.072,.2,.115)+f,c,.04);add(ell(X,y,z,0,.77,.4,.165,.2,.16)+f,mixc(c,WL,.35),.07);add(cap(X,y,z,0,.8,.38,0,.9,.56,.125,.1)+f,c,.05);
  cut(cap(x,y,z,-.16,.74,.2,-.15,.56,.12,.014,.007),RAW,.006);cut(cap(x,y,z,-.165,.72,.13,-.15,.58,.06,.01,.005),RAW,.006);
  add(chain(x,y,z,[[0,.72,-.55],[0,.74,-.78],[0,.6,-1],[0,.5,-1.14]],.045,.024)-.02*sst(.0,.3,-z-.6)*sst(1.2,.9,-z)+f,c,.04);for(let i=0;i<8;i++){const Z=.3-i*.105;spk(x,y,z,[0,.83-Math.max(0,-Z)*.08,Z],[0,1.03-Math.abs(i-3)*.018,Z-.1],.022)}};
const wfH=dogHead(WF,WL,WD,1.12),wfL=dogLeg(WF,WL,1.12);wfB.fine=.8;wfH.fine=.74;wfL.fine=.8;
""")
r("const wolfG={body:await lod(wfB,[-.28,.3,-1.24],[.28,1.14,.78],.0175),head:await lod(wfH,[-.22,-.24,-.24],[.22,.28,.42],.011),leg:await lod(wfL,[-.14,-.54,-.17],[.14,.17,.2],.013)};","""const wolfG={body:await lod(wfB,[-.28,.3,-1.24],[.28,1.14,.78],.0175,0,coat(5200,.0052,(x,y,z)=>Math.abs(x)<.025&&y>.87?0:z<-.6?.13:z>.24&&y>.5?.125:y>.7?.09:.07)),head:await lod(wfH,[-.22,-.24,-.24],[.22,.28,.42],.011,0,both(fangs,coat(1900,.003,(x,y,z)=>z>.3||y>.1&&z>-.09||z>.1&&y<0||z>.08&&y>.02&&y<.075?0:z>.08?.018:z>0?.04:.075))),leg:await lod(wfL,[-.14,-.54,-.17],[.14,.17,.2],.013,0,both(paw(1.12,NOSE),coat(420,.0036,(x,y,z)=>y<-.24?0:.05,{way:()=>[0,-1,-.4]})))};""")
r("houndEyeB=eyePair(.072,.044,.112,.0185,1)","houndEyeB=eyePair(.0605,.048,.1005,.0152,1)")
# short hide between the hairs, not wood grain
r("float fr=texture2D(zt,vec2((vOP.x+vOP.y)*7.,vOP.z*1.3-vOP.y*.9)+seed).r;b*=mix(1.,.28+1.45*fr,hide.z);zq.r=mix(zq.r,fr*1.7,hide.z);","float fr=texture2D(zt,vec2((vOP.x+vOP.y)*9.,vOP.z*2.6-vOP.y*1.4)+seed).r;b*=mix(1.,.62+.7*fr,hide.z*(1.-zW));zq.r=mix(zq.r,fr*1.1,hide.z*.6);")
r("if(W&&dog)m.color.setRGB(.78,1.02,1.4);","if(W&&dog)m.color.setRGB(.6,.7,.84);")
# ---- the gargoyle: a brute's face, not a horse's. Tool marks, lichen and broken edges instead of scribbles
span("const ggH=(x,y,z)=>{","const ggU=","""const ggH=(x,y,z)=>{const X=Math.abs(x),n=.005*(vn(x*34+40,y*34+z*26+60)-.5);add(ell(X,y,z,0,.055,-.03,.125,.12,.14)+n,GS);add(ell(X,y,z,.075,-.03,.02,.06,.075,.085)+n,GS,.04);
  add(ell(X,y,z,0,-.035,.11,.075,.055,.085)+n,GS,.035);for(let i=0;i<4;i++)add(cap(X,y,z,0,.042-i*.017,.155+i*.013,.058+i*.004,.014-i*.017,.12+i*.008,.0085,.006),GS2,.008);
  add(cap(X,y,z,.006,.05,.155,.115,.115,.07,.03,.022),GS2,.016);cut(cap(X,y,z,0,.09,.13,0,.05,.18,.009),GS,.01);
  cut(ell(X,y,z,.06,.02,.15,.032,.02,.036),PIT,.012);add(sph(X,y,z,.059,.021,.1035,.0265),GS,.005);cut(ell(X,y,z,.059,.019,.134,.0225,.0105,.024),PIT,.003);
  add(ell(X,y,z,0,-.022,.19,.034,.02,.024),GS2,.01);cut(ell(X,y,z,.017,-.026,.209,.0095,.0085,.016),PIT,.004);
  cut(ell(X,y,z,0,-.108,.15,.08,.032,.08),PIT,.009);add(cap(X,y,z,0,-.077,.186,.076,-.088,.12,.0125,.011),GS2,.008);
  const jd=Math.min(cap(X,y,z,.09,-.07,.0,.062,-.155,.1,.034,.03),cap(X,y,z,0,-.165,.15,.062,-.155,.1,.03));if(jd<.09){add(jd+n,GS,.014);const l=cap(X,y,z,0,-.14,.17,.066,-.134,.112,.0105);add(l,GS2,.006);let bd=9;for(let i=0;i<3;i++)bd=Math.min(bd,cap(X,y,z,i*.024,-.175,.145-i*.016,i*.03,-.245+i*.022,.165-i*.02,.018,.003));add(bd,GS2,.012);sJ=Math.min(jd,l,bd)}
  // ridged horns, one snapped short; ears like blades
  const br=x>0?1:.62,hp=[[.07,.13,-.01],[.135,.225,-.06],[.2,.31,-.05],[.235,.41,.0],[.215,.49,.06]];let hd=9,ht=0;for(let i=0;i<4*br;i++){const a=hp[i],b=hp[i+1],q=cap(X,y,z,...a,...b,.047-i*.0105,.047-(i+1)*.0105);if(q<hd){hd=q;ht=i}}add(hd+.0035*Math.sin((y+X)*150),GS2,.012);
  const eu=(X-.11)*.86+(y-.02)*.5,ev=-(X-.11)*.5+(y-.02)*.86;if(eu>-.03&&eu<.2)add(Math.max(Math.abs(z+.05+eu*.35)-.013,Math.abs(ev)-.045*(1-eu/.19))*.8,GS,.012)};
""")
r("if(hide.y>0.){float ck=zq.g;b*=(.45+.95*zq.a)*(.6+.75*zq.r);b=mix(b,vec3(.012,.011,.014),ck*.85);b=mix(b,vec3(.05,.075,.035),smoothstep(.55,.8,lo)*.55*(1.-hr));","if(hide.y>0.){vec4 z2=vec4(zf.r,zf.g,zf.b,lo);float ck=smoothstep(.8,1.,zq.g)*.6;b*=(.5+.85*z2.a)*(.55+.8*zq.r)*(.8+.4*z2.r);b=mix(b,vec3(.014,.012,.014),ck*.7);b=mix(b,vec3(.17,.17,.14)*(.6+zq.r),smoothstep(.62,.7,zq.a)*smoothstep(.45,.6,lo)*.55);b=mix(b,vec3(.05,.07,.032),smoothstep(.55,.8,lo)*.5*(1.-hr));b*=mix(1.,.62,smoothstep(.0,.5,-vON.y));")
r("hide.y*(.006*zq.r-.007*zq.g)","hide.y*(.0062*zq.r-.003*smoothstep(.8,1.,zq.g))")
# the wings: thinner skin, bones that stand out, holes worn through
r("Math.abs(z+.04)-.026,y-top,low-y,.02-x,x-1.62)*.8,mixc(col('#4a3d42'),GS,.35+.3*vn(x*12+50,y*12+50)),.01);","Math.abs(z+.04+.012*Math.sin(x*16+y*5))-.0165,y-top,low-y+.05*Math.pow(vn(x*17+30,y*5+9),2),.02-x,x-1.62)*.8,mixc(col('#3b3036'),GS,.3+.3*vn(x*12+50,y*12+50)),.008);for(const[a,b,c]of[[1.12,.08,.055],[.72,-.2,.04],[1.33,.2,.032],[.42,.05,.03]])cut(Math.max(hy2((x-a)*1.4,y-b)-c*(1+.35*Math.sin(Math.atan2(y-b,x-a)*5)),Math.abs(z)-.1),GS2,.006);")
r("ggL=(x,y,z)=>","ggT=both(B=>{const R=B.R;for(const s of[-1,1]){for(let i=0;i<5;i++){const a=.066-i*.014,z=.142+i*.012,big=i===1;B.tube([[s*a,-.086,z],[s*a*1.02,-.1-(big?.012:0),z+.008],[s*a*.98,-.108-(big?.03:0),z+.004]],big?.0088:.0056,.0008,TOOTH,0,TOOTH2)}for(let i=0;i<4;i++){const a=.058-i*.015,z=.128+i*.014,big=i===0;B.tube([[s*a,-.136,z],[s*a*1.06,-.118+(big?.012:0),z+.008],[s*a*1.04,-.112+(big?.04:0),z+.002]],big?.01:.0055,.0008,TOOTH,-1,TOOTH2)}}}),ggL=(x,y,z)=>")
r("head:await lod(ggH,[-.34,-.22,-.22],[.34,.54,.36],.0135)","head:await lod(ggH,[-.34,-.27,-.22],[.34,.54,.3],.0125,0,ggT)")
r("const gargG={","ggH.fine=.76;ggB.fine=ggU.fine=ggL.fine=.8;ggW.fine=.8;const gargG={")
# ---- the wraith: a skull a long way back in a dark hood, a jaw that hangs too low, a shroud in ribbons
r("cut(ell(X,y,z,0,.01,.1,.142,.19,.12),col('#0b1a1c',0,0,0,1),.012);headBase(x*1.06,y*1.06-.005,z*1.06+.012,0,WRB);","cut(ell(X,y,z,0,-.01,.09,.15,.215,.17),col('#050b0c',0,0,0,1),.012);{const Y=y<-.06?-.06+(y+.06)*.68:y;skullBase(x*1.12,Y*1.04,z*1.06+.028,0,WRB)}")
r("wrB=(x,y,z)=>{const a=Math.atan2(x,z)","wrB=(x,y,z)=>{const a=Math.atan2(x,z),open_=Math.max(0,1-Math.abs(x+.02*Math.sin(y*14))/(.045+.1*clamp(1.45-y,0,1)))*(z>0?1:0)")
r("hem-y,y-1.56)*.7,mixc(SHR,SHR2,sst(.9,.2,y)),.01);","hem-y+.22*Math.max(0,Math.sin(a*13+Math.sin(y*5)))*sst(1.,.3,y),y-1.56,open_*.12-.01)*.7,mixc(SHR,SHR2,sst(1.2,.25,y)),.01);ribs(x,y,z,1.38,6,.13,.1,BONE);add(cap(x,y,z,0,.8,-.04,0,1.5,-.05,.03),BONE,.01);add(cap(x,y,z,0,1.12,.1,0,1.4,.095,.014),BONE,.01);")
r("for(let i=0;i<5;i++)add(cap(x,y,z,0,1.3-i*.1,.05,(i%2?1:-1)*.12,1.27-i*.1,.09,.016,.01),BONE,.01)};\nconst WRB","};\nconst WRB")
r("const wraithG={","wrH.fine=.76;wrB.fine=.8;const shred=(n,y0,y1)=>B=>{const R=B.R;if(B.lv)return;for(let i=0;i<n;i++){const a=R()*6.283,y=y0+R()*(y1-y0),r=.2+.1*(1.4-y),l=.16+R()*.3,j=(R()-.5)*.1,x=Math.sin(a)*r,z=Math.cos(a)*r*.85;B.tube([[x,y,z],[x*1.05+j*.3,y-l*.4,z*1.05],[x*1.08+j,y-l,z*1.1]],.0075,.001,SHR2,.6+R()*.4)}};\nconst wraithG={")
r("head:await lod(wrH,[-.3,-.36,-.32],[.3,.36,.24],.0135)","head:await lod(wrH,[-.3,-.42,-.32],[.3,.36,.24],.0125,0,B=>{const l=B.lump;B.lump=(x,y,z,...a)=>l(x*.9,y<-.06?-.06+(y+.06)/.68:y,z*.945-.026,...a);const t=B.tube;B.tube=()=>{};bite(9,WRB)(B);B.lump=l;B.tube=t})")
r("body:await lod(wrB,[-.5,.05,-.42],[.5,1.68,.42],.022,hang)","body:await lod(wrB,[-.5,.05,-.42],[.5,1.68,.42],.022,hang,shred(70,.35,1.2))")
r("eyeW=eyePair(.059,.021,.108,.034,1)","eyeW=eyePair(.059,.021,.1055,.0265,1),eyeG=eyePair(.053,.02,.066,.011,1),eyeGM=basic(0x8ffff0,7)")
r("z.eye=addM(hd?houndEyeB:eyeB,hd?houndEyeM:eyeM,z.head,false);","z.eg=type==='wraith'?eyeG:null;z.eye=addM(z.eg||(hd?houndEyeB:eyeB),z.eg?eyeGM:hd?houndEyeM:eyeM,z.head,false);")
r("if(!z.dog)z.eye.geometry=S.hor?eyeH:eyeB;","if(!z.dog)z.eye.geometry=z.eg||(S.hor?eyeH:eyeB);")
# ---- the bloated: skin stretched till it shines, boils, a seam sewn up and split again, a head as swollen as the rest
span("const SICK=col(","const bloatG=","""const SICK=col('#7d7a58',0,1),SICK2=col('#a39a4c',0,1,.5),SICK3=col('#6b4a4c',0,1,.2);
const bloatB=(x,y,z)=>{const X=Math.abs(x),n=.012*(vn(x*14+40,y*14+z*9+60)-.5),c=mixc(SICK,SICK3,sst(.52,.8,vn(x*6+40,y*6+z*5+30)));add(ell(X,y,z,0,1.02,.05,.36,.4,.33)+n,c);add(ell(X,y,z,.13,1.36,.1,.13,.11,.11)+n,c,.06);add(ell(X,y,z,0,1.38,-.02,.24,.17,.17)+n,c,.09);shoulders(x,y,z,c,.11);add(cap(x,y,z,0,1.45,-.03,0,1.72,-.02,.1,.092),c,.04);
  for(let i=0;i<3;i++)cut(cap(X,y,z,.0,1.24-i*.17,.385-Math.abs(i-1)*.02,.33,1.27-i*.17,.12,.007,.004),SICK3,.022);
  for(let i=0;i<17;i++){const a=i*2.4,h=.76+i*.036,q=Math.sqrt(Math.max(.05,1-((h-1.02)/.4)**2)),R=.024+.012*(i%4),p=sph(x,y,z,Math.sin(a)*.36*q,h,.05+Math.cos(a)*.33*q,R);if(p<.06){add(p,mixc(c,RAW,.4),.022);add(sph(x,y,z,Math.sin(a)*(.36*q+R*.62),h+.004,.05+Math.cos(a)*(.33*q+R*.62),R*.5),SICK2,.006)}}
  cut(cap(x,y,z,.03,1.26,.37,-.05,.84,.41,.05,.032),GORE,.014);add(cap(x,y,z,.08,1.26,.36,.01,.86,.4,.012),RAW,.012);add(cap(x,y,z,-.03,1.27,.37,-.1,.85,.4,.012),RAW,.012);guts(x,y,z,[[.03,1.2,.33],[-.03,1.13,.37],[.035,1.07,.38],[-.04,1,.39],[.02,.94,.4],[-.06,.88,.4],[-.01,.8,.42],[-.06,.72,.42],[-.03,.62,.44]],.024);if(y<.95)robe(x,y,z,CL[2],{w:.8,r:.25,f:.1,s:5,hem:.4});belt(x,y,z,.78,.29,ROPE,.026)};
const bloatH=(x,y,z)=>{headBase(x,y,z,0,SICK);const X=Math.abs(x),n=.006*(vn(x*24+40,y*24+z*15+60)-.5);add(ell(x,y,z,.085,-.04,.075,.062,.06,.062)+n,SICK,.03);add(ell(X,y,z,0,-.24,.0,.135,.075,.12)+n,SICK,.04);add(ell(X,y,z,0,-.21,.075,.09,.05,.06)+n,SICK,.03);add(ell(x,y,z,-.1,.1,.03,.075,.09,.1)+n,SICK,.03);for(const[a,b,c,q]of[[-.1,.15,.1,.022],[.095,-.02,.13,.018],[.05,.17,.1,.014],[-.05,-.22,.12,.02],[-.14,.06,.09,.016]]){const p=sph(x,y,z,a,b,c,q);if(p<.05){add(p,RAW,.012);add(sph(x,y,z,a*1.04,b*1.04,c+q*.6,q*.5),SICK2,.004)}}cut(ell(X,y,z,0,-.126,.146,.053,.033,.07),PIT,.006)};
const bloatU=(x,y,z)=>{const n=.008*(vn(x*24+40,y*24+z*15+60)-.5);add(cap(x,y,z,0,0,0,0,-.35,0,.085,.05)+n,SICK);add(ell(x,y,z,.015,-.13,-.015,.082,.12,.08)+n,SICK,.03);for(const[a,b,c]of[[.07,-.06,.04],[-.05,-.16,.06],[.06,-.24,-.03]]){add(sph(x,y,z,a,b,c,.026),RAW,.016);add(sph(x,y,z,a*1.2,b,c*1.2,.013),SICK2,.004)}};
bloatB.fine=.8;bloatH.fine=.74;
const seam=B=>{const R=B.R;for(let i=0;i<7;i++){const t=i/6,y=1.24-t*.38,x=.025-t*.07,z=.383+t*.028,e=(R()-.5)*.02;if(i===2||i===4){B.tube([[x+.05,y+e,z-.004],[x+.07,y-.02,z+.02],[x+.06,y-.06,z+.024]],.0032,.0014,HEM)}else B.tube([[x-.06,y-e,z-.012],[x-.03,y,z+.024],[x+.03,y+e,z+.024],[x+.06,y+e,z-.012]],.0035,.0035,HEM)}for(let i=0;i<26;i++){const a=(R()-.5)*3,h=.8+R()*.5,q=Math.sqrt(Math.max(.05,1-((h-1.02)/.41)**2)),p=[];let A=a,H=h;for(let j=0;j<4;j++){const k=Math.sqrt(Math.max(.05,1-((H-1.02)/.41)**2));p.push([Math.sin(A)*.362*k,H,.05+Math.cos(A)*.332*k]);A+=(R()-.5)*.2;H-=.03+R()*.03}B.tube(p,.0032,.0008,col('#2f2a45',0,1,.2))}};
""")
r("const bloatG={...zGeo[2],body:await lod(bloatB,[-.46,.05,-.44],[.46,1.78,.47],.0215,hang)};","const bloatG={...zGeo[2],up:await lod(bloatU,[-.16,-.44,-.16],[.16,.13,.16],.0135),head:await lod(bloatH,[-.27,-.36,-.3],[.27,.36,.27],.0118,0,both(bite(4),locks(22,col('#3b3324'),{l:.16,e:.3,h:.6}))),body:await lod(bloatB,[-.46,.05,-.44],[.46,1.78,.5],.0215,hang,seam)};")
r("m.color.setRGB(1.5,1.62,1.85);","m.color.setRGB(1.12,1.18,1.32);")
r("m.opacity=.8;m.emissive.setHex(0x1c8f86);m.emissiveIntensity=.3;","m.opacity=.88;m.emissive.setHex(0x1c8f86);m.emissiveIntensity=.17;")
# ---- Winterhold's dead: beards and pelts of real hair, rime in it, ice with edges
FZ="Math.abs(ny)<2&&"
r("const HB2=[[-.4,-.52,-.3],[.4,.46,.3]]","""const pelt=(lo,hi)=>(x,y,z,nx,ny,q)=>q>lo&&q<hi,down=(x,y,z,nx,ny,nz)=>[nx*.35,-1,nz*.35];
const mane=(n,w,len,lo,hi,o={})=>B=>B.hair(n,w,(x,y,z,nx,ny,q)=>q>lo&&q<hi&&(!o.y||y>o.y[0]&&y<o.y[1])?len:0,o.way||down,o.shade||1,o.bend??.3);
// ice that has grown on something: thin clear spikes, set at odd angles
const rime=(n,at,k=ICE)=>B=>{if(B.lv===2)return;const R=B.R;for(let i=0;i<(B.lv?n*.5:n);i++){const[x,y,z,dx,dy,dz,l,r]=at(R,i);B.tube([[x,y,z],[x+dx*l*.5+(R()-.5)*.008,y+dy*l*.5,z+dz*l*.5],[x+dx*l,y+dy*l,z+dz*l]],r*(.7+R()*.6),.0008,k,0,mixc(k,ICED,.35))}};
const drip=rime(14,R=>{const a=(R()-.5)*2;return[a*.05,-.215-R()*.01,.15-a*a*.04,0,-1,.08,.03+R()*.07,.005]});
for(const f of[dgH,dgK,rmH_(),seer,kgH])f.fine=.8;for(const f of[dgA,dgB,kgB])f.fine=.86;
const HB2=[[-.4,-.52,-.3],[.4,.46,.3]]""")
s=s.replace("rmH_(),","",1)
r("const ICE=col('#a9dcf2',.1),ICED=col('#4f8db5',.15)","const ICE=col('#7db4d0',.1),ICED=col('#2f6488',.15)")
# the bearded one: his hair is hair
r("const dgK=(x,y,z)=>{headBase(x,y,z,0,DEADB);const f=fuzz(x,y,z)*.5;add(Math.max(ell(x,y,z,0,.08,-.055,.168,.16,.18)+f,z-.1),HAIR,.015);","const dgK=(x,y,z)=>{headBase(x,y,z,0,DEADB);const f=fuzz(x,y,z)*.35;add(Math.max(ell(x,y,z,0,.088,-.05,.147,.156,.176)+f,z-.075-.03*Math.sin(x*40)),HAIR,.008);")
r("add(cap(x,y,z,s*.13,.02,-.06,s*.17,-.3,-.05,.045,.012)+f,HAIR,.02);add(chain(x,y,z,[[0,-.14,.115],[0,-.28,.145],[0,-.44,.13]],.085,.012)+f,HAIR,.03);","add(cap(x,y,z,s*.13,.02,-.07,s*.155,-.24,-.06,.026,.01)+f,HAIR,.02);{const bd=chain(x,y,z,[[0,-.225,.118],[0,-.3,.135],[0,-.41,.125]],.05,.01)+f;add(bd,HAIR,.02);sJ=Math.min(sJ,bd)}")
r("add(cap(x,y,z,s*.055,-.09,.15,s*.11,-.2,.15,.022,.008)+f,HAIR,.015)};","{add(cap(x,y,z,s*.02,-.079,.164,s*.062,-.098,.135,.0085,.006)+f*.4,HAIR,.006);const q=cap(x,y,z,s*.06,-.17,.112,s*.095,-.07,.04,.013,.012)+f*.6;add(q,HAIR,.012);sJ=Math.min(sJ,q)}};")
r("head:await lod(dgK,[-.27,-.56,-.3],[.27,.36,.27],.0125)","head:await lod(dgK,[-.27,-.56,-.3],[.27,.36,.27],.0125,0,both(bite(6),mane(900,.0026,.13,.8,1.02,{way:(x,y,z,nx,ny,nz)=>y>0?[nx*.4,-.6,-.7+nz*.2]:[nx*.25,-1,nz*.3],bend:.22}),drip))")
r("const wGeo=[{body:await lod(dgA,[-.46,.05,-.44],[.46,1.78,.46],.0215,hang),head:await lod(dgH,...HB2,.0135)","const wGeo=[{body:await lod(dgA,[-.46,.05,-.44],[.46,1.78,.46],.0215,hang,mane(1500,.0055,.1,1.2,1.75,{y:[1.28,1.7]})),head:await lod(dgH,...HB2,.0135,0,both(bite(7),drip,rime(9,(R,i)=>{const a=(i-4)*.13;return[Math.sin(a)*.19,.05,Math.cos(a)*.19-.025,0,-1,0,.02+R()*.045,.005]})))")
r("{body:await lod(dgB,[-.46,.05,-.44],[.46,1.78,.46],.0215,hang)","{body:await lod(dgB,[-.46,.05,-.44],[.46,1.78,.46],.0215,hang,mane(900,.0055,.085,1.2,1.75,{y:[1.42,1.72]}))")
r("dUp=await lod(dgU,[-.19,-.44,-.19],[.19,.16,.19],.0145)","dUp=await lod(dgU,[-.19,-.44,-.19],[.19,.16,.19],.0145,0,mane(420,.005,.075,1.2,1.75,{y:[-.16,.16]}))")
# a helm that has been hit, riveted, with a ridge
r("add(Math.max(ell(x,y,z,0,.055,-.025,.175,.2,.2),.045-y),STEEL,.008);","add(Math.max(ell(x,y,z,0,.055,-.025,.168,.195,.196),.045-y),STEEL,.006);add(Math.max(Math.abs(x)-.013,Math.abs(ell(x,y,z,0,.055,-.025,.168,.195,.196))-.012,.05-y),RUST,.006);cut(cap(x,y,z,.1,.2,.09,.15,.12,.04,.012,.006),STEEL,.012);cut(ell(x,y,z,-.12,.19,.06,.045,.05,.05),STEEL,.02);if(y<.1&&y>.03){const a=Math.round(Math.atan2(x,z+.025)/.42)*.42;add(sph(x,y,z,Math.sin(a)*.18,.062,Math.cos(a)*.2-.025,.0085),STEEL,.002)};")
r("[.32,.38,.06]],.045,.008),BONE,.012);for(let i=-2","[.32,.38,.06]],.045,.008)+.0028*Math.sin((X+y)*170),BONE,.012);for(let i=-2")
# the rimebound: split skin around ice that is still growing
r("const rmH=(x,y,z)=>{headBase(x,y,z,1,DEADB);add(Math.max(ell(x,y,z,.05,.05,-.03,.18,.2,.19),-(x+.03),Math.abs(x*.6+y*.7)-.17),ICE,.012);","const rmH=(x,y,z)=>{headBase(x,y,z,1,DEADB);{let q=-9;const u=x-.075,v=y-.13,w=z+.03;for(const[a,b,c,d]of[[.8,.5,.33,.092],[.2,.9,.38,.1],[-.55,.8,.2,.085],[.75,-.45,.48,.09],[.3,.35,-.89,.13],[.95,.1,-.3,.095],[.1,.3,.95,.12],[-.8,-.3,.5,.07],[.1,-.98,.1,.115]])q=Math.max(q,u*a+v*b+w*c-d);cut(q-.008,RAW,.012);add(q,mixc(ICED,ICE,sst(.0,.3,y)),.003)}")
r("head:await lod(rmH,...HB2,.0135)}","head:await lod(rmH,...HB2,.0135,0,both(bite(8),drip,rime(16,R=>{const a=R()*2-.2,e=R();return[.08+Math.sin(a)*.08,.13+e*.09,Math.cos(a)*.1-.03,Math.sin(a)*.8,.5+e*.6,Math.cos(a)*.7,.04+R()*.09,.009]})))}")
r("const rimeG={","rmH.fine=.76;rmB.fine=.78;const rimeG={")
r("body:await lod(rmB,[-.6,.05,-.5],[.6,2.04,.52],.0215,hang)","body:await lod(rmB,[-.6,.05,-.5],[.6,2.04,.52],.0215,hang,rime(60,R=>{const a=R()*6.283,h=.85+R()*.6,q=.27+.04*R();return[Math.sin(a)*q,h,Math.cos(a)*q*.9,Math.sin(a),(R()-.35),Math.cos(a),.05+R()*.13,.013]}))")
# the seer: a real stag's skull, cracked, moss and thongs hung in the antlers
r("const seer=(x,y,z)=>{const X=Math.abs(x);add(ell(X,y,z,0,.06,-.02,.13,.14,.17),BONE);add(cap(X,y,z,0,0,.08,0,-.13,.31,.085,.045),BONE,.05);cut(ell(X,y,z,.07,.03,.12,.04,.036,.06),PIT,.012);cut(ell(X,y,z,.02,-.13,.34,.016,.03,.04),PIT,.01);","const seer=(x,y,z)=>{const X=Math.abs(x),n=.005*(vn(x*30+40,y*30+z*24+60)-.5);add(ell(X,y,z,0,.055,-.03,.112,.115,.15)+n,BONE);add(cap(X,y,z,0,.02,.07,0,-.1,.31,.066,.03)+n,BONE,.04);add(cap(X,y,z,.045,-.02,.1,.03,-.12,.27,.028,.018)+n,BONE,.02);add(cap(X,y,z,.03,.07,.1,.098,.052,.075,.022,.016),BONE,.014);add(cap(X,y,z,.096,.0,.085,.112,.01,-.03,.013,.01),BONE,.012);cut(ell(X,y,z,.072,.022,.125,.03,.027,.05),PIT,.008);add(sph(X,y,z,.059,.02,.0945,.022),RAW,.004);cut(cap(X,y,z,.0,-.06,.29,.004,-.11,.36,.012,.018),PIT,.005);cut(ell(X,y,z,.04,-.045,.19,.008,.012,.035),PIT,.006);cut(cap(x,y,z,.01,.15,.05,.03,.06,.13,.0035),PIT,.003);cut(cap(x,y,z,.03,.06,.13,.005,.0,.17,.003),PIT,.003);")
r("add(chain(X,y,z,[[.07,.15,-.03],[.16,.3,-.1],[.27,.42,-.1],[.33,.6,-.02]],.032,.01),BONE,.02);","add(chain(X,y,z,[[.07,.15,-.03],[.16,.3,-.1],[.27,.42,-.1],[.33,.6,-.02]],.032,.01)+.004*(vn(x*60+40,y*22+z*30+60)-.5)*2,mixc(BONE,HEM,.35),.02);")
r("const seerG={...zGeo[1],head:await lod(seer,[-.46,-.36,-.24],[.46,.66,.42],.0135)};","const seerG={...zGeo[1],head:await lod(seer,[-.46,-.36,-.24],[.46,.66,.42],.0135,0,B=>{const R=B.R;if(B.lv===2)return;for(const s of[-1,1])for(let i=0;i<6;i++){const z=.16+i*.02;B.lump(s*(.034-i*.001),-.105-i*.011,z,.006,.0085,.0085,mixc(TOOTH,TOOTH2,.6))}for(let i=0;i<18;i++){const s=R()<.5?-1:1,t=R(),x=s*(.13+t*.17),y=.26+t*.22,z=-.1,l=.08+R()*.22,j=(R()-.5)*.05;B.tube([[x,y,z],[x+j*.4,y-l*.5,z+.01],[x+j,y-l,z]],.0045,.001,mixc(HEM,CL[2],R()),0);if(R()<.45)B.lump(x+j,y-l,z,.008,.014,.007,R()<.5?BONE:ICED)}})};")
# the Winter King
r("add(cap(x,y,z,s*.14,.05,-.06,s*.2,-.32,-.09,.04,.015)+fuzz(x,y,z)*.4,HAIR,.02)};","add(cap(x,y,z,s*.13,.05,-.07,s*.17,-.3,-.09,.026,.01)+fuzz(x,y,z)*.3,HAIR,.02)};")
r("body:await lod(kgB,[-.62,-.02,-.72],[.62,1.88,.62],.0245,hang),head:await lod(kgH,[-.27,-.64,-.3],[.27,.78,.27],.0135)","body:await lod(kgB,[-.62,-.02,-.72],[.62,1.88,.62],.0245,hang,mane(4200,.0055,.13,.74,.88,{y:[1.2,1.75]})),head:await lod(kgH,[-.27,-.64,-.3],[.27,.78,.27],.0135,0,both(bite(3,BONE),mane(420,.0028,.2,.82,1.02,{y:[-.4,.12],bend:.12}),rime(26,(R,i)=>{const a=R()*6.283;return[Math.sin(a)*.182,.115+R()*.03,Math.cos(a)*.182-.025,Math.sin(a)*.5,1,Math.cos(a)*.5,.03+R()*.08,.008]})))")
# how near counts as near depends on how large it is: a boss at seven metres fills the view of a man at three
r("cd=z.pos.distanceTo(cam.position),l=cd<Q.lod","cd=z.pos.distanceTo(cam.position)/Math.max(1,z.scale),l=cd<Q.lod")
r("const abbotG={","abH.far=2.4;abH.fine=.74;abB.fine=.8;const abbotG={")
# ---- the Bellfounder wears the first bell he spoiled, cracked, green, with the heat still in it
r("const kingG={body:","""const BRZ=col('#8a6a34',.85),VERD=col('#4f7a68',.15),HOT=col('#ff7a22',0,0,1);
const fbH=(x,y,z)=>{skullBase(x,y,z,1);const h=clamp((y-.075)/.4,0,1),a=Math.atan2(x,z+.03),w=.105+.11*Math.pow(1-h,2.4)+.052*Math.sqrt(1-h*h*.96),rr=hy2(x,z+.03),v=sst(.42,.7,vn(x*13+40,y*11+z*10+60));let d=Math.max(Math.abs(rr-w)-.0095,.072+.035*Math.max(0,Math.cos(a))*0-y,y-.46)*.8;d=Math.min(d,Math.max(rr-.13,Math.abs(y-.455)-.012)*.8);for(const b of[.1,.135,.3,.33])d=Math.min(d,Math.max(Math.abs(rr-w-.006)-.008,Math.abs(y-b)-.0065)*.8);
  d=Math.max(d,-(Math.abs(a-.5-.09*Math.sin(y*31)-.05*Math.sin(y*83))*rr-.013*(1-h*.7)),-(hy2(a*.19+.16,y-.075)-.045));const cr=Math.abs(a-.5-.09*Math.sin(y*31)-.05*Math.sin(y*83))*rr;add(d,cr<.03&&y<.4?mixc(HOT,BRZ,sst(.017,.03,cr)):mixc(BRZ,VERD,v*.85),.005);
  for(const s of[-1,1])add(chain(x,y,z,[[s*.02,.46,-.03],[s*.075,.5,-.03],[s*.07,.57,-.03],[0,.6,-.03]],.017,.017),mixc(BRZ,VERD,v),.01);add(cap(x,y,z,0,.45,-.03,0,.6,-.03,.018,.016),BRZ,.008)};
fbH.far=2.4;fbH.fine=.74;
const founderG={...abbotG,head:await lod(fbH,[-.29,-.36,-.32],[.29,.66,.3],.0135,0,both(bite(11,TOOTH2),locks(60,col('#1d1613'),{l:.26,e:-.25,h:.3,a:[1.4,4.9],r:.45}),B=>{const R=B.R;if(B.lv===2)return;for(let i=0;i<14;i++){const a=i/14*6.283,r=.216;B.lump(Math.sin(a)*r,.117,Math.cos(a)*r-.03,.0085,.0085,.0085,BRZ)}for(const s of[-1,1])for(let i=0;i<7;i++){B.lump(s*(.142-i*.001),.05-i*.042,.02+i*.013,i%2?.0045:.011,.019,i%2?.011:.0045,IRON||BRZ,0)}}))};
const kingG={body:""")
r("BIG[type]?abbotG:","type==='boss'&&mapId===2?founderG:BIG[type]?abbotG:")
s=s.replace("IRON||BRZ,0)","BRZ,0)")
r("z.m.color.setRGB(1.5,.62,.45);","z.m.color.setRGB(...mapId===2?[.95,.74,.58]:[1.5,.62,.45]);")
# ---- the seer's neck and the King's sword
r("cap(x,y,z,0,-.1,-.05,0,-.32,-.05,.07,.07),HEM,.04);","cap(x,y,z,0,-.06,-.06,0,-.32,-.05,.05,.056)+.004*Math.sin(y*150),RAW,.02);for(const s of[-1,1])add(cap(x,y,z,s*.055,-.04,-.02,s*.03,-.32,.0,.014,.015),GUT,.01);for(let i=0;i<4;i++)add(cap(x,y,z,0,-.1-i*.055,-.11,0,-.115-i*.055,-.145,.014,.007),BONE,.008);")
r("[box,'#5d7186',0,-.42,.16,0,0,0,.42,.08,.09],","[o,'#5d7186',0,-.42,.16,0,0,0,.3,.05,.06],[o,'#8fb4cc',.24,-.42,.2,0,.6,0,.09,.035,.045],[o,'#8fb4cc',-.24,-.42,.2,0,-.6,0,.09,.035,.045],[o,'#bfe9ff',0,-.42,.17,0,0,0,.075,.075,.075],[o,'#a5d8f2',.1,-.42,.55,0,.35,0,.05,.018,.2],[o,'#a5d8f2',-.1,-.42,.75,0,-.35,0,.045,.018,.18],[o,'#a5d8f2',.08,-.42,1.05,0,.35,0,.04,.016,.16],")
# ---- the devil: finer hide, real fangs, veins that carry the fire, spines and scars
r("const g=sculptG(fn,lo,hi,st*q);","const g=sculptG(fn,lo,hi,st*q*.8);")
r("while(!r.done);return r.value};","while(!r.done);return trim?dress(r.value,trim,isTouch?1:0):r.value};")
r("cv=function*(fn,lo,hi,st){","cv=function*(fn,lo,hi,st,trim){")
r("for(let i=0;i<8;i++){const Z=1-i*.105,w=.055+i*.021,l=i===1?.42:i===3?.27:.17;add(cap(X,y,z,w,-.13,Z,w*1.05,-.13-l,Z+.03,.034,.004),DB,.012)}","for(let i=0;i<8;i++){const Z=1-i*.105,w=.055+i*.021;add(sph(X,y,z,w,-.115,Z,.045),DG,.03)}for(let i=0;i<6;i++)add(cap(X,y,z,.02,.27-i*.045,.52+i*.075,.15-i*.006,.19-i*.04,.46+i*.08,.02,.012),mixc(DB,DD,.35),.03);cut(cap(X,y,z,.1,.62,.3,.2,.5,.42,.016),DK,.02);cut(cap(x,y,z,.05,.75,.12,.12,.3,.55,.012),DK,.015);cut(cap(x,y,z,-.3,.6,.1,-.1,.1,.75,.02,.008),DG,.02);")
r("for(let i=0;i<8;i++){const Z=.9-i*.1,w=.05+i*.026;add(cap(X,y,z,w,-.13+i*.012,Z,w,.03+(i===0?.16:i%2*.05),Z+.02,.03,.004),DB,.012)}","for(let i=0;i<8;i++){const Z=.9-i*.1,w=.05+i*.026;add(sph(X,y,z,w,-.13+i*.012,Z,.042),DG,.03)}")
r("const TL=5,dvT=","""const dvTooth=(up)=>B=>{const R=B.R;for(const s of[-1,1])for(let i=0;i<11;i++){const u=i*.72,Z=up?1.01-u*.105:.92-u*.1,w=up?.05+u*.021:.045+u*.026,big=up?(i===1?.42:i===4?.28:0):(i===0?.24:0),l=big||.1+R()*.08,d=up?-1:1,y=up?-.125:-.125+u*.012,x=s*w,j=(R()-.5)*.04,k=mixc(TOOTH,NICO,.1+R()*.5);B.tube([[x,y-d*.02,Z],[x*1.12+j*.4,y+d*l*.4,Z+.035],[x*1.1+j,y+d*l*.78,Z+.03],[x*1.02+j,y+d*l,Z-.005]],big?.036:.026,.002,NICO,0,k)}
  for(let i=0;i<9;i++){const Z=.45+R()*.45,x=(R()-.5)*.2;if(up)B.tube([[x,-.14,Z],[x*1.2,-.26,Z+.02],[x*1.3,-.34-R()*.12,Z]],.006,.002,GUT)}};
const EMB=col('#ff5a18',0,0,1),dvVein=(n,f)=>B=>{const R=B.R,A=B.g.attributes.position.array,N=B.g.attributes.normal.array,m=A.length/3;for(let i=0;i<n;i++){let k=R()*m|0;const p=[];let x=A[k*3],y=A[k*3+1],z=A[k*3+2];if(!f(x,y,z))continue;let dx=R()-.5,dy=-.5-R()*.6,dz=R()-.5;for(let j=0;j<6;j++){let b=1e9,h=k;for(let q=0;q<260;q++){const c=R()*m|0,e=(A[c*3]-x)**2+(A[c*3+1]-y)**2+(A[c*3+2]-z)**2;if(e<b){b=e;h=c}}if(b>.02)break;p.push([A[h*3]+N[h*3]*.004,A[h*3+1]+N[h*3+1]*.004,A[h*3+2]+N[h*3+2]*.004]);x=A[h*3]+dx*.13;y=A[h*3+1]+dy*.13;z=A[h*3+2]+dz*.13}if(p.length>2)B.tube(p,.016,.004,DD,0,DF)}};
// spines through the hide, thick along the back
const dvSpine=(n,f,l,b)=>B=>{const R=B.R,A=B.g.attributes.position.array,N=B.g.attributes.normal.array,m=A.length/3;for(let i=0,k=0;i<n&&k<n*30;k++){const h=R()*m|0,x=A[h*3],y=A[h*3+1],z=A[h*3+2];if(!f(x,y,z))continue;i++;const L=l*(.4+R()*R()*1.2),a=N[h*3],c=N[h*3+1],e=N[h*3+2];B.tube([[x-a*.02,y-c*.02,z-e*.02],[x+a*L*.5,y+c*L*.5+b*L*.2,z+e*L*.5],[x+a*L*.8,y+c*L*.8+b*L*.6,z+e*L*.8]],.022+L*.06,.002,DB2,0,DB)}};
const TL=5,dvT=""")
r("[.62,5.12,.56],.046)","[.62,5.12,.56],.046,dvSpine(70,(x,y,z)=>z<-.04&&y>.4,.12,1))")
r("[2.25,3.95,1.2],.066)","[2.25,3.95,1.2],.066,both(dvVein(120,(x,y,z)=>z>-.2),dvSpine(190,(x,y,z)=>z<-.25&&y>.3||y>2.7&&Math.abs(x)>.7,.2,-.4)))")
r("[1.1,1.35,1.25],.036)","[1.1,1.35,1.25],.036,both(dvTooth(1),dvSpine(60,(x,y,z)=>z<.05&&y>.3,.13,.3)))")
r("[.55,.3,1.15],.034)","[.55,.3,1.15],.034,dvTooth(0))")
r("[.45,.5,.5],.046)","[.45,.5,.5],.046,both(dvVein(46,()=>1),dvSpine(46,(x,y,z)=>z<-.08,.15,-.5)))")
r("[.75,.35,.5],.042)","[.75,.35,.5],.042,both(dvVein(40,(x,y)=>y>-2),dvSpine(40,(x,y,z)=>z<0&&y>-1.7,.13,-.5)))")
r("'#4a1210',{ridge:.09,rings:40,tip:'#8a4038',n:14,m:7}","'#2a0b0a',{ridge:.1,rings:44,tip:'#6a2a24',n:18,m:8}")
r("rmH.fine=.76;rmB.fine=.78;","kgH.far=2.4;rmH.far=dgH.far=dgK.far=2.6;rmH.fine=.76;rmB.fine=.78;")
r("if(W&&dog)m.color.setRGB(.6,.7,.84);","if(W&&dog)m.color.setRGB(.6,.7,.84);else if(dog)m.color.setRGB(.5,.37,.36);")
