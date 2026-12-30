# ---- FOUND BY PLAYING: a sleeve with a shoulder at the end of it, stone that does not streak close up, room names in doorways ----
# the fine relief of stone, from slopes worked out beforehand: rounding between one pixel and the next drew stripes
r("const noiseT=dataT(noiseA,n2),","""const noiseT=dataT(noiseA,n2),slopeT=(()=>{const a=new Uint8Array(n2*n2*4),m=n2-1;for(let y=0,i=0;y<n2;y++)for(let x=0;x<n2;x++,i+=4)for(const c of[0,1]){const A=(u,v)=>noiseA[((v&m)*n2+(u&m))*4+c]/255;a[i+c*2]=clamp(.5+(A(x+1,y)-A(x-1,y)),0,1)*255;a[i+c*2+1]=clamp(.5+(A(x,y+1)-A(x,y-1)),0,1)*255}return dataT(a,n2)})(),""")
r("Object.assign(s.uniforms,{dt:{value:noiseT}});\n  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vWq;')","Object.assign(s.uniforms,{dt:{value:noiseT},sl:{value:slopeT}});\n  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vWq,vWa;')")
r("vUv=(an.x>.6?wq.zy:an.z>.6?wq.xy:wq.xz)*.25;`);","vWa=an;vUv=(an.x>.6?wq.zy:an.z>.6?wq.xy:wq.xz)*.25;`);")
r("varying vec3 vWq;uniform sampler2D dt;float pud,gH=0.;","varying vec3 vWq,vWa;uniform sampler2D dt,sl;float pud,gN=0.;vec2 gS=vec2(0.);")
r("gH=(ga.r*.6+gb.g*.4)*nd*(1.-pud);","gN=nd*(1.-pud);gS=((texture2D(sl,vUv*3.1).rg-.5)*1.86+(texture2D(sl,vUv*9.7+.37).ba-.5)*3.88)*gN;")
r("gH+=n2*(1.-pud)*(gc.r*.2+gd.b*.22);","gS+=n2*(1.-pud)*((texture2D(sl,vUv*29.+.11).rg-.5)*3.6+(texture2D(sl,vUv.yx*17.+.7).gr-.5)*1.6);")
r("if(gH>0.){vec3 px=dFdx(-vViewPosition),py=dFdy(-vViewPosition),gu=cross(py,normal),gv=cross(normal,px);float de=dot(px,gu);vec3 gd=sign(de)*(dFdx(gH)*gu+dFdy(gH)*gv);normal=normalize(abs(de)*normal-gd*.022);}","if(gN>0.){vec3 gd=(viewMatrix*vec4(vWa.x>.6?vec3(0.,gS.y,gS.x):vWa.z>.6?vec3(gS,0.):vec3(gS.x,0.,gS.y),0.)).xyz*30.;gd-=normal*dot(gd,normal);normal=normalize(normal-gd*.022);}")

# the sleeve hangs from the wrist and always runs back to a shoulder behind your eyes, however the staff swings
r(";cuff(x,y,z,[.065,-.155,.085],[.17,-.42,.35])};","};\n  const arm=(x,y,z)=>{cuff(x,y,z,[0,0,0],[0,0,1.05]);add(cap(x,y,z,0,0,-.02,0,0,.4,.035,.045),SK,.004)};")
r("addM(sculpt(fist,[-.07,-.52,-.09],[.33,.03,.5],.0074*k),vmM,staff,false);","""addM(sculpt(fist,[-.07,-.24,-.09],[.16,.03,.17],.0074*k),vmM,staff,false);{const m=staff.arm=addM(sculpt(arm,[-.31,-.31,-.06],[.31,.31,1.1],.0105*k),vmM,staff,false),w=V(),d=V(),q=new T.Quaternion(),Z=V(0,0,1),one=V(1,1,1),M=new T.Matrix4();m.frustumCulled=false;
    m.onBeforeRender=()=>{w.set(.065,-.155,.085).applyMatrix4(staff.matrix);d.set(.74,-1.02,.2).sub(w).normalize();M.compose(w,q.setFromUnitVectors(Z,d),one);m.matrixWorld.multiplyMatrices(staff.parent.matrixWorld,M)}}""")
