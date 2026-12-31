# ---- the wizard's run: long strides, both feet off the floor, heels up, arms driving, the robe caught up out of the way ----
r("function stride(z,dt,lim,bad,extra=0){","""function strideMe(z,dt){
  const go=pace(z,dt,0),v=z.stepV,fz=clamp(z.stepZ*1.6,0,1),run=z.rn=sst(2.3,4.4,v)*(.35+.65*fz),lv=sst(.03,.4,v),D0=clamp(.3+.27*v,.3,.7),D=D0+(.58-D0)*run,c0=D0/clamp(.69-.075*v,.36,.68),cyc=c0+(1+.36*v-c0)*run,duty=clamp(D/cyc,.12,.68);
  const ph=z.ph+=go/cyc*6.2832,u=ph/6.2832,W=Math.sin(ph)*lv+Math.sin(z.t*.8)*.45*(1-lv),sway=.034*(1-run*.45),roll=.045*(1-run*.2)*W,bx=-W*sway,k=z.fx.kn.value,q=z.fx.skz.value,F=[];
  z.lean=(z.lean||0)+((run*fz*(z.act?.08:.15))-(z.lean||0))*Math.min(1,dt*8);const ln=Math.sin(z.lean),HZ=.03+ln*HIPY;
  // lowest as a foot takes the weight, highest between steps
  const bob=-Math.cos((u-duty*.5)*12.5664)*(.012*lv*(1-run)+.052*run);let hip=HIPY-.022+.012*run;
  for(let i=0;i<2;i++){const p=((u+i*.5)%1+1)%1,on=p<duty,f0=D*(.5+.04*run);footAt(p,duty,D,f0,run,false,lv);
    if(!on&&run>0){const s=(p-duty)/(1-duty),h=.7*lv,b=f0-D+rollF(h),e=sst(.1,.94,s),y=ANK+(rollU(h)-ANK)*(1-s)+Math.sin(Math.PI*Math.pow(s,.72))*(.1+.27*fz),a=s<.32?h+(1.45*fz+.3-h)*sst(0,.32,s):(1.45*fz+.3)*(1-sst(.32,.86,s))-.16*sst(.8,1,s);footA[0]+=(b+(f0-b)*e+.07*Math.sin(Math.PI*s)-footA[0])*run;footA[1]+=(y-footA[1])*run;footA[2]+=(a-footA[2])*run}
    const B=footA[0]-footA[3],w0=(i?z.wd2:-z.wd2)*(1-.3*run);pin(z,i,w0+B*z.stepX,B*z.stepZ,on,footA[4]);const lz=pinA[1]+footA[3]*z.stepZ,lx=pinA[0]+footA[3]*z.stepX;F.push([lz,footA[1],footA[2]*Math.max(0,z.stepZ),lx]);if(on)hip=Math.min(hip,footA[1]+Math.sqrt(Math.max(.05,REACHL*REACHL-(Math.abs(lz-HZ)+.0)**2-(lx-w0)**2))-Math.min(0,bob)*.0)}
  z.hd+=(HIPY-hip-bob-z.hd)*Math.min(1,dt*26);const H=HIPY-z.hd,mxs=Math.min(1,dt*30);
  for(let i=0;i<2;i++){const l=z.legs[i],w=i?z.wd2:-z.wd2,hx=bx+w*(1-.25*run)-roll*H,hy=H+roll*w,dy=hy-F[i][1],dz=F[i][0]-HZ,X=(F[i][3]-hx)*Math.max(.2,dy)/(Math.max(.2,dy)+ANK*.8),d=clamp(Math.hypot(dy,dz,X),.17,TH+SH-.002),be=Math.acos(clamp((TH*TH+d*d-SH*SH)/(2*TH*d),-1,1)),kf=Math.PI-Math.acos(clamp((TH*TH+SH*SH-d*d)/(2*TH*SH),-1,1)),rz=Math.asin(clamp(X/(d*Math.max(.2,Math.cos(be))),-.7,.7)),tf=Math.atan2(dz,dy)+Math.atan2(Math.sin(be),Math.cos(be)*Math.cos(rz));
    l.position.set(hx,hy,HZ);l.rotation.set(-tf,0,rz);const a=F[i][2]+tf-kf,ky=hy-TH*Math.cos(tf),k0=HZ+TH*Math.sin(tf)-ln*ky,kz=k0+run*Math.max(0,k0-.08)*1.2,az=(F[i][0]-ln*F[i][1])*(1-.35*run);if(i){k.z=kf;k.w=a;q.z+=(kz-q.z)*mxs;q.w+=(az*.9-q.w)*mxs}else{k.x=kf;k.y=a;q.x+=(kz-q.x)*mxs;q.y+=(az*.9-q.y)*mxs}}
  z.gs=1;z.body.position.x=bx;z.body.position.y=-z.hd;z.body.rotation.z=roll;return{W,F:Math.cos(ph-.3+.5*run)*lv*z.stepZ,run,lv,ph}}
function stride(z,dt,lim,bad,extra=0){
  if(z.type==='you')return strideMe(z,dt);""")
