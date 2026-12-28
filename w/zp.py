# ================= EYES =================
# far off they are two points of light. close, they are eyes, and they are on you
r("const eyePair=(X,Y,Z,R,k)=>{const P=[],K=[];","const eyePair=(X,Y,Z,R,k,th=1)=>{const P=[],K=[],N_=[],E_=[];")
r("c=Math.acos(clamp(z/R,-1,1)),v=","c=Math.acos(clamp(z/R,-1,1))/th,v=")
r("P.push(x+s*X,y+Y,z+Z);K.push(v,","N_.push(x/R,y/R,z/R);E_.push(s*X,Y,Z);P.push(x+s*X,y+Y,z+Z);K.push(v,")
r("g.setAttribute('color',new T.Float32BufferAttribute(K,3));return g},eyeMat=(c,k)=>{const m=basic(c,k);m.vertexColors=true;return m};","""g.setAttribute('color',new T.Float32BufferAttribute(K,3));g.setAttribute('en',new T.Float32BufferAttribute(N_,3));g.setAttribute('ec',new T.Float32BufferAttribute(E_,3));return g},eyeMat=(c,k)=>{const m=basic(c,k);m.vertexColors=true;m.onBeforeCompile=s=>{s.uniforms.uT=uT;s.uniforms.uHr=uHr;
  s.vertexShader='attribute vec3 en,ec;uniform float uT;varying vec3 vE,vG,vL;varying float vN;\\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
vec3 wc=(modelMatrix*vec4(ec,1.)).xyz,td=-(modelViewMatrix*vec4(ec,1.)).xyz;float dd=length(td);vec3 ld=normalize((vec4(td,0.)*modelViewMatrix).xyz);vN=1.-smoothstep(1.0,2.3,dd);float q=floor(uT*1.7+wc.x*.3);vec3 jt=vec3(fract(sin(q*12.9)*437.5)-.5,fract(sin(q*7.3)*917.2)-.5,0.)*.13+vec3(sin(uT*37.),cos(uT*31.),0.)*.012;
vE=en;vL=ld;vG=normalize(vec3(clamp(ld.xy,-.62,.62),max(.55,ld.z))+jt);`);
  s.fragmentShader='uniform float uHr,uT;varying vec3 vE,vG,vL;varying float vN;\\nfloat eh(vec2 p){return fract(sin(dot(p,vec2(12.99,78.23)))*43758.5);}float en2(vec2 p){vec2 i=floor(p),f=fract(p);f*=f*(3.-2.*f);return mix(mix(eh(i),eh(i+vec2(1,0)),f.x),mix(eh(i+vec2(0,1)),eh(i+1.),f.x),f.y);}\\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
if(vN>0.){vec3 n=normalize(vE),g=normalize(vG);float c=acos(clamp(dot(n,g),-1.,1.));vec3 u=normalize(cross(vec3(0.,1.,0.),g)),w=cross(g,u);float an=atan(dot(n,w),dot(n,u));
float vv=abs(en2(vec2(an*5.,c*5.))-.5)+abs(en2(vec2(an*13.+4.,c*9.))-.5)*.6;float vein=smoothstep(.26,.03,vv)*smoothstep(.45,.95,c);
vec3 sc=mix(vec3(.44,.36,.24),vec3(.4,.015,.01),vein);sc=mix(sc,vec3(.35,.03,.02),smoothstep(.75,1.35,c)*.85);
float fib=.6+.4*en2(vec2(an*16.,c*6.));vec3 ir=mix(vec3(.5,.5,.44),diffuse*.05,.45)*fib*smoothstep(.62,.5,c)+diffuse*.05*smoothstep(.34,.17,c);
vec3 e=mix(ir,sc,smoothstep(.56,.64,c));e*=mix(1.,.5,smoothstep(.12,.0,abs(c-.58)));e*=.12+.88*smoothstep(.62,.12,n.y+.18*abs(n.x))*smoothstep(-1.02,-.45,n.y-.2*abs(n.x));e*=smoothstep(.13,.19,c);
float li=(.18+.95*pow(max(0.,dot(n,normalize(vL+vec3(.25,.3,0.)))),1.4))*mix(1.1,.62,uHr);float sp=pow(max(0.,dot(n,normalize(vL+vec3(-.22,.34,.1)))),90.);
diffuseColor.rgb=mix(diffuseColor.rgb,e*li+vec3(1.5)*sp,smoothstep(0.,.75,vN));}`)};return m};""")
r("eyeH=eyePair(.06,.024,.112,.0135,1)","eyeH=eyePair(.06,.024,.109,.0175,1,.8)")
# a hit lights the flesh where it lands, in the colour of what landed; the rest of the body stays a body
r("hit:{value:0},cold:uIce,","hit:{value:0},hpt:{value:V()},hcol:{value:new T.Vector4()},cold:uIce,")
r("hit:{value:0},cold:{value:0},","hit:{value:0},hpt:{value:V()},hcol:{value:new T.Vector4()},cold:{value:0},")
r("uniform float dis,ice,hit,cold,wnd,seed,hr;","uniform float dis,ice,hit,cold,wnd,seed,hr;uniform vec3 hpt;uniform vec4 hcol;")
r("+vec3(1.,.42,.2)*hit*(.25+rm);","+vec3(1.,.42,.2)*hit*(.25+rm)*(1.-.9*hcol.w);\\nif(hit*hcol.w>.004){vec3 hv=-vViewPosition-(viewMatrix*vec4(hpt,1.)).xyz;float hl=dot(hv,hv);totalEmissiveRadiance+=hcol.rgb*hit*(1.9*exp(-hl*26.)+.5*exp(-hl*5.)+.14*rm);}")
r("z.fx.hit.value=S.hor?.3:1;reel(z,dmg);","z.fx.hit.value=S.hor?.5:1;if(z.fx.hpt&&z.type!=='garg'){const h=z.fx.hcol.value;if(o.at)z.fx.hpt.value.copy(o.at);else{z.fx.hpt.value.copy(chest(z));if(o.head)z.fx.hpt.value.y+=.6*z.scale}hitC.setHex(SPELLS[via]?SPELLS[via].col:0xff8a4a);h.set(hitC.r,hitC.g,hitC.b,1)}reel(z,dmg);")
r("function hurt(z,dmg,o={}){","const hitC=new T.Color();\\nfunction hurt(z,dmg,o={}){".replace('\\n','\n'))
r("hurt(h.z,s.dmg*.5,{head:h.head,quiet:true})","hurt(h.z,s.dmg*.5,{head:h.head,at,quiet:true})")
r("hurt(h.z,s.dmg*(s.burn&&h.z.stun>0?2.5:1),{head:h.head,","hurt(h.z,s.dmg*(s.burn&&h.z.stun>0?2.5:1),{head:h.head,at,")
r("Object.assign(z,{rose:true,","z.fx.hit.value=0;Object.assign(z,{rose:true,")
