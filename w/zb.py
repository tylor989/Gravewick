# ================= HORROR: THE WRAITH IS NO LONGER A BEDSHEET =================
# a black shroud with a long pale face in it, in place of a glowing sheet with sparkles
r("diffuseColor.rgb=b;}\n#endif","if(hr>0.&&hide.x+hide.y+hide.z<.01)b*=mix(1.5,.035,smoothstep(.3,.7,zC))*(.5+.9*zq.r);\ndiffuseColor.rgb=b;}\n#endif")
r("z.m.opacity=.8*z.fade;z.fx.jaw.value=.15+.55*clamp(","const hq=S.hor;z.m.opacity=(hq?.97:.8)*z.fade;z.m.emissiveIntensity=hq?.012:.3;z.gl.visible=!hq;z.head.scale.set(1,hq?1.3:1,1);z.fx.jaw.value=.15+(hq?.95:.55)*clamp(")
r("z.head.rotation.set(.1+Math.sin(z.t*1.1)*.1,Math.sin(z.t*.7)*.25,0);","z.head.rotation.set(.1+Math.sin(z.t*1.1)*.1,Math.sin(z.t*.7)*.25,hq?.32+(z.t%3.1<.3?Math.sin(z.t*70)*.28:0):0);")
r("if(Math.random()<dt*9)puff(V(z.pos.x+rnd(-.3,.3),z.pos.y+rnd(.2,1)","if(!hq&&Math.random()<dt*9)puff(V(z.pos.x+rnd(-.3,.3),z.pos.y+rnd(.2,1)")
r("puff(p,0x8ff5e2,30,3,.18,.8,-1);const","if(!S.hor)puff(p,0x8ff5e2,30,3,.18,.8,-1);else play('whisper',{p,v:.9,rate:.7,wet:.7});const")
# potions: dim and in their own colour, not white light bulbs
r("basic(p.col,1.5),b,false);addM(bake([[cyl(.1,.12,.2)","basic(p.col,1.5),b,false);panes.liq.push([lq.material,lq.material.color.clone()]);addM(bake([[cyl(.1,.12,.2)")
r("const g=glow(new T.Color(p.col),2.8,null,.34);","const g=glow(new T.Color(p.col),2.8,null,.34);panes.liq.push([g.material,g.material.color.clone(),.55]);")
r("const panes=[];","const panes=[];panes.liq=[];")
r("panes.skin.color.setRGB(","for(const[m,c,k=.11]of panes.liq)m.color.copy(c).multiplyScalar(S.hor?k:1);panes.skin.color.setRGB(")
