# ================= NOTHING BRIGHT BETWEEN YOU AND THEM, AND NO ROUND THAT DRAGS =================
# sparks fade as they near your face instead of swelling into a white cloud
r("uniforms:{h:{value:600}},vertexShader:'attribute float size;attribute vec3 color;varying vec3 c;uniform float h;void main(){c=color;vec4 m=modelViewMatrix*vec4(position,1.);gl_PointSize=size*h/max(.3,-m.z);",
  "uniforms:{h:{value:600},hr:uHr},vertexShader:'attribute float size;attribute vec3 color;varying vec3 c;uniform float h,hr;void main(){vec4 m=modelViewMatrix*vec4(position,1.);float f=smoothstep(.4,3.5,-m.z);c=color*mix(mix(.25,1.,f),mix(.06,.6,f),hr);gl_PointSize=min(size*h/max(.3,-m.z),h*mix(.09,.055,hr));")
# a bolt leaves the staff small and dim and opens up as it flies, so it never hides what it was thrown at
r("g.position.copy(o);scene.add(g);shots.push({id,g,p:g.position,","const gl_=g.children.filter(q=>q.isSprite).map(q=>[q,q.scale.x]);g.position.copy(o);scene.add(g);shots.push({id,g,gl:gl_,p:g.position,")
r("    s.p.addScaledVector(d,end);if(!s.fuse||","    s.p.addScaledVector(d,end);{const q=s.p.distanceTo(P.pos),k=Math.min(1,(S.hor?.12:.35)+q/(S.hor?9:5));for(const[a,z0]of s.gl){a.scale.setScalar(z0*(.35+.65*k));a.material.opacity=k}}if(!s.fuse||")
# Horror: the last one or two do not wander. after a while they scream and come running
r("  unjam(dt);\n","""  unjam(dt);
  if(S.hor){const L=!S.toSpawn&&!S.boss&&!(S.gap>0)?zeds.filter(z=>!z.dead):[];if(L.length&&L.length<3&&L.every(z=>!z.big)){if((S.lastT=(S.lastT||0)+dt)>14)for(const z of L)if(!z.mad&&z.state==='chase'&&!z.air&&!(z.rise>0)&&z.type!=='wraith'){z.mad=1;z.stalk=z.held=false;z.eye.visible=true;z.jo=1.6;play('screech',{p:z.pos,v:1.2,rate:.85,wet:.6,gap:0})}}else S.lastT=0}
""")
r("z.legR=z.armR=z.nt=0;","z.legR=z.armR=z.nt=0;z.mad=0;")
r("  const sp=z.speed*(S.rush>0","  const sp=(z.mad?Math.max(z.speed,z.crawl?4.2:4.7):z.speed)*(S.rush>0")
# a gargoyle that misses skids round to where you can see it, instead of lying at the edge of your view
r("z.gy=Math.max(groundAt(nx,nz),Math.min(z.gy,P.fy+.3));crash(z);return true}","z.gy=Math.max(groundAt(nx,nz),Math.min(z.gy,P.fy+.3));crash(z);z.sk=.32;return true}")
r("function foldWings(z,dt){","""function skid(z,dt){z.sk-=dt;const a=Math.atan2(P.pos.x-z.pos.x,P.pos.z-z.pos.z)-P.yaw,e=Math.atan2(Math.sin(a),Math.cos(a));if(Math.abs(e)<.55)return;const d=Math.max(1.7,z.pos.distanceTo(P.pos)),b=P.yaw+e-Math.sign(e)*Math.min(Math.abs(e)-.5,dt*4.5),x=P.pos.x-Math.sin(b)*d,y=P.pos.z-Math.cos(b)*d;if(solidAt(x,y,z.pos.y)||Math.abs(groundAt(x,y)-z.pos.y)>.4){z.sk=0;return}z.pos.x=x;z.pos.z=y;if(Math.random()<dt*50)puff(V(x,z.pos.y+.1,y),0xa8a4a8,2,2,.12,.5,6,1)}
function foldWings(z,dt){if(z.sk>0)skid(z,dt);""")
