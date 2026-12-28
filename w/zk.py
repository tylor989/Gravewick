# ================= WHAT LOOKED FLAT =================
# Winterhold in Horror: the far mountains, the snowfields and the tall windows go dark with everything else
r("side:T.DoubleSide,fog:false}));m.frustumCulled=false;world.add(m)};mt(","side:T.DoubleSide,fog:false}));m.frustumCulled=false;dimM.push([m.material,new T.Color(1,1,1),new T.Color(.05,.062,.09)]);world.add(m)};mt(")
r("const frostM=new T.MeshBasicMaterial(","const dimM=[],frostM=new T.MeshBasicMaterial(")
r("\nfunction stepGloom(dt,t){\n","\nfunction stepGloom(dt,t){\n  for(const[m,a,b,e]of dimM){m.color.copy(a).lerp(b,gloom);if(e)m.emissiveIntensity=e[0]+(e[1]-e[0])*gloom}\n")
# embers: some black, some nearly out, a few white hot, and they breathe
r("[new T.IcosahedronGeometry(1,0),'#ffffff',x-1.0+","[new T.IcosahedronGeometry(1,0),['#5c1206','#c8380c','#1c0a07','#ff9a3a','#7a1c08','#e85a16','#240c08'][i%7],x-1.0+")
r("new T.MeshStandardMaterial({color:0x2a100a,emissive:0xff4a10,emissiveIntensity:1.5,roughness:1,flatShading:true}),null,false);glow(0xff7a2a,2.2,null,.5)","new T.MeshBasicMaterial({vertexColors:true}),null,false);coal.onBeforeRender=()=>{const q=uT.value;coal.material.color.setScalar(1.25+.3*Math.sin(q*1.7)+.15*Math.sin(q*4.3))};glow(0xff5a1a,1.5,null,.2)")
# stone on turned blocks was smeared into stripes: read the way each block really faces
r("wq=instanceMatrix*wq;\n#endif\nwq=modelMatrix*wq;vWq=wq.xyz;vec3 an=abs(normal);vUv=(an.x>.5?wq.zy:an.z>.5?wq.xy:wq.xz)*.25;",
  "wq=instanceMatrix*wq;\n#endif\nwq=modelMatrix*wq;vWq=wq.xyz;vec3 an=normal;\n#ifdef USE_INSTANCING\nan=mat3(instanceMatrix)*an;\n#endif\nan=normalize(abs(mat3(modelMatrix)*an));vUv=(an.x>.6?wq.zy:an.z>.6?wq.xy:wq.xz)*.25;")
