# ---- THIRD PERSON, BETTER: he runs like a man in a heavy robe, and the camera follows instead of being bolted on ----
# cloth trails behind whatever way he moves, and swings on when he stops
r("uniform float hem;","uniform float hem;uniform vec2 flw;",2)
r("p.y+=hem*.3*max(0.,.5-y)+abs(L)*.22*u;}return p;}","p.y+=hem*.3*max(0.,.5-y)+abs(L)*.22*u;}if(lg>1.5&&p.y<.84&&dot(flw,flw)>1e-6){float w=.84-p.y;w*=w*mix(.2,1.,smoothstep(-.12,.2,dot(p.xz,normalize(flw))));p.xz+=flw*w;p.y+=dot(flw,flw)*w*.22;}return p;}",2)
r("skz:{value:new T.Vector4()},hem:{value:0},","skz:{value:new T.Vector4()},flw:{value:new T.Vector2()},hem:{value:0},")
r("skz:spine.u.skz,hem:","skz:spine.u.skz,flw:spine.u.flw,hem:")
r("hem=.1+.02*Math.sin(a*4+1)","hem=.165+.022*Math.sin(a*4+1)")
# hips turn toward the way he is going, and the staff and hands stay on the target
r("flask.traverse(o=>{if(o.isMesh&&o.material===hand.flask.lq.material)palm.lq=o});palm.add(flask);g.add(st,palm);","""flask.traverse(o=>{if(o.isMesh&&o.material===hand.flask.lq.material)palm.lq=o});palm.add(flask);const hold=new T.Group();hold.add(st,palm);g.add(hold);
  // what the forge adds to the staff shows here too
  const extra=[staff.orbit,staff.halo,...staff.helix].map(o=>{const c=o.clone();st.add(c);if(o===staff.orbit||o===staff.halo)c.position.y=.68;else c.scale.y=1.3;return[c,o]});""")
r("arms,legs,st,gem,","arms,legs,st,hold,extra,off:0,fl:V(),fv:V(),dis:0,gem,")
r("staff.orbit=orbit;staff.halo=halo;","staff.orbit=orbit;staff.halo=halo;staff.helix=[h1,h2];")
r("z.pos.set(P.pos.x,P.fy,P.pos.z);z.yaw=P.yaw+Math.PI;","""z.pos.set(P.pos.x,P.fy,P.pos.z);
  {const vx=P.vx*c-P.vz*s,vz=-P.vx*s-P.vz*c,m=Math.hypot(vx,vz);let a=0;if(m>.6&&!S.down){a=Math.atan2(vx,Math.abs(vz)+.001);if(vz<-.3)a=-a;a=clamp(a,-.85,.85)}z.off+=(-a-z.off)*Math.min(1,dt*9);
   // the robe: pulled back by speed, on a spring, so it swings through when he stops or turns
   const co=Math.cos(z.off),so=Math.sin(z.off),yr=clamp((((P.yaw-(z.py??P.yaw))%6.2832+9.4248)%6.2832-3.1416)/Math.max(dt,.004),-6,6);z.py=P.yaw;const tx=vx*.115+yr*.05,tz=-vz*.115,X=tx*co-tz*so,Z=tx*so+tz*co,h=Math.min(dt,.05)/2;
   for(let i=0;i<2;i++){z.fv.x+=((X-z.fl.x)*70-z.fv.x*8)*h;z.fv.z+=((Z-z.fl.z)*70-z.fv.z*8)*h;z.fl.x+=z.fv.x*h;z.fl.z+=z.fv.z*h}const k=1+.14*Math.sin(S.time*11)*Math.min(1,m/5);z.fx.flw.value.set(clamp(z.fl.x*k,-1,1),clamp(z.fl.z*k,-1,1))}
  z.yaw=P.yaw+Math.PI+z.off;z.hold.rotation.y=-z.off;""")
