r('    <label for="sens">','    <label for="camsel">Camera<select id="camsel"><option value="first">First person</option><option value="third">Third person</option></select></label>\n    <label for="sens">')
# ---- THIRD PERSON: a wizard you can see, a camera over the shoulder, and a switch on the pause screen ----
r("$('inv').checked=opt.inv===true;","$('inv').checked=opt.inv===true;$('camsel').value=opt.view==='third'?'third':'first';")
r("fov:+$('fov').value,inv:$('inv').checked});","fov:+$('fov').value,inv:$('inv').checked,view:$('camsel').value});")
r("setQuality($('gfx').value)};for(const i of['sens','vol','mus','bri','gfx','assist','fov','inv'])$(i).addEventListener('input',applyOpts);","setQuality($('gfx').value)};for(const i of['sens','vol','mus','bri','gfx','assist','fov','inv','camsel'])$(i).addEventListener('input',applyOpts);$('camsel').addEventListener('input',recam);if(third())makeMe();")
r("uHr={value:0},uRed","uHr={value:0},uC3={value:0},uRed")
# whatever comes between the camera and the fight thins out instead of filling the screen
r("const fx={hr:uHr,","const fx={hr:uHr,c3:uC3,")
r("uniform float dis,ice,hit,cold,wnd,seed,hr,fro;","uniform float dis,ice,hit,cold,wnd,seed,hr,fro,c3;")
r("float bn=1.;if(dis>0.)","if(c3>0.){float q=length(vViewPosition)/c3;if(q<.86&&fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))>mix(.2*smoothstep(.2,.4,q),1.,smoothstep(.62,.86,q)))discard;}\nfloat bn=1.;if(dis>0.)")
r("const devFx=()=>({hr:{value:0},","const devFx=()=>({c3:uC3,hr:{value:0},")
# the staff hand and the open hand, without the sleeves that only suit the first-person view
r("const cuff=(x,y,z,a,b)=>{const X=b[0]-a[0]","let cuffs=1;const cuff=(x,y,z,a,b)=>{if(!cuffs)return;const X=b[0]-a[0]")
r("addM(sculpt(fist,[-.07,-.24,-.09],[.16,.03,.17],.0074*k),vmM,staff,false);","staff.fist=addM(sculpt(fist,[-.07,-.24,-.09],[.16,.03,.17],.0074*k),vmM,staff,false);staff.palm=()=>{cuffs=0;const g=sculpt(handF,[-.13,-.1,-.17],[.1,.11,.16],.0074*k);cuffs=1;return g};")
# aim: the spell goes from the wizard to whatever is under the crosshair
r("const fwd=()=>V(-Math.sin(P.yaw)*Math.cos(P.pitch),Math.sin(P.pitch),-Math.cos(P.yaw)*Math.cos(P.pitch));","""const look0=()=>V(-Math.sin(P.yaw)*Math.cos(P.pitch),Math.sin(P.pitch),-Math.cos(P.yaw)*Math.cos(P.pitch));
const C3={k:0,d:0,s:0,u:0,on:false,see:false},third=()=>$('camsel').value==='third',shoulder=()=>V(P.pos.x+Math.cos(P.yaw)*C3.s,P.pos.y+C3.u,P.pos.z-Math.sin(P.yaw)*C3.s);
const fwd=()=>{const d=look0();if(!C3.on||S.down||S.grab)return d;const o=shoulder(),w=wallDist(o,d,70),h=rayZeds(o,d,w);return o.addScaledVector(d,Math.max(1.6,h?h.t+.12:w)).sub(P.pos).normalize()};
const mine=(o,q)=>{const p=o.getWorldPosition(V());return blocksShot(p.x,p.y,p.z)?P.pos.clone().addScaledVector(look0(),.15).setY(P.pos.y-q):p};""")
r("const tip=()=>V(","const tip=()=>C3.see?mine(ME.gem,.1):V(")
r("const tipL=()=>V(","const tipL=()=>C3.see?mine(ME.palm,.25):V(")
r("for(const p of[V(.44,-.02,-.8).applyEuler(cam.rotation).add(P.pos),q])","for(const p of[C3.see?tip():V(.44,-.02,-.8).applyEuler(cam.rotation).add(C3.on?cam.position:P.pos),q])")
r("puff(V(-.25,-.25,-.6).applyEuler(cam.rotation).add(P.pos),SPELLS","puff(C3.see?tipL():V(-.25,-.25,-.6).applyEuler(cam.rotation).add(P.pos),SPELLS")
r(".applyEuler(cam.rotation).add(P.pos);\n// casting",".applyEuler(cam.rotation).add(C3.on?cam.position:P.pos);\n// casting")
r(".applyEuler(cam.rotation).add(P.pos);\nconst jig",".applyEuler(cam.rotation).add(C3.on?cam.position:P.pos);\nconst jig")
# aim assist looks along the crosshair, and "can you see it" asks the camera you are really using
span("function assist(dt){","  l.sort((a,b)=>a.k-b.k);","""function assist(dt){
  S.sticky=false;if(!(touch||padOn)||!$('assist').checked)return;const E=C3.on?shoulder():P.pos;
  const l=[];for(const z of zeds){if(z.dead||z.rise>0)continue;const s=z.scale,hd=z.dog,cw=z.crawl?chest(z):z.g.position,x=cw.x-E.x,y=(z.crawl?z.pos.y:cw.y)-E.y,q=cw.z-E.z,d=Math.hypot(x,q);if(d>ASSIST.range||d<.3)continue;
    const w=Math.atan(.2*s/d),e=(Math.atan2(-x,-q)-P.yaw+Math.PI*5)%(Math.PI*2)-Math.PI,lo=Math.atan2(y+(z.crawl?.12:hd?.5:1)*s,d),hi=Math.atan2(y+(z.crawl?.45:hd?.8:1.85)*s,d);
    const ey=e-clamp(e,-w,w),ep=clamp(P.pitch,lo,hi)-P.pitch; // zero once you are on the body, so aiming for the head still works
    if(Math.abs(ey)<ASSIST.yaw&&Math.abs(ep)<ASSIST.pitch)l.push({z,ey,ep,k:Math.abs(ey)+Math.abs(ep)*.5+d*.004})}
""")
r("const dx=x-P.pos.x,dz=z-P.pos.z,d=Math.hypot(dx,dz)||.01;if(d>15||lit<.4)return false;","const E=C3.on?cam.position:P.pos,dx=x-E.x,dz=z-E.z,d=Math.hypot(dx,dz)||.01;if(d>15+C3.d||lit<.4)return false;")
# the light you carry sits on your shoulder, so your own back is lit too
r("_ln.set(.34,-.5,.1).applyEuler(cam.rotation).add(cam.position);","if(C3.on&&play_)_ln.set(P.pos.x+Math.cos(P.yaw)*.75+Math.sin(P.yaw)*.75,P.pos.y+.35,P.pos.z-Math.sin(P.yaw)*.75+Math.cos(P.yaw)*.75);else _ln.set(.34,-.5,.1).applyEuler(cam.rotation).add(cam.position);")
r("vmL.intensity=(1.1+S.kick*2.4)*lit;stepView(dt);","vmL.intensity=(1.1+S.kick*2.4)*lit;stepView(dt);follow(dt);")
r("present((mode==='play'||mode==='pause')&&!S.down);","if(ME&&mode!=='play'&&mode!=='pause'&&ME.g.visible){ME.g.visible=C3.on=C3.see=false;C3.k=0;uC3.value=0}present((mode==='play'||mode==='pause')&&!S.down&&!C3.see);")
r("function ready(d,left){","""/* ---- you, seen from behind ---- */
let ME=null;
function meParts(){ // [shape, box, step, sway, which way the shader bends it]
  const c1=(h,m=0)=>col(h,m,0,0,m?0:.5),RB=c1('#6b1620'),RB2=c1('#2b080c'),MT=c1('#33222c'),MT2=c1('#150c12'),GD=col('#f2bd58',.3),LE=col('#4a2c1a',0,0,.25),LE2=col('#2a170d',0,0,.2),SK=col('#a37459'),BE=col('#b9b2a4'),PG=col('#cbb98c'),VO=c1('#0a0507'),TR=c1('#2c2422');
  const flame=(x,y)=>{const u=y-1.23,w=.05*Math.max(0,1-Math.abs(u+.012)/.078);return Math.min(Math.abs(hy2(x,u+.012)-.115)-.012,Math.max(Math.abs(x-.01*Math.sin(u*40))-w,Math.abs(u)-.075))};
  const body=(x,y,z)=>{const a=Math.atan2(x,z),rr=hy2(x*.9,z),low=clamp((1-y)/.8,0,1),fo=Math.sin(a*9+Math.sin(y*3)*.8),hem=.1+.02*Math.sin(a*4+1),r=(y>1?.168+(y-1)*.1:.168+(1-y)*.235)+(.006+.026*low)*fo+.008*low*Math.sin(a*19+y*2),dome=y>1.24?Math.sqrt(Math.max(.02,1-((y-1.24)/.31)**2)):1;
    let d=Math.max((rr-r*dome)*.74,(hem-y)*.8,y-1.56);if(y<.85)d=Math.max(d,-(rr-r+.05)*.74);const tr=Math.abs(y-hem-.05),front=z>0&&y<.97&&Math.abs(x-.02)<.016;
    add(d-(tr<.02?.004:0),tr<.02||front?GD:mixc(RB,RB2,clamp(.42-.42*fo,0,1)*(.45+.55*low)),.01);
    add(cap(Math.abs(x),y,z,0,1.47,-.01,.18,1.42,-.01,.09,.095),RB,.07);
    // a sash falling from the belt behind
    if(z<0&&y<1){const rs=.168+(1-y)*.24+.026*low*.9;add(Math.max((Math.abs(rr-rs-.01)-.016)*.8,Math.abs(x-.02*Math.sin(y*5))-.075-.02*low,.34+.05*Math.abs(x)*8-y),Math.abs(Math.abs(x-.02*Math.sin(y*5))-.068-.02*low)<.013||y<.4?GD:MT,.006)}
    // belt, buckle, pouches, a book on the hip and two small flasks
    add(hy2(Math.max(0,Math.abs(y-.985)-.02),rr-.185)-.013,LE,.006);add(bx(x,y,z,0,.985,.2,.045,.036,.014),GD,.004);
    add(bx(x,y,z,.205,.9,-.02,.042,.07,.075,.02),LE,.012);add(bx(x,y,z,.245,.925,-.02,.012,.04,.06,.008),LE2,.006);add(sph(x,y,z,.26,.9,-.02,.013),GD,.003);
    add(bx(x,y,z,-.225,.85,-.06,.034,.105,.08,.01),LE2,.008);add(bx(x,y,z,-.226,.85,-.06,.022,.098,.086,.006),PG,.004);for(const q of[-1,1])add(bx(x,y,z,-.24,.85+q*.09,-.06,.024,.016,.082,.006),GD,.004);
    for(const q of[0,1]){const X=-.13+q*.075;add(sph(x,y,z,X,.9,.215-q*.002,.03),col(q?'#3f7f4e':'#38699a',0,0,.9),.004);add(cap(x,y,z,X,.925,.212,X,.955,.205,.012),PG,.003)}
    // the mantle: heavy, dark, edged with gold, and a flame sewn on the back
    const mr=hy2(x*.76,z*(z<0?.96:1.08)),yb=1.17+.018*Math.sin(a*7)-(z<0?.09*Math.max(0,-z/(rr+.01)):0),R=.105+Math.pow(Math.max(0,1.57-y),.72)*.42+.009*Math.sin(a*11+y*5);
    if(y>.98){let m=Math.max((mr-R)*.8,yb-y,y-1.58);m=Math.max(m,-(mr-R+.045)*.8);const e=y-yb,em=z<-.05&&flame(x,y)<0;add(m-(em?.005:0),e<.03||em?GD:mixc(MT,MT2,.5+.5*Math.sin(a*11+y*5)),.008)}
    add(cap(Math.abs(x),y,z,0,1.5,.115,.05,1.47,.13,.016),GD,.006)};
  const head=(x,y,z)=>{const X=Math.abs(x);add(ell(X,y,z,0,.045,-.01,.112,.15,.13),SK);add(cap(X,y,z,0,.05,.115,0,0,.15,.014,.021),SK,.014);add(cap(X,y,z,.018,.066,.118,.07,.07,.09,.016,.01),BE,.008);cut(ell(X,y,z,.044,.035,.125,.022,.013,.02),col('#100a08'),.006);add(sph(X,y,z,.044,.034,.1,.015),col('#cfd6d2',0,0,.6),.003);
    const bw=.01*Math.sin(x*150+y*9);add(cap(x,y,z,0,-.075,.085,.01,-.34,.13,.085+bw,.012),BE,.02);add(cap(X,y,z,.012,-.035,.135,.075,-.09,.11,.02,.012),BE,.012);
    // the hood, with its point fallen back
    const f=.007*Math.sin(Math.atan2(x,y+.1)*9+z*16);let d=ell(x,y,z,0,.045,-.035,.178+f,.215+f,.195+f);d=Math.max(d,-ell(x,y,z,0,.02,.1,.135,.178,.26));const lip=d;d=Math.min(d,chain(x,y,z,[[0,.17,-.1],[.01,.21,-.21],[.025,.13,-.31],[.03,.03,-.35]],.1,.016));const edge=z>.07&&lip>-.03&&hy2(x/.135,(y-.02)/.178)<1.17;add(d-(edge?.004:0),edge?GD:mixc(MT,MT2,.5+.5*Math.sin(Math.atan2(x,y)*9+z*16)),.02);
    add(Math.max(ell(x,y,z,0,-.2,-.03,.19,.11,.17),-ell(x,y,z,0,-.14,.1,.1,.12,.12)),MT,.03)};
  const up=(x,y,z)=>{const a=Math.atan2(x,z),r=.072+clamp(-y,0,.4)*.05+.007*Math.sin(a*6+y*15);add(Math.min(Math.max((hy2(x,z)-r)*.85,y-.02,-.37-y),sph(x,y,z,0,0,0,.088),sph(x,y,z,0,-.355,0,.082)),mixc(RB,RB2,.5+.5*Math.sin(a*6+y*15)),.02)};
  const fore=(x,y,z)=>{const a=Math.atan2(x,z),t=clamp(-y/.29,0,1),r=.074+t*t*.05+.008*Math.sin(a*7+y*12)*(.3+t),zz=z+t*t*.03;let d=Math.max((hy2(x,zz)-r)*.8,y-.02,-.29-y);d=Math.min(d,sph(x,y,z,0,0,0,.078));if(y<-.1)d=Math.max(d,-(hy2(x,zz)-r+.02)*.8);add(d-(t>.9?.004:0),t>.9||Math.abs(t-.78)<.035?GD:mixc(RB,RB2,.5+.5*Math.sin(a*7+y*12)),.008);add(cap(x,y,z,0,-.06,0,0,-.33,0,.04,.03),SK,.006)};
  const leg=(x,y,z)=>{add(cap(x,y,z,0,.04,0,0,-.27,.01,.085,.06),TR);add(cap(x,y,z,0,-.27,.012,0,-.5,-.01,.055,.045),LE,.02);add(ell(x,y,z,0,-.36,-.018,.05,.09,.052),LE,.02);const q=Math.abs(y+.245+.02*Math.sin(Math.atan2(x,z)*2));add(Math.max(hy2(x,z-.01)-.074,q-.03),LE2,.008);for(const Y of[-.37,-.47])add(hy2(hy2(x,z+.004)-.054+(Y+.37)*.06,y-Y)-.009,LE2,.004);add(ell(x,y,z,0,-.55,.05,.048,.047,.11),LE,.02);add(bx(x,y,z,0,-.589,.045,.047,.013,.112,.01),LE2,.006);cut(y+.602,null,.003)};leg.leg=1;
  const sk=(x,y)=>sst(.95,.15,y)*.7;
  return{body:[body,[[-.44,.04,-.46],[.44,1.62,.44]],.0145,sk,2],head:[head,[[-.23,-.4,-.42],[.23,.3,.24]],.0115,0,0],up:[up,[[-.13,-.46,-.13],[.13,.11,.13]],.0125,0,0],fore:[fore,[[-.17,-.37,-.2],[.17,.1,.17]],.0115,0,0],leg:[leg,[[-.12,-.63,-.1],[.12,.14,.18]],.0125,0,1]}}
function makeMe(){if(ME)return;const D=meParts(),k=isTouch?1.12:1,G={},m=zedMat(),g=new T.Group();m.side=T.DoubleSide;m.fx.hem.value=1;m.fx.hide.value.set(.03,0,0);
  for(const q in D){const[f,b,st,sw,lg]=D[q];G[q]=lgOf(sculpt(f,...b,st*2.1,sw,.002),lg)}
  const body=addM(G.body,m,g),A=new T.Group(),B=new T.Group();A.position.y=1;B.position.y=-1;A.add(B);body.add(A);const head=addM(G.head,m,B);head.position.set(0,1.655,.015);
  const arms=[-1,1].map(a=>{const u=addM(G.up,m,B);u.position.set(a*.222,1.43,-.005);u.fore=addM(G.fore,m,u);u.fore.position.y=-.355;return u}),legs=[0,1].map(()=>addM(G.leg,m,g));
  const st=new T.Group(),rod=addM(staff.rod.geometry,staff.rod.material,st),fist=addM(staff.fist.geometry,staff.fist.material,st),gem=addM(staff.gem.geometry,staff.gem.material,st,false),palm=new T.Group();rod.scale.y=1.3;gem.position.y=.68;const gl=glow(0x7fe6ff,.6,gem,.42),pm=addM(staff.palm(),staff.fist.material,palm),pg=glow(0x7fe6ff,.3,palm,.5);pg.position.set(0,.09,-.05);
  const flask=hand.flask.clone();flask.traverse(o=>{if(o.isMesh&&o.material===hand.flask.lq.material)palm.lq=o});palm.add(flask);g.add(st,palm);
  const z=ME={type:'you',g,m,body,tor:A,B,head,arms,legs,st,gem,gl,palm,pg,flask,fx:m.fx,walks:1,wd2:.095,scale:1,pos:P.pos.clone(),yaw:0,t:0,ph:0,big:false,ch:{h:0},q:null};legRest(z);
  const u=m.fx,dm=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking});dm.onBeforeCompile=q=>{spine.u=u;spine(q)};body.customDepthMaterial=dm;for(const l of legs)l.customDepthMaterial=dm;g.traverse(o=>{if(o.isMesh)o.frustumCulled=false});g.visible=false;scene.add(g);
  // the close shape is cut a few milliseconds at a time
  const jobs=Object.keys(D).map(q=>[q,sculptG(D[q][0],...D[q][1],D[q][2]*k,D[q][3])]),go=()=>{const t0=performance.now(),room=makeMe.now?1e9:5;if(finish.done)while(jobs.length&&performance.now()-t0<room){const r=jobs[0][1].next();if(!r.done)continue;const q=jobs.shift()[0],n=lgOf(r.value,D[q][4]);g.traverse(o=>{if(o.isMesh&&o.geometry===G[q])o.geometry=n});G[q].dispose()}if(jobs.length)setTimeout(go,8);else makeMe.done=1};makeMe.go=go;go()}
// two bones reach for a point. The elbow hangs down and out
const ikS=V(),ikE=V(),ikF=V(),ikX=V(),ikY=V(),ikZ=V(),ikM=new T.Matrix4();
function reach3(u,side,w){const L=.355,M=.32,t=ME.B.worldToLocal(w.clone());ikS.copy(u.position);const d=t.sub(ikS),D=clamp(d.length(),.12,L+M-.004);d.normalize();const c=clamp((L*L+D*D-M*M)/(2*L*D),-1,1),p=V(side*.55,-1,-.4);p.addScaledVector(d,-p.dot(d)).normalize();
  ikE.copy(d).multiplyScalar(c).addScaledVector(p,Math.sqrt(1-c*c));ikF.copy(d).multiplyScalar(D).addScaledVector(ikE,-L).divideScalar(M).normalize();const k=clamp(ikF.dot(ikE),-1,1);ikY.copy(ikE).negate();ikZ.copy(ikF).addScaledVector(ikE,-k);if(ikZ.lengthSq()<1e-6)ikZ.set(0,0,1);ikZ.normalize();ikX.crossVectors(ikY,ikZ);u.quaternion.setFromRotationMatrix(ikM.makeBasis(ikX,ikY,ikZ));u.fore.rotation.set(-Math.acos(k),0,0)}
const free3=(p,x,z)=>{if(p.y>P.fy+3.2)return false;for(const[a,b]of[[0,0],[.34,0],[-.34,0],[0,.16],[0,-.16]])if(blocksShot(p.x+x*a,p.y+b,p.z+z*a))return false;return true};
function follow(dt){ // after the first-person camera has been set: draw back over the right shoulder
  const want=third()&&!S.grab&&!(S.down&&(S.hor||S.arena))?1:0;if(want&&!ME)makeMe();C3.k=want?Math.min(1,C3.k+dt*3.4):Math.max(0,C3.k-dt*7);if(!ME||C3.k<=0){if(ME)ME.g.visible=false;if(C3.on){C3.on=C3.see=false;near3()}C3.k=0;C3.d=C3.s=C3.u=0;uC3.value=0;return}
  const e=C3.k*C3.k*(3-2*C3.k),f=V(0,0,-1).applyEuler(cam.rotation),x=Math.cos(P.yaw),z=-Math.sin(P.yaw),n=clamp((1-cam.aspect)/.5,0,1),S0=.62-.2*n,U0=.2+.16*n,back=2.55+.35*n,h=V(P.pos.x,S.down?P.fy+Math.max(.75,EYE-S.downT*.9):P.pos.y,P.pos.z),p=V();
  // how much room there is on each side. Things hang on walls, so stay well clear, and change shoulder when it is tight
  const room=q=>{let r=0;while(r<1.4&&!blocksShot(h.x+x*q*(r+.1),h.y+.08,h.z+z*q*(r+.1)))r+=.05;return r-.62},rr=room(1),rl=rr<S0?room(-1):0;C3.side=rr>=.3?1:rl>.3&&(C3.side<0||rr<.12)?-1:C3.side||1;const s=C3.side>0?clamp(rr,0,S0):-clamp(rl,0,S0);C3.s+=(s*e-C3.s)*Math.min(1,dt*(Math.abs(s*e)<Math.abs(C3.s)?16:6));const u=(U0+(1-Math.min(1,Math.abs(C3.s)/S0))*.42)*e;C3.u+=(u-C3.u)*Math.min(1,dt*9);
  h.x+=x*C3.s;h.y+=C3.u;h.z+=z*C3.s;let d=0;while(d<back&&free3(p.copy(h).addScaledVector(f,-d-.2),x,z))d+=.08;d=Math.min(d,back);C3.d=d<C3.d?d:C3.d+(d-C3.d)*Math.min(1,dt*5);
  cam.position.copy(h).addScaledVector(f,-C3.d*e);const see=C3.d*e>(C3.see?.95:1.1);C3.on=true;ME.g.visible=C3.see=see;uC3.value=see?C3.d*e:0;near3();pose3(dt)}
// what a body carries goes with it when it fades: axes and burning eyes
function near3(){for(const z of zeds)for(const o of[z.arm,z.eye])if(o)o.layers.set(C3.see&&z.pos.y<P.fy+2&&Math.hypot(z.pos.x-cam.position.x,z.pos.z-cam.position.z)<uC3.value*.74?1:0)}
const recam=()=>{if(third())makeMe();if(!S||mode!=='pause'||S.down)return;C3.k=third()?1:0;cam.position.copy(P.pos);cam.rotation.set(P.pitch,P.yaw,0);C3.d=9;follow(1)};
const V3=['gx','gy','gz','rx','ry','rz','lx','ly','lz','fx','fy','fz','nx','ny','nz','bx','by','bz','hx','aim'];
function pose3(dt){const z=ME,v=VM,c=Math.cos(P.yaw),s=Math.sin(P.yaw),sp=Math.hypot(P.vx,P.vz),on=S.time;z.t+=dt;z.pos.set(P.pos.x,P.fy,P.pos.z);z.yaw=P.yaw+Math.PI;
  const dead=S.down?sst(.05,.95,S.downT):0,G=dead?null:stride(z,Math.max(dt,1e-4),0,-1),run=G?G.run:0,lv=G?G.lv:0,F=G?G.F:0,side=clamp((P.vx*c-P.vz*s)/6,-1,1),fw=clamp((-P.vx*s-P.vz*c)/6,-1,1);if(dead)legEase(z,dt);
  // where everything wants to be, seen the way you see it: x to the right, z behind you
  const act=casting||lefting||v.ct<1.1||v.lt<.7,R_=run*(act?0:1),b=z.ph,br=Math.sin(on*1.5)*.008,q={gx:.33+R_*.04,gy:1.04+br+Math.abs(F)*.02,gz:-.3+F*.05*(1-R_)+R_*(.1+F*.16),rx:-.1-R_*.75,ry:0,rz:-.1-side*.08,
    lx:-.33,ly:.9+br+R_*(.14-F*.1),lz:-.08-F*.12*lv-R_*(.1+F*.2),fx:.12,fy:-1+R_*.55,fz:-.35-R_*.6,nx:1,ny:0,nz:-.1,bx:.03+.1*lv*fw+.13*R_,by:F*.1*(1-R_*.3),bz:-side*.07,hx:-P.pitch*.55,aim:0};
  const put=(x,y,Z)=>{q.lx=x;q.ly=y;q.lz=Z},pt=(a,b_,c_,d,e,f)=>{q.fx=a;q.fy=b_;q.fz=c_;q.nx=d;q.ny=e;q.nz=f};let raw=0;
  if(act){q.aim=1;q.gx=.31;q.gy=1.2+br;q.gz=-.4;q.rx=-.62;q.rz=-.06;q.by+=-.14;if(way()!=='staff'||lefting){put(-.25,1.24,-.46);pt(.1,.35,-1,.1,1,.35)}}
  const t=v.ct;if(v.ck==='jab'){const k=Math.exp(-t*9)*(1-Math.exp(-t*90));raw-=.3*k;q.gz-=.17*k;q.gy+=.04*k;q.by-=.12*k}
  else if(v.ck==='throw'){const e=bell_(t,.055,.12,.4);q.gz-=.2*e;q.gy+=.1*e;raw-=.55*e;q.bx+=.12*e;q.by-=.2*e}
  else if(v.ck==='slam'){const e=bell_(t,.08,.2,.62);q.gx-=.06*e;q.gz-=.2*e;q.gy+=.12*e;raw-=.5*e;q.bx+=.2*e;if(e>.05){put(-.17,1.34,-.6);pt(0,1,-.25,0,.2,-1)}}
  else if(casting&&t<.2)q.gz-=.03+.012*Math.sin(on*38);
  {const e=bell_(v.lt,.04,.09,.3);if(e>.02||lefting){put(-.2,1.32,-.5-.12*e);pt(.05,1,-.35,0,.25,-1);q.by+=.18*e}}
  if(S.hold>.02){q.gy+=.16*S.hold;q.gz+=.12*S.hold;q.rx+=.35*S.hold;put(-.2,1.3,-.4);pt(.1,.5,-1,.2,1,.3)}
  if(keys.KeyR&&S.mana<maxMana()&&!S.down){q.aim=0;q.gx=.2;q.gy=1.13;q.gz=-.38;q.rx=.02;q.rz=.06;raw=0;put(-.02+.05*Math.sin(on*5),1.52+.03*Math.cos(on*5),-.42);pt(.9,.35,-.5,.4,.2,-1);q.hx=.12}
  {const e=bell_(v.sw,.1,.13,.38);if(e>.05){q.gy-=.1*e;put(.08,1.45,-.42);pt(.8,.5,-.4,.3,.2,-1)}}
  {const e=bell_(v.re,.09,.13,.42);if(e>.05){put(-.16,1.2,-.6);pt(.05,.2,-1,.5,.4,.3)}}
  const dk=v.dr<1.15&&!S.down;z.flask.visible=dk&&v.dr<.98;if(dk){const k=bell_(v.dr-.32,.14,.44,.62);put(-.1,1.42+.16*k,-.26+.05*k);pt(.55,.35+.4*k,-.4,.5,.6,.5);q.hx=-.3*k;q.aim=0}
  if(S.melee>.3){const e=clamp((.7-S.melee)/.4,0,1),w=Math.sin(e*Math.PI),a=1-2*sst(.1,.75,e);q.aim=1;q.gx=.16+.3*a;q.gy=1.26+.1*a;q.gz=-.36-.12*w;q.rx=-1.15;q.ry=-1.15*a;q.rz=0;q.by=-.55*a;q.bx+=.12*w;raw=0;put(-.12+.26*a,1.12,-.36);pt(.6,.2,-.7,.2,.5,.5)}
  if(S.hurtT<.35){const k=1-S.hurtT/.35;q.bx-=.2*k;q.bz+=.1*k}if(S.hp<maxHp()*.35)q.bx+=.1;if(!S.down&&P.vy<-3){q.ly+=.2;q.lx-=.12}
  if(dead){q.aim=0;q.rx=-1.2;q.gx=.42;q.gy=.95;q.gz=-.15;put(-.36,1.0,-.2);pt(-.2,-.3,-1,.4,.5,0);q.bx=.35*Math.sin(dead*3.1);q.hx=.35}
  const w=z.q||(z.q={...q}),k=1-Math.exp(-dt*(S.melee>.3?26:14));for(const a of V3)w[a]+=(q[a]-w[a])*k;
  // arms and staff follow the aim up and down, around the shoulders
  const pa=P.pitch*.75*w.aim,cp=Math.cos(pa),sn=Math.sin(pa),turn=(x,y,Z)=>{const Y=y-1.35;return V(-x,1.35+Y*cp-Z*sn+(z.body.position.y||0),-(Z*cp+Y*sn))};
  const g=z.g;g.position.set(z.pos.x,z.pos.y,z.pos.z);g.rotation.order='YXZ';g.rotation.set(dead*1.5,z.yaw,dead*.12);if(dead){g.position.y+=.13*dead;const o=.75*dead;g.position.x-=Math.sin(z.yaw)*o;g.position.z-=Math.cos(z.yaw)*o}
  const bx=w.bx-P.pitch*.22*w.aim;z.body.rotation.x=0;z.tor.rotation.set(bx,w.by,w.bz);z.fx.bend.value.set(bx,w.by,w.bz);z.head.rotation.set(w.hx-bx*.7,-w.by*.8,-w.bz*.6);
  z.st.position.copy(turn(w.gx,w.gy,w.gz));z.st.rotation.order='YXZ';z.st.rotation.set(w.rx+raw+pa,Math.PI+w.ry,w.rz);
  const f=V(-w.fx,w.fy*cp-w.fz*sn,-(w.fz*cp+w.fy*sn)).normalize(),N=V(-w.nx,w.ny*cp-w.nz*sn,-(w.nz*cp+w.ny*sn));N.addScaledVector(f,-N.dot(f)).normalize();ikZ.copy(f).negate();ikX.crossVectors(N,ikZ);z.palm.quaternion.setFromRotationMatrix(ikM.makeBasis(ikX,N,ikZ));z.palm.position.copy(turn(w.lx,w.ly,w.lz)).addScaledVector(f,.08);
  g.updateMatrixWorld(true);reach3(z.arms[0],-1,z.st.localToWorld(V(.058,-.135,.075)));reach3(z.arms[1],1,z.palm.localToWorld(V(0,-.01,.1)));
  if(z.flask.visible){z.palm.lq&&(z.palm.lq.scale.y=hand.flask.lq.scale.y);z.flask.quaternion.setFromEuler(VE.set(0,z.yaw,0)).multiply(VQ.setFromEuler(new T.Euler(-1.5*bell_(v.dr-.32,.14,.44,.62),0,0))).premultiply(z.palm.getWorldQuaternion(VQ).invert())}
  z.fx.hit.value=0;z.gem.rotation.y=on*2;z.gem.scale.setScalar(1+S.staff*.09);z.gl.material.color.copy(staff.gl.material.color);z.gl.scale.setScalar(.45+S.kick*.5+Math.sin(on*5)*.04);z.gl.material.opacity=.42*lit;z.pg.visible=!dk;z.pg.material.color.copy(hand.gl.material.color);z.pg.scale.setScalar(.08+.2*S.mana/maxMana()+.2*S.lk);z.pg.material.opacity=.5*lit}
function ready(d,left){""")
r("window.gravewick={pop,","window.gravewick={wallDist,setDoor,pause,C3,third,makeMe,recam,follow,shoulder,fwd,tip,tipL,look0,get ME(){return ME},pop,")
# the tap that opens the pause screen must not also press whatever appears under the finger
r("const show=m=>{mode=m;","let shownAt=0;addEventListener('click',e=>{if(touch&&e.detail&&mode==='pause'&&performance.now()-shownAt<350){e.preventDefault();e.stopPropagation()}},true);\nconst show=m=>{mode=m;shownAt=performance.now();")
