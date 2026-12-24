# ================= POLISH: STONE THAT IS STONE, FUR THAT IS FUR, A FACE IN THE HOOD, QUICK LOADING, LIGHTER FRAMES, SOUNDS THAT MATTER FIRST =================
# --- what the hide is: how bloody, how much stone, how much fur
r("seed:{value:Math.random()}}","seed:{value:Math.random()},hide:{value:V(1,0,0)}}")
r("uniform float dis,ice,hit,cold,wnd,seed;","uniform float dis,ice,hit,cold,wnd,seed;uniform vec3 hide;")
r("*(1.-.6*vMet)*step(.01,zF+zC);","*(1.-.6*vMet)*step(.01,zF+zC)*hide.x;")
r("zW=max(zW,max(bl*.45,wn));","""if(hide.y>0.){float ck=zq.g;b*=(.45+.95*zq.a)*(.6+.75*zq.r);b=mix(b,vec3(.012,.011,.014),ck*.85);b=mix(b,vec3(.05,.075,.035),smoothstep(.55,.8,lo)*.55);}
if(hide.z>0.){float fr=texture2D(zt,vec2((vOP.x+vOP.y)*7.,vOP.z*1.3-vOP.y*.9)+seed).r;b*=mix(1.,.28+1.45*fr,hide.z);zq.r=mix(zq.r,fr*1.7,hide.z);}
zW=max(zW,max(bl*.45,wn));""")
r("+.0034*zq.b*zC-.0022*zq.g*zF;","+.0034*zq.b*zC-.0022*zq.g*zF+hide.y*(.006*zq.r-.007*zq.g)+hide.z*.004*zq.r;")
r("roughnessFactor=mix(roughnessFactor,.95,zC*.7);","roughnessFactor=mix(roughnessFactor,.95,max(zC*.7,max(hide.y,hide.z)*.85));")
r("  z.body=put(G.body,0,0,0);\n","  z.body=put(G.body,0,0,0);m.fx.hide.value.set(type==='wolf'?.12:type==='hound'?.5:type==='garg'||type==='wraith'?0:W?.7:1,type==='garg'?1:0,dog?1:0);\n")
r("const WF=col('#8d9ba6',0,.55),WD=col('#3c4754',0,.55),WL=col('#d5dfe6',0,.4);","const WF=col('#8d9ba6',0,.12),WD=col('#3c4754',0,.12),WL=col('#d5dfe6',0,.1);")
r("const FUR=col('#3a2524',0,.75,.2),FUR2=col('#6a2f2a',0,.6,.7)","const FUR=col('#46302c',0,.4,.1),FUR2=col('#6a2f2a',0,.6,.6)")
# --- the gargoyle's own legs and hands, hewn from the same block
r("const claw=(b,arm)=>(x,y,z)=>{","const claw=(b,arm,hewn)=>(x,y,z)=>{")
r("GOLD,.006)}else{cut(ell(x,y,z,.02,-.17","GOLD,.006)}else if(hewn){add(ell(x,y,z,0,-.1,0,.062,.12,.055),b,.02);add(cap(x,y,z,0,-.05,-.05,0,-.16,-.12,.026,.004),GS2,.01)}else{cut(ell(x,y,z,.02,-.17")
r("const gargG={","""const ggL=(x,y,z)=>{add(cap(x,y,z,0,.03,0,.0,-.24,.06,.105,.062),GS);add(ell(x,y,z,.0,-.07,.03,.1,.14,.095),GS2,.03);add(cap(x,y,z,0,-.24,.06,0,-.43,-.07,.055,.04),GS,.02);add(cap(x,y,z,0,-.24,.09,0,-.2,.15,.03,.005),GS2,.012);add(cap(x,y,z,0,-.43,-.07,0,-.56,.0,.04,.04),GS,.02);for(let i=-1;i<2;i++){add(cap(x,y,z,0,-.555,.0,i*.055,-.57,.12,.034,.024),GS,.014);add(cap(x,y,z,i*.055,-.57,.12,i*.064,-.585,.185,.02,.004),PIT,.006)}add(cap(x,y,z,0,-.55,-.03,0,-.58,-.1,.025,.005),GS2,.01);cut(y+.6,null,.004)};
const gargG={""")
i=s.index("const gargG={");j=s.index("\n",i);g=s[i:j];assert g.count("fore:foreG[1],leg:legG")==1;s=s[:i]+g.replace("fore:foreG[1],leg:legG","fore:await lod(claw(GS,0,1),...FB,.0098),leg:await lod(ggL,[-.16,-.63,-.17],[.16,.16,.21],.0145)")+s[j:]
# --- a dead face inside the wraith's hood, that wails as it nears
r("add(ell(X,y,z,0,.02,.02,.085,.12,.08),PIT,.01);","headBase(x*1.06,y*1.06-.005,z*1.06+.012,0,WRB);")
r("const wrH=(x,y,z)=>{","const WRB=col('#c9d8cf');const wrH=(x,y,z)=>{")
r("m.opacity=.62;m.emissive.setHex(0x1c8f86);m.emissiveIntensity=.55;","m.opacity=.8;m.emissive.setHex(0x1c8f86);m.emissiveIntensity=.3;")
r("z.m.opacity=.66*z.fade;","z.m.opacity=.8*z.fade;z.fx.jaw.value=.15+.55*clamp((7-Math.hypot(z.pos.x-P.pos.x,z.pos.z-P.pos.z))/5,0,1)+.06*Math.sin(z.t*17);")
# --- load the coarse shapes, open the door, and carve the fine ones behind the title screen
r("function sculpt(fn,lo,hi,st,sway,fat=0){","function sculpt(...a){const g=sculptG(...a);let r;do r=g.next();while(!r.done);return r.value}\nfunction*sculptG(fn,lo,hi,st,sway,fat=0){")
r("F[x+y*sx[1]+z*sx[2]]=far?d:f(lo[0]+x*st,lo[1]+y*st,lo[2]+z*st)}\n","F[x+y*sx[1]+z*sx[2]]=far?d:f(lo[0]+x*st,lo[1]+y*st,lo[2]+z*st);if(X+5>=n[0]){bare=false;yield;bare=true}}\n")
r("  for(let z=0;z<n[2]-1;z++)for(let y=0;y<n[1]-1;y++)for(let x=0;x<n[0]-1;x++){","  for(let z=0;z<n[2]-1;z++,z%6||(yield))for(let y=0;y<n[1]-1;y++)for(let x=0;x<n[0]-1;x++){")
r("  for(let i=0;i<c;i++){const x=P[i*3],y=P[i*3+1],z=P[i*3+2];","  for(let i=0;i<c;i++){if(i%150===149){bare=false;yield;bare=true}const x=P[i*3],y=P[i*3+1],z=P[i*3+2];")
cutout("const lod=async(fn,lo,hi,st,sway)=>{","lod.n=0;","""const carve=[],lod=async(fn,lo,hi,st,sway)=>{const far=sculpt(fn,lo,hi,st*1.95,sway,.003),g=[far,far,sculpt(fn,lo,hi,st*3.3,sway,.007)];carve.push([g,()=>sculptG(fn,lo,hi,st*(isTouch?1.18:.95),sway)]);await load(Math.min(97,58+Math.round(++lod.n*1.5)));return g};
function finish(){ // a few milliseconds at a time
  const t=performance.now(),room=finish.now?1e9:mode==='play'?4:14;while(performance.now()-t<room){const j=carve[0];if(!j){finish.done=1;stock();return}j[2]=j[2]||j[1]();const r=j[2].next();if(!r.done)continue;carve.shift();const g=j[0];g[0]=r.value;if(g.then_)g.then_.forEach(f=>f());for(const z of zeds)z.lod=-1;for(const k in pool)for(const z of pool[k])z.lod=-1}setTimeout(finish,mode==='play'?16:4)}
""")
r("mk=(geo,x,y,z,p)=>{const g=geo[0].clone(),","mk=(geo,x,y,z,p)=>{const cut_=()=>{const g=geo[0].clone(),")
r("g.setAttribute('sway',new T.BufferAttribute(new Float32Array(n),1));const m=addM(g,st,p||q);","g.setAttribute('sway',new T.BufferAttribute(new Float32Array(n),1));return g};const m=addM(cut_(),st,p||q);(geo.then_=geo.then_||[]).push(()=>{const o=m.geometry;m.geometry=cut_();o.dispose()});")
r("setTimeout(stock,60);\n","setTimeout(finish,60);\n")
# one take of every sound first, then the variations
r("const t0=performance.now();for(const n in RECIPE){const b=BANK[n]||(BANK[n]=[]);while(b.length<RECIPE[n][0]){","const t0=performance.now();for(const all of[0,1])for(const n in RECIPE){const b=BANK[n]||(BANK[n]=[]);while(b.length<(all?RECIPE[n][0]:1)){")
# --- lighter shadows on phones: beyond arm's reach only the body and head are drawn into them
r("m.castShadow=l<2||m===z.body","m.castShadow=l<(isTouch?1:2)||m===z.body||isTouch&&l<2&&m===z.head")
# --- when a fight gets loud, your own sounds and the near ones win
r("if(!AC||live>34)return;","if(!AC||live>(o.p?26:44))return;")
r("if(v<.006)return;","if(v<.006||o.p&&live>14&&v<.05)return;")
r("window.gravewick={","window.gravewick={finish,gargG,SPELLS,")
# --- the first of each kind no longer stalls the picture: they are drawn once, far below ground, while the title is up
r("const carve=[],lod=","""const warm=(l=['zed','hound','caster','wraith','garg','boss','orb','ice'])=>{const t=l.shift();if(!t){warm.done=1;return}if(mode==='play'){warm.done=1;return}
  let z,g;if(t==='orb'||t==='ice'){g=t==='orb'?new T.Mesh(orbG,orbM(0xff8a2a)):addM(bladeG,crysM,scene);scene.add(g)}else{z=makeZed(t);g=z.g}const o=[];g.position.set(cam.position.x,-60,cam.position.z);g.traverse(m=>{o.push([m,m.frustumCulled]);m.frustumCulled=false});
  let n=0;const back=()=>{if(++n<3)return requestAnimationFrame(back);for(const[m,f]of o)m.frustumCulled=f;if(z){g.visible=false;pool[z.pk].push(z)}else scene.remove(g);setTimeout(()=>warm(l),30)};requestAnimationFrame(back)};
const carve=[],lod=""")
r("if(!j){finish.done=1;stock();return}","if(!j){finish.done=1;stock();warm();return}")
r("window.gravewick={","window.gravewick={warm,")
r("cut(ell(X,y,z,0,.02,.1,.135,.18,.16),SHR2,.015);","cut(ell(X,y,z,0,.01,.1,.142,.19,.12),col('#0b1a1c',0,0,0,1),.012);")
