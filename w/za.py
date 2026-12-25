# ================= HORROR: THE DEAD LOOK DEAD =================
# they looked like glazed china: a lit outline round every edge, shiny skin, eyes like bulbs
r("uIce={value:0},","uIce={value:0},uHr={value:0},")
r("const zedMat=()=>{const fx={","const zedMat=()=>{const fx={hr:uHr,")
r("uniform float dis,ice,hit,cold,wnd,seed;","uniform float dis,ice,hit,cold,wnd,seed,hr;")
r("vec3 cl=b*(.62+1.35*zq.b)","fl=mix(fl,vec3(dot(fl,vec3(.34)))*vec3(1.,1.02,.9),hr*.6);fl*=mix(1.,.45+.75*zq.a,hr);\nvec3 cl=b*(.62+1.35*zq.b)")
# black sockets, and what ran out of them
r("b=mix(b,b*vec3(1.1,.75,.72),zW*.5);diffuseColor.rgb=b;}","""b=mix(b,b*vec3(1.1,.75,.72),zW*.5);
if(hr>0.&&vOP.z>.055&&abs(vOP.y)<.3&&hide.z<.5){vec2 e=vec2(abs(vOP.x)-.06,vOP.y-.024);float so=smoothstep(.05,.02,length(e*vec2(1.,1.15))),w=.011*(1.+(vOP.y-.02)*3.)*(.5+1.2*zq.r),ru=smoothstep(w+.005,w-.002,abs(e.x+.006*sin(vOP.y*60.+seed*9.)))*step(vOP.y,.02)*smoothstep(-.16-.05*sin(seed*7.+sign(vOP.x)),-.05,vOP.y);b*=1.-max(so*.97,ru*.9)*hr;}
diffuseColor.rgb=b;}""")
r(".replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>\n#ifdef ZED",".replace('#include <lights_fragment_end>',`#include <lights_fragment_end>\n#ifdef ZED\n{float wt=mix(1.,.1+.6*zW,hr);reflectedLight.indirectSpecular*=wt;reflectedLight.directSpecular*=mix(1.,.3+.8*zW,hr);}\n#endif`)\n  .replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>\n#ifdef ZED")
r("*rm*(1.-ice)+vec3(.12,.5,.8)*ice*(rm+.12)","*rm*(1.-ice)*(1.-.92*hr)+vec3(.12,.5,.8)*ice*(rm+.12)*(1.-.88*hr)")
r("diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.22,.5,.68)*(.5+dq.r),ice*.85);","diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.22,.5,.68)*(.5+dq.r),ice*mix(.85,.3,hr));")
# a point of light far back in the socket
r("eyeB=eyePair(.06,.026,.112,.0245,1),","eyeB=eyePair(.06,.026,.112,.0245,1),eyeH=eyePair(.06,.024,.113,.0105,1),")
r("z.fx.seed.value=Math.random();z.head.visible=true;","z.fx.seed.value=Math.random();z.head.visible=true;if(!z.dog)z.eye.geometry=S.hor?eyeH:eyeB;")
r("document.body.classList.toggle('dread',S.hor);$('brirow')","uHr.value=S.hor?1:0;document.body.classList.toggle('dread',S.hor);$('brirow')")
r("panes.push([gm,2.1,.5]);","panes.push([gm,2.1,.2]);")
r("panes.push([f.material,1,.35]);","panes.push([f.material,1,.15]);")
# ================= WHEN THE LANTERN FAILS, THEY MOVE =================
r("S.flkT=S.flk>0?rnd(24,55):.55;S.flk=S.flk>0?0:1}const f=S.flk>0?.45+.55*Math.max(0,Math.sin(S.time*47)*Math.sin(S.time*19)):1;","S.flkT=S.flk>0?rnd(26,55):1;S.flk=S.flk>0?0:1;if(S.flk)lampOut();else if(S.surge)lampBack()}const f=S.flk>0?(S.surge?(S.flkT>.8?.35+.65*Math.max(0,Math.sin(S.time*47)):0):.45+.55*Math.max(0,Math.sin(S.time*47)*Math.sin(S.time*19))):1;S.stare=Math.max(0,(S.stare||0)-dt);")
r("let lampF=1;\n","""let lampF=1;
const runners=()=>zeds.filter(z=>!z.dead&&z.state==='chase'&&!z.big&&!z.air&&!z.stalk&&!(z.rise>0)&&!(z.wake>0)&&z.type!=='wraith'&&z.pos.distanceTo(P.pos)<22);
function lampOut(){S.surge=S.round>1&&!(S.gap>0)&&!S.grab&&!S.down&&!S.boss&&!(S.out>0)&&!(S.halt>0)&&runners().length>0;if(!S.surge)return;S.hush=Math.max(S.hush||0,1.4);play('ember',{v:.35,rate:.7,gap:0})}
function lampBack(){S.surge=false;S.stare=.6;let n=0;for(const z of runners().sort((a,b)=>a.pos.distanceTo(P.pos)-b.pos.distanceTo(P.pos))){z.jo=1.3;if(n++<2)play('screech',{p:z.pos,v:.5,rate:.62,at:.5,wet:.5})}play('heart',{v:.9,wet:0,gap:0})}
""")
r("*(z.stun>0?0:z.slow>0?(z.type==='boss'?.7:.35):1),px=P.pos.x","*(z.stun>0?0:z.slow>0?(z.type==='boss'?.7:.35):1)*(S.hor&&!z.big&&!z.dog?S.surge&&S.flk>0&&z.pos.distanceTo(P.pos)>3.6?3:S.stare>0&&z.pos.distanceTo(P.pos)>2.2?0:1:1),px=P.pos.x")
r(".dread #pops{display:none}",".dread #pops{display:none}.dread #touch{opacity:.55}")
r("b=mix(b,vec3(.2,.012,.01)*(.35+1.1*zq.r),wn*(1.-.75*vMet));","b*=mix(1.,.62,zC*hr);b=mix(b,mix(vec3(.2,.012,.01),vec3(.092,.005,.006),hr)*(.35+1.1*zq.r),wn*(1.-.75*vMet));")
r("eyeH=eyePair(.06,.024,.113,.0105,1)","eyeH=eyePair(.06,.024,.112,.0135,1)")
r("uHr.value=S.hor?1:0;","uHr.value=S.hor?1:0;panes.skin.color.setRGB(...(S.hor?[.34,.52,.68]:[1,1,1]));")
r("const rodM=stuff({def:'SCULPT GOREY'","panes.skin=vmM;const rodM=stuff({def:'SCULPT GOREY'")