# ice you can see into: deep blue at the heart, veins and trapped frost, bright only along its edges
r("emissive:0x1f6aa0,emissiveIntensity:.55,roughness:.08,flatShading:true,envMapIntensity:2.2,transparent:true,opacity:.86});","""emissive:0x1f6aa0,emissiveIntensity:.5,roughness:.14,flatShading:true,envMapIntensity:1.15,transparent:true,opacity:.9});
crysM.onBeforeCompile=s=>{s.uniforms.dt={value:noiseT};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vIp;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvec4 ip=vec4(transformed,1.);\\n#ifdef USE_INSTANCING\\nip=instanceMatrix*ip;\\n#endif\\nvIp=(modelMatrix*ip).xyz;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vIp;uniform sampler2D dt;float iv;').replace('#include <color_fragment>',`#include <color_fragment>
{vec2 q=vec2(vIp.x+vIp.z,vIp.y);float a=texture2D(dt,q*vec2(.42,.07)).b,b=texture2D(dt,q*vec2(.9,.33)+.3).b,v=1.-smoothstep(.0,.035,abs(texture2D(dt,q*vec2(.3,.12)+.7).b-.5));
vec3 n=normalize(cross(dFdx(vViewPosition),dFdy(vViewPosition)));float f=pow(1.-abs(dot(n,normalize(vViewPosition))),2.);
iv=clamp(smoothstep(.38,.68,a)*.6+smoothstep(.55,.75,b)*.35,0.,1.);diffuseColor.rgb*=mix(vec3(.1,.24,.4),vec3(.62,.8,.92),iv)+f*.35+v*.3;diffuseColor.a*=mix(.86,1.,iv);iv=.35+.9*iv+v*.7;}`).replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\\ntotalEmissiveRadiance*=iv;')};""")
r("moon.intensity=1.55*","moon.intensity=(mapId?1.3:1.55)*",2)
r("\nfunction stepGloom(dt,t){\n  for(","\nfunction stepGloom(dt,t){\n  crysM.emissiveIntensity=.5-.42*gloom;for(")
# snow drifts along the edge of the ice, instead of a ruled line
r("    if(icy[i])ice.push([X,.004+y,Z]);","    if(icy[i])for(const[a,b]of D4){const u=x+a,v=z+b,kk=K(u,v);if(kk!==FLOOR&&kk!==PROP||icy[I(u,v)]||isStair(u,v)||Math.abs(fh[I(u,v)]-y)>.1)continue;for(let n=0;n<4;n++)drift.push([X+a*rnd(.8,1.25)+(b?-.8+n*.53:0),y-.035,Z+b*rnd(.8,1.25)+(a?-.8+n*.53:0),0,rnd(6),0,rnd(.4,.75),rnd(.06,.11),rnd(.3,.55)])}\n    if(icy[i])ice.push([X,.004+y,Z]);")
# pines with drooping branches that carry the snow
r("""const pineG=(()=>{const o=[[cyl(.14,.2,1.2,6),'#2c1a11',0,.5,0]];for(let i=0;i<5;i++){const r=1.5-i*.27,y=1.2+i*.92;o.push([cyl(.05,r,1.35,8),i%2?'#16303a':'#1b3a40',0,y,0,0,i],[cyl(.03,r*.82,.8,8),SNOW,0,y+.36,0,0,i+.4])}return bake(o)})();""",
"""const pineOf=(tiers,br,far)=>{const P=[],N=[],K=[],sn=new T.Color(SNOW),gr=[new T.Color('#16342f'),new T.Color('#1f4238'),new T.Color('#0f2624')],dk=new T.Color('#070f10'),add=g=>{const q=g.index?g.toNonIndexed():g;for(const[a,o]of[['position',P],['normal',N],['color',K]])o.push(...q.attributes[a].array)};
  add(bake([[cyl(.05,.2,5.2,6),'#2c1a11',0,2.4,0]]));
  for(let i=0;i<tiers;i++){const u=i/(tiers-1),r=1.62*Math.pow(1-u,.85)+.16,y=.95+u*4.5,h=.75+.35*(1-u),M=br*2,p=[],k=[],x=[],tw=i*1.7,pt=(a,q,Y,c)=>{p.push(Math.sin(a)*q,Y,Math.cos(a)*q);k.push(c.r,c.g,c.b)},len=Array.from({length:br},()=>rnd(.82,1.14));
    pt(0,0,y+h,gr[0]);for(let j=0;j<M;j++){const a=tw+j/M*6.2832,o=j%2===0;pt(a,r*(o?.6:.42),y+h*(o?.42:.3),C.copy(gr[j%3]).lerp(sn,o?rnd(.3,.8):rnd(0,.12)))}
    for(let j=0;j<M;j++){const a=tw+j/M*6.2832+rnd(-.05,.05),o=j%2===0,l=o?len[j>>1]:.55;pt(a,r*l,y-(o?.3*r*l:-.02),C.copy(gr[(j+i)%3]).lerp(sn,o?rnd(0,.25):0))}
    for(let j=0;j<M;j++){const a=1+j,b=1+(j+1)%M;x.push(0,a,b,a,a+M,b,b,a+M,b+M)}
    if(!far){const n0=p.length/3;pt(0,0,y+.12,dk);for(let j=0;j<M;j++){const q=1+M+j;p.push(p[q*3],p[q*3+1]-.01,p[q*3+2]);k.push(dk.r,dk.g,dk.b)}for(let j=0;j<M;j++)x.push(n0,n0+1+(j+1)%M,n0+1+j)}
    const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(k,3));g.setIndex(x);g.computeVertexNormals();add(g)}
  const o=new T.BufferGeometry();for(const[a,v]of[['position',P],['normal',N],['color',K]])o.setAttribute(a,new T.Float32BufferAttribute(v,3));return o};
const pineG=pineOf(8,9),pineF=pineOf(5,6,1);""")
r("}inst(pineG,mat,pines,false);","}inst(pineF,mat,pines,false);")
# the cold creeping in at the edge of your eyes: in Horror it is dark, not a pale fog
r("#hurt{position:absolute;inset:0;","body.dread #frost{background:radial-gradient(#0000 40%,#1c3a5299 78%,#6f93ad 125%)}#hurt{position:absolute;inset:0;",1)
r("vec3(.5,.6,.74),sn*COLD)","vec3(.42,.52,.67),sn*COLD)")
r("const pineG=pineOf(","dimM.push([frostM,new T.Color(1,1,1),new T.Color(.2,.24,.3)]);const pineG=pineOf(")