# a doorway belongs to the room you just left
r("r=roomIdx(),left=","r=S.rm=((q,l)=>q>=0?q:l??-1)(roomIdx(),S.rm),left=")
# only one place is ever lit on the title, also while the Arena wakes
r("pitOn=true;$('map2').setAttribute('aria-pressed',true);","pitOn=true;for(const k of['map0','map1','map3','map2'])$(k).setAttribute('aria-pressed',k==='map2');")
# on the map, a room's name steps out of the way of what stands in the room
r("if(r.w<4)return;const ls=l.join(' ').length*fs*.5>r.w*k?l:[l.join(' ')];ls.forEach((t,n)=>text(t,cx,cy+n*fs*1.05,","if(r.w<4)return;const ls=l.join(' ').length*fs*.5>r.w*k?l:[l.join(' ')],top=cy,end=(r.z+r.h-z0)*k-fs*(.6+ls.length);let ny=top;for(let q=top;q<=end;q+=fs*.5)if(!marks2.some(([u,v])=>Math.abs(u-cx)<fs*4.4&&v>q-fs*1.7&&v<q+fs*(ls.length+.9))){ny=q;break}ls.forEach((t,n)=>text(t,cx,ny+n*fs*1.05,")
r("  ROOMS.forEach((r,i)=>{if(mapAt(r.x)!==mapId)return;const cx=","  const marks2=[forge,altar,caul,...(mapId?[]:[rope]),...(works()?[FURN,HAM]:[])].map(u=>[X(u.pos.x),Z(u.pos.z)+(u===rope?-1:1)*fs*.4]).concat(spots);\n  ROOMS.forEach((r,i)=>{if(mapAt(r.x)!==mapId)return;const cx=")
# a machine's name stays on the paper, and off the price of the door beside it
r("text(t,x,y+(u===rope?-1:1)*(fs*.55+k*.55),'#ffb638',fs*.92)}","g.font=`700 ${fs*.92}px \"Alegreya Sans\",system-ui,sans-serif`;const hw=g.measureText(t).width/2+3,tx=clamp(x,hw,W*k-hw),dy=fs*.55+k*.55,up=u===rope||doors.some(d=>!d.open&&d.m===mapId&&Math.abs(X(d.pos.x)-tx)<hw+fs*1.1&&Math.abs(Z(d.pos.z)-y-dy)<fs*.95);text(t,tx,y+(up?-1:1)*dy,'#ffb638',fs*.92)}")
# held upright, a phone is too narrow for hands set that far apart: bring them in, or the staff is never on the screen
r("  staff.position.x+=X;staff.position.y+=Y;","  staff.position.x+=X;if(vmCam.aspect<1){const n=clamp((1-vmCam.aspect)/.54,0,1);staff.position.x*=1-.7*n;staff.position.y-=.1*n;hx-=(hand.position.x+hx)*.52*n;hy-=.02*n}staff.position.y+=Y;")
r("cam.fov=w<h?88:74;","cam.fov=w<h?88:74;vmCam.fov=w<h?75:66;")
# a bolt thrown at you no longer fills the whole screen in the instant before it lands
r("m.scale.setScalar(.17*sz);g.add(m);glow(c,1.5*sz,g,.8);","m.scale.setScalar(.17*sz);g.add(m);glow(c,1.5*sz,g,.8);")
r("life:5});tone(620","life:5,big:sz});tone(620")
r("curses=curses.filter(q=>{q.life-=dt;q.p.addScaledVector(q.v,dt);","curses=curses.filter(q=>{q.life-=dt;q.p.addScaledVector(q.v,dt);q.g.scale.setScalar(Math.min(1,Math.max(.22,(q.p.distanceTo(P.pos)-.2)/(1.3+1.1*q.big))));")
# what the banner says never lies across a boss's health
r(".banner.on{opacity:1}",".banner.on{opacity:1}#boss:not([hidden])~.banner{top:max(15%,76px)}")
# and a fireball leaves the staff small, and is full size a stride or two away
r("const gl_=g.children.filter(q=>q.isSprite).map(q=>[q,q.scale.x]);g.position.copy(o);","const gl_=g.children.filter(q=>q.isSprite).map(q=>[q,q.scale.x]);g.position.copy(o);if(id==='fire'||id==='rune')g.scale.setScalar(near1(o));")
r("function shoot(id,o,dir,sp,","const near1=p=>clamp((p.distanceTo(P.pos)-.3)/2.4,.14,1);\nfunction shoot(id,o,dir,sp,")
r("s.p.addScaledVector(d,end);{const q=","s.p.addScaledVector(d,end);if(s.id==='fire'||s.id==='rune')s.g.scale.setScalar(near1(s.p));{const q=")
