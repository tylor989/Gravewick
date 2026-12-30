# ---- UP CLOSE: walls and floors keep their grain at arm's length, door sides are laid in blocks, finer timber, real skulls ----
# fine grit that fades in within a few metres, where the big textures run out of detail
r("roughnessFactor=mix(roughnessFactor,.045,pud);')","roughnessFactor=mix(roughnessFactor,.045,pud);\\n{float nd=1.-smoothstep(1.2,6.5,length(vViewPosition));if(nd>0.){vec4 ga=texture2D(dt,vUv*3.1),gb=texture2D(dt,vUv*9.7+.37);gH=(ga.r*.6+gb.g*.4)*nd*(1.-pud);diffuseColor.rgb*=1.+nd*(1.-pud)*((ga.r-.42)*.75+(gb.g-.5)*.85);roughnessFactor=clamp(roughnessFactor+(ga.g-.5)*.3*nd,.05,1.);}}')")
r("uniform sampler2D dt;float pud;')","uniform sampler2D dt;float pud,gH=0.;')")
r("normal=normalize(mix(normal,normalize(vNormal),pud*.95));');","normal=normalize(mix(normal,normalize(vNormal),pud*.95));\\nif(gH>0.){vec3 px=dFdx(-vViewPosition),py=dFdy(-vViewPosition),gu=cross(py,normal),gv=cross(normal,px);float de=dot(px,gu);vec3 gd=sign(de)*(dFdx(gH)*gu+dFdy(gH)*gv);normal=normalize(abs(de)*normal-gd*.022);}');")
# dressed blocks with dark joints on the sides of the Abbey's doorways
r("""#ifndef ZED
diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);""","""#ifndef ZED
diffuseColor.rgb*=mix(1.,.12+1.05*dq.r,dp.w);
#ifdef COURSE
{float cy=vOP.y/.66,rw=floor(cy),cx=(abs(vON.x)>.5?vOP.z:vOP.x)/1.24+.5*mod(rw,2.)+.25,cl=floor(cx),jy=min(fract(cy),1.-fract(cy))*.66,jx=min(fract(cx),1.-fract(cx))*1.24,wb=(dq.g-.5)*.007,j=smoothstep(.006,.022,min(jy,jx)+wb),hs=fract(sin(dot(vec2(rw,cl),vec2(12.99,78.2)))*43758.5);diffuseColor.rgb*=mix(.2,1.,j)*(.74+.42*hs)*mix(1.12,1.,smoothstep(.03,.11,min(jy,jx)));}
#endif""")
r("  addM(bake(fr),mat);}","  addM(bake(fr),stuff({def:'COURSE'}));}")
# timber: straighter, finer grain
r("const w=fbm(u*3,v*2,2,2)*3,g=.5+.5*Math.sin((u*9+w)*6.28*1)","const w=fbm(u*3,v*2,2,2)*1.15,g=.5+.5*Math.sin((u*17+w*2)*6.28)")
# the crypt's skulls: sockets, a nose, cheekbones and teeth
r("for(const e of[-1,1])o.push([ball,'#15100f',cx-dx*q*.88+(dz?e*.055:0),y+q*1.05,cz-dz*q*.88+(dx?e*.055:0),0,0,0,.036])","{const f=(a,b,h)=>[cx-dx*q*b+(dz?a*q:0),y+q*h,cz-dz*q*b+(dx?a*q:0)],ry=dx?Math.PI/2:0,bn='#c4b797';for(const e of[-1,1])o.push([lowB,'#0c0808',...f(e*.4,.83,1.02),0,ry,0,q*.27,q*.25,q*.2],[lowB,bn,...f(e*.55,.68,.62),0,ry,0,q*.24,q*.17,q*.26]);o.push([lowB,'#0c0808',...f(0,.98,.66),0,ry,0,q*.1,q*.16,q*.1],[box,bn,...f(0,.76,.3),0,ry,0,q*.86,q*.42,q*.5],[box,'#1a120f',...f(0,1.0,.3),0,ry,0,q*.74,q*.05,q*.06]);for(let k=-2;k<3;k++)o.push([box,'#e2d9bd',...f(k*.15,1.01,.31),0,ry,0,q*.12,q*.25,q*.05])}")
r("const seg=isTouch?8:14,","const lowB=new T.IcosahedronGeometry(1,1),seg=isTouch?8:14,")
# the foundry's iron door sides: straps, a kick plate and rows of rivets
r("0,r,0,.3,4.4,2.3]);o.push([box,'#3a3029',x,d.b0+4.5","0,r,0,.3,4.4,2.3]);for(const a of[-1,1]){const at_=(e,h,w)=>[x+(r?w:a*e),d.b0+h,z+(r?a*e:w)];for(const h of[.35,1.75,3.15])o.push([box,'#57483c',...at_(1.765,h,0),0,r,0,.05,h<1?.62:.2,2.3]);for(const w of[-1.02,1.02])o.push([box,'#57483c',...at_(1.76,2.2,w),0,r,0,.06,4.3,.2]);for(const h of[.14,.56,1.75,3.15])for(let n=0;n<5;n++)o.push([lowB,'#7a6858',...at_(1.73,h,-.8+n*.4),0,0,0,.038])}o.push([box,'#3a3029',x,d.b0+4.5")