# ================= A PHONE HELD SIDEWAYS =================
# fill the whole glass, and keep every button and number clear of the notch and the home bar
r('content="width=device-width,initial-scale=1">','content="width=device-width,initial-scale=1,viewport-fit=cover">\n<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Gravewick"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="theme-color" content="#0a0406">')
r(":root{color-scheme:dark;",":root{--st:env(safe-area-inset-top,0px);--sr:env(safe-area-inset-right,0px);--sb:env(safe-area-inset-bottom,0px);--sl:env(safe-area-inset-left,0px);color-scheme:dark;")
r("</style>\n</head>","""#hud{inset:var(--st) var(--sr) var(--sb) var(--sl)}#hud :is(#frost,#hurt),#hud::after{inset:calc(-1*var(--st)) calc(-1*var(--sr)) calc(-1*var(--sb)) calc(-1*var(--sl))}
#hud>:is(.cross,.from){top:calc(50% + (var(--sb) - var(--st))/2);left:calc(50% + (var(--sr) - var(--sl))/2)}
#touch button{translate:calc(-1*var(--sr)) calc(-.6*var(--sb))}#touch [data-k=pause]{translate:var(--sl) calc(-.6*var(--sb))}
.screen{border:0 solid #0000;border-width:var(--st) var(--sr) var(--sb) var(--sl);background-origin:border-box}
#home{font-size:15px;opacity:.85;margin:14px 0 0!important}#home button{min-height:32px;padding:0 10px;margin-left:8px;font-size:14px}
</style>
</head>""")
r('  <ul class="keys" id="keys"></ul>\n','  <ul class="keys" id="keys"></ul>\n  <p id="home" hidden></p>\n')
# from the Home Screen it opens with no browser bars. a phone keeps that copy's saves apart from Safari's, so the address carries your souls and your run across the first time
r("const store={","""const WEB=/github\\.io$/.test(location.hostname);
{const m=/^#s=([\\w-]+)$/.exec(location.hash);if(m){try{if(!localStorage.getItem('gravewick.souls')){const o=JSON.parse(decodeURIComponent(escape(atob(m[1].replace(/-/g,'+').replace(/_/g,'/')))));for(const k in o)if(/^\\w{1,12}$/.test(k)&&typeof o[k]==='string'&&o[k].length<2e4)localStorage.setItem('gravewick.'+k,o[k])}}catch{}try{history.replaceState(null,'',location.pathname)}catch{}}}
const carry=()=>{const o={};for(const k of Object.keys(localStorage))if(k.startsWith('gravewick.')&&k!=='gravewick.nohome')o[k.slice(10)]=localStorage.getItem(k);return'#s='+btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\\+/g,'-').replace(/\\//g,'_').replace(/=+$/,'')};
const store={""")
r("function toTitle(){","""function homeHint(){const e=$('home');if(!WEB||!/iP(hone|ad|od)/.test(navigator.userAgent)&&!(navigator.maxTouchPoints>1&&/Mac/.test(navigator.platform))||navigator.standalone||store.get('nohome',0))return;e.hidden=false;e.innerHTML='To play full screen, tap Share, then Add to Home Screen. Your souls and saved run come with you.<button class="quiet">Hide</button>';e.lastChild.onclick=()=>{store.set('nohome',1);e.hidden=true;try{history.replaceState(null,'',location.pathname)}catch{}}}
function homeLink(){if(!$('home').hidden)try{history.replaceState(null,'',carry())}catch{}}
if(WEB&&'serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});
// a phone on a controller gets no touches, so it would dim and lock in the middle of a round
let wake=null;async function awake(){if(mode!=='play'||document.hidden||wake&&!wake.released)return;try{wake=await navigator.wakeLock.request('screen')}catch{}}
// the controller shakes when the picture does, and beats with your heart
let rmP=0,rmT=0;function rumble(s,w,ms){if(!padOn||performance.now()<rmT&&s<rmP)return;rmP=s;rmT=performance.now()+ms;try{const g=navigator.getGamepads()[pad.index],v=g&&(g.vibrationActuator||g.hapticActuators&&g.hapticActuators[0]);if(v&&v.playEffect)v.playEffect('dual-rumble',{duration:ms,strongMagnitude:Math.min(1,s),weakMagnitude:Math.min(1,w)}).catch(()=>{});else if(v&&v.pulse)v.pulse(Math.min(1,Math.max(s,w)),ms)}catch{}}
let shkWas=0;function stepRumble(){const s=mode==='play'?S.shake:0;if(s>shkWas+.04)rumble(.25+s*1.4,.2+s,120+s*500);shkWas=s}
function toTitle(){""")
r("const show=m=>{mode=m;","const show=m=>{mode=m;if(m==='play')awake();if(m==='title')homeLink();")
r("else if(AC&&mode!=='pause')AC.resume()});","else{if(AC&&mode!=='pause')AC.resume();awake()}});")
r("function stepPad(dt){\n","function stepPad(dt){\n  stepRumble();")
r("S.hb2=.62+k*.6;play('heart',","S.hb2=.62+k*.6;rumble(.34-.22*k,0,90);play('heart',")
r("show('title');askDread();requestAnimationFrame(frame);","homeHint();show('title');askDread();requestAnimationFrame(frame);")
r('<meta name="theme-color"','<script>/github\\.io$/.test(location.hostname)&&document.head.insertAdjacentHTML("beforeend",\'<link rel="manifest" href="app.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">\')</script><meta name="theme-color"')