r("bx:.03+.1*lv*fw+.13*R_,by:F*.1*(1-R_*.3),","bx:.03+.1*lv*fw+.2*R_,by:F*(.1+.12*R_),")
r("lx:-.33,ly:.9+br+R_*(.14-F*.1),lz:-.08-F*.12*lv-R_*(.1+F*.2),fx:.12,fy:-1+R_*.55,fz:-.35-R_*.6,","lx:-.33+R_*.03,ly:.9+br+R_*(.16+Math.max(0,F)*.16),lz:-.08-F*.14*lv-R_*(.06+F*.27),fx:.12,fy:-1+R_*(.7+F*.3),fz:-.35-R_*.6,")
r("gz:-.3+F*.05*(1-R_)+R_*(.1+F*.16),rx:-.1-R_*.75,","gz:-.3+F*.05*(1-R_)+R_*(.08+F*.2),rx:-.1-R_*(.85-F*.12),")
r("z.body.rotation.x=0;z.tor.rotation.set(bx,w.by,w.bz);z.fx.bend.value.set(bx,w.by,w.bz);","const ty=w.by-z.off*.85;z.body.rotation.x=.09*R_;z.tor.rotation.set(bx,ty,w.bz);z.fx.bend.value.set(bx,ty,w.bz);")
r("z.head.rotation.set(w.hx-bx*.7,-w.by*.8,-w.bz*.6);","z.head.rotation.set(w.hx-bx*.7-.09*R_,-w.by*.8-z.off*.15+(act||R_?0:.22*Math.sin(on*.37)*Math.max(0,Math.sin(on*.23))*(1-lv)),-w.bz*.6);")
# blood stays on him, the forge's work shows, and he comes back together after a blink
r("z.fx.hit.value=0;z.gem.rotation.y","z.fx.hide.value.x=S.hor?.03+.85*(S.gore||0):.03;for(const[a,o]of z.extra){a.visible=o.visible;if(o===staff.orbit||o===staff.halo)a.rotation.copy(o.rotation)}z.dis=Math.max(0,z.dis-dt*3.4);z.fx.dis.value=z.dis;z.fx.hit.value=0;z.gem.rotation.y")
# the camera: a little behind in everything, closer when you cast, further when you run, and high enough to see who is in front of him
r("const C3={k:0,d:0,s:0,u:0,","const C3={k:0,d:0,s:0,u:0,l:V(),w:null,z:0,")
r("shoulder=()=>V(P.pos.x+Math.cos(P.yaw)*C3.s,P.pos.y+C3.u,P.pos.z-Math.sin(P.yaw)*C3.s);","shoulder=()=>V(P.pos.x+C3.l.x+Math.cos(P.yaw)*C3.s,P.pos.y+C3.l.y+C3.u,P.pos.z+C3.l.z-Math.sin(P.yaw)*C3.s);")
r("S0=.62-.2*n,U0=.2+.16*n,back=2.55+.35*n,","S0=.68-.14*n,U0=.24+.12*n,back=(2.75+.95*n)*(1+.09*C3.z),")
r("P.pos.z),p=V();\n","""P.pos.z),p=V();
  {const L=C3.l,o=C3.w||(C3.w=P.pos.clone()),m=o.distanceTo(P.pos);if(m>7||dt>.5)L.set(0,0,0);else{L.add(o).sub(P.pos);if(m>1.2&&!S.down)ME.dis=.85}o.copy(P.pos);const q=Math.exp(-dt*13);L.x*=q;L.z*=q;L.y*=Math.exp(-dt*10);if(calm)L.set(0,0,0);const g=Math.hypot(L.x,L.z),r_=g>.02?wallDist(P.pos,V(L.x/g,0,L.z/g),g+.35)-.35:g;if(r_<g){const k=Math.max(0,r_)/g;L.x*=k;L.z*=k}if(L.y<0&&blocksShot(h.x,h.y+L.y-.2,h.z)||Math.abs(L.y)>1.2)L.y=0;h.add(L);
   const run_=Math.hypot(P.vx,P.vz)>5.2?1:0,aim_=casting||lefting||S.hold>.02||VM.ct<.5?1:0;C3.z+=((aim_?-1:run_)-C3.z)*Math.min(1,dt*(aim_?9:3.5))}
""")
r("C3.k=0;C3.d=C3.s=C3.u=0;","C3.k=0;C3.w=null;C3.l.set(0,0,0);C3.d=C3.s=C3.u=0;")
# the crosshair dims when something stands between him and the thing you are aiming at
r("near3();pose3(dt)}","near3();pose3(dt);if((C3.n=(C3.n||0)+1)%6===0){const o=shoulder(),d=look0(),w=wallDist(o,d,40),q=rayZeds(o,d,w),t=o.addScaledVector(d,Math.max(1.6,q?q.t:w-.3)).sub(P.pos),l=t.length();const b=wallDist(P.pos,t.divideScalar(l),l)<l-.7;if(b!==C3.b){C3.b=b;$('cross').style.opacity=b?.3:''}}}")
r("if(C3.on){C3.on=C3.see=false;near3()}","if(C3.on){C3.on=C3.see=false;C3.b=false;$('cross').style.opacity='';near3()}")
r("(1-Math.min(1,Math.abs(C3.s)/S0))*.42)*e","(1-Math.min(1,Math.abs(C3.s)/S0))*.3)*e")
r("h.z+=z*C3.s;let d=0;","h.z+=z*C3.s;if(blocksShot(h.x,h.y,h.z)){h.copy(P.pos);C3.l.set(0,0,0);C3.s=C3.u=0}let d=0;")
# only the boot is under the robe: a sculpted knee came through the cloth at the top of each step
span("const leg=(x,y,z)=>{add(cap(x,y,z,0,.04,0,0,-.27,.01,.085,.06),TR);","add(ell(x,y,z,0,-.55,.05,.048,.047,.11),LE,.02);add(bx(x,y,z,0,-.589","const leg=(x,y,z)=>{add(cap(x,y,z,0,-.43,.004,0,-.5,-.01,.05,.045),LE,.02);add(hy2(hy2(x,z+.004)-.048,y+.47)-.009,LE2,.004);")
r("leg:[leg,[[-.12,-.63,-.1],[.12,.14,.18]]","leg:[leg,[[-.12,-.63,-.1],[.12,-.34,.18]]")
# lying down you can see up the robe, so there are legs in there after all: they show only when he falls
r("leg.leg=1;\n  const sk=","leg.leg=1;const shank=(x,y,z)=>{add(cap(x,y,z,0,.04,0,0,-.27,.01,.085,.06),TR);add(cap(x,y,z,0,-.27,.012,0,-.5,-.01,.056,.046),LE,.02)};shank.leg=1;\n  const sk=")
r("leg:[leg,[[-.12,-.63,-.1],[.12,-.34,.18]],.0125,0,1]","leg:[leg,[[-.12,-.63,-.1],[.12,-.34,.18]],.0125,0,1],shank:[shank,[[-.12,-.57,-.1],[.12,.14,.1]],.016,0,1]")
r("legs=[0,1].map(()=>addM(G.leg,m,g));","legs=[0,1].map(()=>{const l=addM(G.leg,m,g);l.sh=addM(G.shank,m,l);l.sh.visible=false;return l});")
r("z.dis=Math.max(0,z.dis-dt*3.4);","for(const l of z.legs)l.sh.visible=!!S.down;z.dis=Math.max(0,z.dis-dt*3.4);")
# a blink is made of the staff's light, not of fire
r("uniform float dis,ice,hit,cold,wnd,seed,hr,fro,c3;","uniform float dis,ice,hit,cold,wnd,seed,hr,fro,c3;uniform vec3 dcl;")
r("totalEmissiveRadiance+=vec3(9.,2.2,.4)*smoothstep(.09,0.,bn-dis)","totalEmissiveRadiance+=dcl*smoothstep(.09,0.,bn-dis)")
r("dis:{value:0},ice:{value:0},","dis:{value:0},dcl:{value:V(9,2.2,.4)},ice:{value:0},",2)
r("m.fx.hem.value=1;m.fx.hide.value.set(.03,0,0);","m.fx.hem.value=1;m.fx.hide.value.set(.03,0,0);m.fx.dcl.value.set(.7,3.6,5.2);")