r("p.y+=hem*.3*max(0.,.5-y)+abs(L)*.22*u;}","p.y+=hem*.3*max(0.,.5-y)+abs(L)*.22*u*min(1.,2./(hem+1.));}",2)
r("R_=run*(act?0:1),b=z.ph,","R_=run*(act?0:1),b=z.ph,ln=Math.sin(z.lean||0),")
r("gx:.33+R_*.04,gy:1.04+br+Math.abs(F)*.02,gz:-.3+F*.05*(1-R_)+R_*(.08+F*.2),rx:-.1-R_*(.85-F*.12)","gx:.33+R_*.05,gy:1.04+br+Math.abs(F)*.02*(1-R_)-R_*(.02+F*.05),gz:-.3+F*.05*(1-R_)+R_*(.2+F*.27),rx:-.1-R_*(1.02-F*.2)")
r("lx:-.33+R_*.03,ly:.9+br+R_*(.16+Math.max(0,F)*.16),lz:-.08-F*.14*lv-R_*(.06+F*.27),fx:.12,fy:-1+R_*(.7+F*.3),fz:-.35-R_*.6,nx:1,ny:0,nz:-.1,bx:.03+.1*lv*fw+.2*R_,by:F*(.1+.12*R_)","lx:-.33+R_*(.02+.05*F),ly:.9+br+R_*(.17+F*.13),lz:-.08-F*.14*lv*(1-R_)-R_*(.03+F*.33),fx:.12+.1*R_,fy:-1+R_*(.95+F*.55),fz:-.35-R_*.75,nx:1,ny:0,nz:-.1,bx:.03+.1*lv*fw*(1-.6*run)+.1*R_,by:F*(.1+.24*R_)")
r("k=1-Math.exp(-dt*(S.melee>.3?26:14));for(const a of V3)","k=1-Math.exp(-dt*(S.melee>.3?26:14+16*R_));z.act=act;z.pr=R_;for(const a of V3)")
r("-(Z*cp+Y*sn))};","-(Z*cp+Y*sn)+ln*y)};")
r("z.body.rotation.x=.09*R_;","z.body.rotation.x=z.lean||0;z.body.rotation.y=-F*.13*run;z.fx.hem.value=1+2.1*run;")
r("z.head.rotation.set(w.hx-bx*.7-.09*R_,-w.by*.8-","z.head.rotation.set(w.hx-bx*.7-(z.lean||0)*.85,-w.by*.9+F*.1*run-")
r("p=V(side*.55,-1,-.4);","rn=ME.pr||0,p=V(side*(.55-.2*rn),-1+.35*rn,-.4-.6*rn);")
r("for(const l of z.legs)l.sh.visible=!!S.down;","for(const l of z.legs)l.sh.visible=!!S.down||run>.12;")
r("const n=Math.floor((P.bob||0)/3.1416*1.15);","const n=Math.floor(C3.see&&ME?ME.ph/3.1416+.04:(P.bob||0)/3.1416*1.15);")
r("if(p.y<.8&&hem>0.){float t=clamp((.8-p.y)/.38,0.,1.),u=","if(p.y<.8+.016*max(0.,hem-1.)&&hem>0.){float t=clamp((.8+.016*max(0.,hem-1.)-p.y)/(.38-.07*max(0.,hem-1.)),0.,1.);t=mix(t,t*(2.-t),clamp(hem-1.,0.,1.));float u=",2)
r("add(cap(x,y,z,0,.04,0,0,-.27,.01,.085,.06),TR)","add(cap(x,y,z,0,.04,0,0,-.27,-.02,.05,.034),TR)")
r("add(cap(x,y,z,0,-.27,.012,0,-.5,-.01,.056,.046),LE,.02)","add(cap(x,y,z,0,-.3,-.016,0,-.5,-.01,.036,.046),LE,.02)")
