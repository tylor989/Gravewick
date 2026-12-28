# ================= UNDER THE ICE =================
# two of every eight floorboards were blank: the noise ran off the end of its table
r("a=NV[y0+x0],b=NV[y0+x1],c=NV[y1+x0],d=NV[y1+x1];return","a=NV[y0+x0&65535],b=NV[y0+x1&65535],c=NV[y1+x0&65535],d=NV[y1+x1&65535];return")
# the ice is clear where it is not cracked or snowed over, and there is black water under it
r("iceFM.onBeforeCompile=s=>{","iceFM.transparent=true;iceFM.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\\n{float cl=1.-smoothstep(.12,.42,diffuseColor.g),vd=length(vViewPosition),ca=abs(dot(normalize(vViewPosition),normalize(vNormal)));diffuseColor.a=1.-.8*cl*smoothstep(.1,.42,ca)*(1.-smoothstep(10.,17.,vd));}');")
r("const coldM=worldM(","const bedM=new T.MeshBasicMaterial({color:0x04233a,fog:false}),coldM=worldM(")
r("inst(fg,iceFM,ice,false);","inst(fg,iceFM,ice,false).renderOrder=-9;{for(const[x,z,w,h,y]of[[34,60,20,16,-1.45],[34,15,16,10,-1.45],[10,59,12,22,-.5]]){const m=new T.Mesh(new T.PlaneGeometry(w,h).rotateX(-Math.PI/2),bedM);m.position.set(OX*2+x,y+fh[I(OX+(x>>1),z>>1)]*(x>12),z);world.add(m)}}")
r("p.setXYZ(i,x,o<-2?-.6:","p.setXYZ(i,x,o<-2.5?-1.6:o<-2?-.6:")
# and people in the water, palms against the underside. in Horror one of them keeps under your feet
r("function poseBody(G,back){","function poseBody(G,back,up){")
r("const u=put(G.up,i?.285:-.285,1.47,0,w,back?-.25:-2.6+i*1.9,(i?1:-1)*(back?.7-i*.3:.35));put(G.fore,0,-.355,0,u,-.5,0,i?1:-1)","const u=put(G.up,i?.285:-.285,1.47,0,w,up?-1.45-i*.12:back?-.25:-2.6+i*1.9,(i?1:-1)*(up?.24:back?.7-i*.3:.35));put(G.fore,0,-.355,0,u,up?-.18:-.5,0,i?1:-1)")
r("w,.1,back?.55:-.7);","w,up?-.12:.1,up?.12:back?.55:-.7);")
r("function layBodies(c,X,Z,st){","""const under=[];let underM=null;
function sinkBodies(){if(under.length)return;underM=zedMat();underM.side=T.DoubleSide;underM.fx.wnd.value=.25;underM.color.setRGB(.8,1.15,1.35);const G=[poseBody(wGeo[0],true,true),poseBody(wGeo[2%wGeo.length],true,true)],X=OX*2+34;
  for(const[x,z,a,i]of[[4.6,2.2,.7,0],[-5,1.2,-.9,1],[-3.4,-3,2.4,0],[3.6,-3.2,3.9,1],[-3.4,-45,1.2,0],[3.2,-44.4,-1.4,1]]){const m=new T.Mesh(G[i],underM);m.receiveShadow=true;WORLDS[1].add(m);under.push({m,x:X+x,z:60+z,a,y:fh[I(OX+17,60+z>>1)]*(z<-30),ph:x*3})}}
const underAt=(u,t)=>{const s=Math.sin(u.a),c=Math.cos(u.a),k=.05*Math.sin(t*.8+u.ph);u.m.position.set(u.x+s*1.3,u.y-1.24+k*.4,u.z+c*1.3);u.m.rotation.set(0,u.a+k*.6,k*.8)};
function stepUnder(dt,t){if(!mapId||pitOn||!under.length)return;bedM.color.setHex(0x04233a).multiplyScalar(1-.93*gloom);const w=under[0],cx=OX*2+34,near=S&&S.hor&&mode==='play'&&Math.hypot(P.pos.x-cx,P.pos.z-60)<11;
  if(near){let x=P.pos.x-cx,z=P.pos.z-60;const e=Math.hypot(x/6.2,z/4.2);if(e>1){x/=e;z/=e}const dx=cx+x-w.x,dz=60+z-w.z,d=Math.hypot(dx,dz);w.sp=(w.sp||0)+((d>.5?1.25:0)-(w.sp||0))*Math.min(1,dt*1.5);if(d>.05){w.x+=dx/d*Math.min(d,w.sp*dt);w.z+=dz/d*Math.min(d,w.sp*dt);let q=Math.atan2(-dx,-dz)-w.a;q=((q%6.2832)+9.4248)%6.2832-3.1416;if(d>.4)w.a+=q*Math.min(1,dt*1.4)}
    w.kn=(w.kn===undefined?4:w.kn)-dt;if(w.kn<0&&e<1.05&&d<1.1&&P.fy<.3){w.kn=rnd(9,17);const p=V(w.x,0,w.z);for(let i=0;i<3;i++)play('thud',{p,v:.75-.1*i,rate:.62,wet:.35,at:i*.42,gap:0});play('crack',{p,v:.3,rate:.5,wet:.5,at:.9,gap:0});if(!calm)S.shake=Math.max(S.shake,.08)}}
  for(const u of under)if(u.m.visible=Math.hypot(u.x-cam.position.x,u.z-cam.position.z)<18)underAt(u,t)}
function layBodies(c,X,Z,st){""")
r("function stepSaints(dt,t){if(pitOn)return;","function stepSaints(dt,t){if(pitOn)return;stepUnder(dt,t);")
r("window.gravewick={","window.gravewick={under,sinkBodies,")
r("finish.done=1;stock();warm();return","finish.done=1;stock();sinkBodies();warm();return")
# now and then a gargoyle hung behind a belfry post for good. kept waiting, it swings wider until it has a clear line
r("off=Math.sin(z.t*.8+z.side)*.24+","off=Math.sin(z.t*.8+z.side)*(z.cool<-1?Math.min(1.1,.24-(z.cool+1)*.5):.24)+")
r("const seen=Math.abs(wrap(cur-front))<.5;","const seen=Math.abs(wrap(cur-front))<(z.cool<-2?1:.5);")
