# The card may skip what is hidden: a zombie's solid parts are painted from outside only and never cut, torn cloth, rags and hair keep both sides and their holes
r("if(vTear>.12&&zC>.5&&","#ifndef SOLID\nif(vTear>.12&&zC>.5&&")
r("<(vTear-.12)*.42)discard;","<(vTear-.12)*.42)discard;\n#endif")
r("#ifdef ZED\nif(c3>0.){float q","#ifdef ZED\nfloat bn=1.;\n#ifndef SOLID\nif(c3>0.){float q")
r("float bn=1.;if(dis>0.){bn=texture2D(dt,vWp.xz*.55+vWp.y*.37).b;if(bn<dis)discard;}","if(dis>0.){bn=texture2D(dt,vWp.xz*.55+vWp.y*.37).b;if(bn<dis)discard;}\n#endif")
r("const lgOf=(q,v)=>{","""// solid skin first, then all that has two sides or holes
const split=q=>{const a=q.attributes,ix=q.index&&q.index.array;if(!ix||!a.sway||!a.knd)return;const w=a.sway.array,nb=q.userData.nb||ix.length,A=new Uint32Array(ix.length);let n=0,e=ix.length;
  for(let i=ix.length-3;i>=0;i-=3){const x=ix[i],y=ix[i+1],z=ix[i+2];if(i>=nb||Math.max(w[x],w[y],w[z])>.004){e-=3;A[e]=x;A[e+1]=y;A[e+2]=z}else{A[n]=x;A[n+1]=y;A[n+2]=z;n+=3}}
  q.setIndex(new T.BufferAttribute(A,1));q.clearGroups();if(n<ix.length){if(n)q.addGroup(0,n,0);q.addGroup(n,ix.length-n,1)}};
const lgOf=(q,v)=>{split(q);""")
r("o=new Uint32Array(ix.length+X.length);for(const[k,z]of","o=new Uint32Array(ix.length+X.length);g.userData.nb=ix.length;for(const[k,z]of")
r("if(z.ml){const q=tight&&l>1?z.ml:z.m;z.parts.forEach(o=>o.material=q)}","")
r("const fineN=[];","""const solidOf=m=>{const d=Object.keys(m.defines).filter(k=>k!=='STANDARD'),s=Object.assign(stuff({def:d.join(' ')+' SOLID',fx:m.fx}),{userData:m.userData,color:m.color,roughness:m.roughness,metalness:m.metalness,envMapIntensity:m.envMapIntensity,side:T.FrontSide});return[s,m]};
// what each of them wears this frame: whole and at arm's length, the quick skin; coming apart, or in the way of the camera, the other
function wear(z){const M_=z.m;if(!M_||!M_.defines||!('ZED'in M_.defines)||M_.transparent||M_.onBeforeCompile!==patchStuff)return;const c=uC3.value,lite=z.ml&&z.tg&&z.lod>1,F=lite?z.ml:M_,cut=z.fx.dis.value>0||c>0&&z.pos.distanceTo(cam.position)<c*.86+2.4*Math.max(1,z.scale),k=lite?'wl':'wm',A=cut?0:z[k]||(z[k]=solidOf(F));for(const o of z.parts)o.material=cut?F:o.geometry.groups.length?A:A[0]}
const fineN=[];""")
r("const o=[];for(const z of zeds)for(const m of z.parts){const g=m.userData.g;if(","const o=[],w=[];for(const z of zeds)if(z.m)for(const m of z.parts){w.push(m,m.material);m.material=z.m;const g=m.userData.g;if(")
r("for(let i=0;i<o.length;i+=2)o[i].geometry=o[i+1]}}","for(let i=0;i<o.length;i+=2)o[i].geometry=o[i+1];for(let i=0;i<w.length;i+=2)w[i].material=w[i+1]}}")
r("if(z.ml)z.parts[0].material=z.parts[1].material=z.ml}","if(z.m.defines&&'ZED'in z.m.defines&&!z.m.transparent&&z.m.onBeforeCompile===patchStuff){z.wm=solidOf(z.m);z.parts[0].material=z.wm[0]}if(z.ml){z.wl=solidOf(z.ml);z.parts[1].material=z.ml;if(z.parts[2])z.parts[2].material=z.wl[0]}}")
r("function present(showHands){","function present(showHands){for(const z of zeds)wear(z);if(ghost&&ghost.z)wear(ghost.z);")
