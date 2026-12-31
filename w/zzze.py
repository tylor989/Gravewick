# A straining computer gives up triangles too small to see before it gives up sharpness; contact shading for a third of the price
r("l=cd<Q.lod&&(z.big||z.fine||zeds.length<5)?0:cd<Q.lod+5?1:2;","tight=!isTouch&&eco>0,ce=tight?cd*lodK:cd,l=(tight?cd<3.3:cd<Q.lod)&&(z.big||z.fine||zeds.length<(tight?3:5))?0:ce<(tight?6.4:Q.lod+5)?1:2;")
r("const n=eco>2?3:4;","const n=eco&&!isTouch?2:4;lodK=RT?1080/RT.H:1;")
r("const fineN=[];let fineT=0;","const fineN=[];let fineT=0,lodK=1;")
r("if(a<=.0195){","if(a<=.018){")
# eight looks instead of twelve, never far apart on the screen, then smoothed at half size instead of full
r("for(int i=0;i<12;i++){float r=(float(i)+.6)/12.,g=float(i)*2.4+h;vec2 o=vec2(cos(g),sin(g))*r*.75/(p.z*th)*.5;","vec2 R_=min(.375/(p.z*th),vec2(.16));for(int i=0;i<8;i++){float r=(float(i)+.6)/8.,g=float(i)*2.4+h;vec2 o=vec2(cos(g),sin(g))*r*R_;")
r("1.-a*.075)","1.-a*.1125)")
r("s+=e.r*k;w+=k;}gl_FragColor=vec4(s/w);}`,\n  {blending","s+=e.r*k;w+=k;}gl_FragColor=vec4(s/w,z,0.,1.);}`);\nconst aoC=pass('a',`uniform sampler2D a;void main(){gl_FragColor=vec4(texture2D(a,u).r);}`,\n  {blending")
r("draw(aoB,m,{a:RT.ao.texture,px:px(RT.ao)})","draw(aoB,RT.ao2,{a:RT.ao.texture,px:px(RT.ao)});draw(aoC,m,{a:RT.ao2.texture})")
r("ao:half(W/2,H/2),","ao:half(W/2,H/2),ao2:half(W/2,H/2),")
r("for(const k of['main','ao','ldr','ray'])","for(const k of['main','ao','ao2','ldr','ray'])")
# the simpler heads swallowed the lit eyes: they are brought out to the face that is showing
r("const pool={fiend:[]},BIG=","""// how far a point on the front of a head lies under its skin
const under_=(g,x,y,z)=>{const p=g.attributes.position.array,ix=g.index&&g.index.array,n=ix?ix.length:p.length/3;let m=-9;for(let i=0;i<n;i+=3){const a=(ix?ix[i]:i)*3,b=(ix?ix[i+1]:i+1)*3,c=(ix?ix[i+2]:i+2)*3,ax=p[a]-x,bx=p[b]-x,cx=p[c]-x;if(ax>0&&bx>0&&cx>0||ax<0&&bx<0&&cx<0)continue;const ay=p[a+1]-y,by=p[b+1]-y,cy=p[c+1]-y;if(ay>0&&by>0&&cy>0||ay<0&&by<0&&cy<0)continue;const D=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay);if(Math.abs(D)<1e-12)continue;const u=(bx*cy-cx*by)/D,v=(cx*ay-ax*cy)/D,w=1-u-v;if(u<-.01||v<-.01||w<-.01)continue;m=Math.max(m,u*p[a+2]+v*p[b+2]+w*p[c+2])}return m-z};
function eyeOut(z,l){const h=z.head,G=h&&h.userData.g,e=z.eye;if(!G||!e||!e.geometry)return;if(!l){e.position.z=0;return}
  const g=G[l],c=g.userData.eo||(g.userData.eo={}),k=e.geometry.uuid+(G[0]===G[1]?'':'f');if(c[k]===undefined){const q=e.geometry.attributes.position,s=[[0,0,-9,0],[0,0,-9,0]];for(let i=0;i<q.count;i++){const o=s[q.getX(i)>0?1:0];o[0]+=q.getX(i);o[1]+=q.getY(i);o[2]=Math.max(o[2],q.getZ(i));o[3]++}
    let d=0;for(const o of s)if(o[3]){const x=o[0]/o[3],y=o[1]/o[3];if(G[0]!==G[1]&&under_(G[0],x,y,o[2])>.004)continue;d=Math.max(d,under_(g,x,y,o[2])+.004)}c[k]=clamp(d,0,.07)}e.position.z=c[k]}
const pool={fiend:[]},BIG=""")
r("if(l!==z.lod){z.lod=l;","if(l!==z.lod||z.tg!==tight){z.lod=l;z.tg=tight;eyeOut(z,l);")
r("window.gravewick={","window.gravewick={eyeOut,")
# those behind wear a skin worked out from one side instead of three
r("m=zedMat(),z={type,pk,dog,g,m,fx:m.fx,parts:[],lod:-1},put=(geo,x,y,zz,par)=>{const o=addM(geo[1],m,par||g)","m=zedMat(),z={type,pk,dog,g,m,fx:m.fx,parts:[],lod:-1,ml:isTouch||!/^(zed|caster|bloat)$/.test(type)?null:Object.assign(stuff({def:'SCULPT ZED LITE',fx:m.fx,rough:.8}),{userData:m.userData,color:m.color,side:T.DoubleSide})},put=(geo,x,y,zz,par)=>{const o=addM(geo[1],m,par||g)")
r("z.tg=tight;eyeOut(z,l);","z.tg=tight;eyeOut(z,l);if(z.ml){const q=tight&&l>1?z.ml:z.m;z.parts.forEach(o=>o.material=q)}")
r("z=makeZed(t);g=z.g}","z=makeZed(t);g=z.g;if(z.ml)z.parts[0].material=z.parts[1].material=z.ml}")
