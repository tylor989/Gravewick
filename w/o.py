# ================= POLISH: THE SAME PICTURE FOR LESS WORK =================
# --- a light behind a surface adds nothing, so neither it nor its shadow is worked out there
r("T.ShaderChunk.lights_fragment_begin=T.ShaderChunk.lights_fragment_begin.split('RE_Direct( directLight').join('if(directLight.visible)RE_Direct( directLight');",
"""{const F='dot(geometry.normal,directLight.direction)>0.';T.ShaderChunk.lights_fragment_begin=T.ShaderChunk.lights_fragment_begin.split('RE_Direct( directLight').join(`if(directLight.visible&&${F})RE_Direct( directLight`).split('bvec2( directLight.visible, receiveShadow )').join(`bvec2( directLight.visible&&${F}, receiveShadow )`)}
// phones: the same soft shadow edge from 9 looks at the map instead of 16
if(isTouch){const k=T.ShaderChunk.shadowmap_pars_fragment,a=k.indexOf('#elif defined( SHADOWMAP_TYPE_PCF_SOFT )'),b=k.indexOf('#elif defined( SHADOWMAP_TYPE_VSM )',a);if(a>0&&b>a)T.ShaderChunk.shadowmap_pars_fragment=k.slice(0,a)+`#elif defined( SHADOWMAP_TYPE_PCF_SOFT )
vec2 tx=1./shadowMapSize,q=shadowCoord.xy*shadowMapSize,f=fract(q),c=(floor(q)+.5)*tx;float z=shadowCoord.z;
#define SH(X,Y) texture2DCompare(shadowMap,c+vec2(X,Y)*tx,z)
vec3 wx=vec3(1.-f.x,1.,f.x);
shadow=(dot(vec3(SH(-1.,-1.),SH(0.,-1.),SH(1.,-1.)),wx)*(1.-f.y)+dot(vec3(SH(-1.,0.),SH(0.,0.),SH(1.,0.)),wx)+dot(vec3(SH(-1.,1.),SH(0.,1.),SH(1.,1.)),wx)*f.y)*.25;
`+k.slice(b)}""")
# --- phones: the sky's soft light comes from nine numbers instead of a dozen looks at a texture, for every pixel
r("envs=[],MOON=","envs=[],SHV=[],shU=Array.from({length:9},()=>V()),MOON=")
r("scene.fog=new T.FogExp2(0x47191f,.0175);","""if(isTouch){T.ShaderLib.physical.uniforms.shU={value:shU};let k=T.ShaderChunk.envmap_physical_pars_fragment;const A='textureCubeUV( envMap, worldNormal, 1.0 )',B='textureCubeUV( envMap, reflectVec, roughness )';
  if(k.includes(A)&&k.includes(B))T.ShaderChunk.envmap_physical_pars_fragment=k.replace(A,'vec4(shE(worldNormal,1.,1.),1.)').replace(B,'(roughness>.72?vec4(shE(reflectVec,1.15,1.4),1.):textureCubeUV( envMap, reflectVec, roughness ))').replace('#if defined( USE_ENVMAP )',`#if defined( USE_ENVMAP )
uniform vec3 shU[9];vec3 shE(vec3 n,float a,float b){return max(shU[0]+a*(shU[1]*n.y+shU[2]*n.z+shU[3]*n.x)+b*(shU[4]*n.x*n.y+shU[5]*n.y*n.z+shU[6]*(3.*n.z*n.z-1.)+shU[7]*n.x*n.z+shU[8]*(n.x*n.x-n.y*n.y)),vec3(0.));}`)}
scene.fog=new T.FogExp2(0x47191f,.0175);""")
r("  const eq=new T.DataTexture(a,w,h,T.RGBAFormat,T.FloatType);","""  {const L=Array.from({length:9},()=>V());let W=0;for(let y=0,i=0;y<h;y++)for(let x=0;x<w;x++,i+=4){const el=(y+.5)/h*Math.PI-Math.PI/2,az=(x+.5)/w*Math.PI*2-Math.PI,c=Math.cos(el),X=c*Math.cos(az),Y=Math.sin(el),Z=c*Math.sin(az);W+=c;[1,Y,Z,X,X*Y,Y*Z,3*Z*Z-1,X*Z,X*X-Y*Y].forEach((b,j)=>{b*=c;L[j].x+=a[i]*b;L[j].y+=a[i+1]*b;L[j].z+=a[i+2]*b})}
   L.forEach((v,j)=>v.multiplyScalar([1,3,3,3,15,15,1.25,15,3.75][j]/W*(j?j<4?.7:.33:1)));SHV.push(L);if(!cold)L.forEach((v,j)=>shU[j].copy(v))}
  const eq=new T.DataTexture(a,w,h,T.RGBAFormat,T.FloatType);""")
r("scene.environment=vm.environment=envs[i];","scene.environment=vm.environment=envs[i];SHV[i].forEach((v,j)=>shU[j].copy(v));")
# --- easing the picture back when a phone cannot keep up: real steps on every setting, and put back if they were no help (a battery saver holding at 30)
cutout("  if(mode==='play'&&raw<.12&&!document.hidden){ftm+=raw;","\n}\n","  if(mode==='play'&&raw<.12&&!document.hidden&&finish.done)ease(raw);")
r("function frame(now){","""let easeA=0,easeOff=0;
function ease(raw){
  ftm+=raw;if(++fn<50)return;const a=ftm/fn;ftm=fn=0;if(easeOff)return;if(a<=.0215){slow=0;return}if(++slow<2)return;slow=0;
  if(!eco)easeA=a;if(eco<3)eco++;else{easeOff=1;if(a<easeA*.93)return;eco=0}scl=(Q.ao?[1,.92,.92,.8]:[1,.88,.77,.67])[eco];size()}
function frame(now){""")
r("Q=QUALITY[n];scl=1;eco=0;","Q=QUALITY[n];scl=1;eco=easeOff=slow=0;")
r("window.gravewick={","window.gravewick={ease,get easing(){return[eco,scl]},")
