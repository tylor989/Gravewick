# ================= NO MORE ENDLESS ROUNDS, AND EVERYTHING LESS OFTEN =================
# a body only gets up where it can walk away. one shot in a window used to rise inside the wall and stay there, and the round never ended
r("if(z.rose||S.gap>0||S.down||!z.head.visible","if(z.rose||S.gap>0||S.down||flow[I(at(z.pos.x),at(z.pos.z))]<0||solidAt(z.pos.x,z.pos.z,z.pos.y)||!z.head.visible")
# and whatever the cause, one that gets nowhere for ten seconds comes back in through a window
r("z.far=dist>34?z.far+dt:0;","z.far=dist>34?z.far+dt:0;if(act||z.lu||S.down||z.stun>0||dist<2.6||z.type==='boss'||z.air||Math.hypot(z.pos.x-(z.nx??1e9),z.pos.z-(z.nz??1e9))>1.2){z.nx=z.pos.x;z.nz=z.pos.z;z.nt=0}else if((z.nt+=dt)>10&&!(clearLine(z.pos.x,z.pos.z,px,pz)&&inSight(z.pos.x,z.pos.z))){z.nt=0;z.nx=1e9;S.freed=(S.freed||0)+1;if(!(z.dog&&riseNear(z)))z.far=99}")
r("if(z.far>9&&!z.dog)","if(z.far>9&&(!z.dog||z.far===99))")
# one chance in its life to lose an arm, not one a hit
r("&&!z.lost&&!z.crawl&&Math.random()<.45){z.lost=true;","&&!z.lost&&!z.crawl&&!z.armR&&(z.armR=1)&&Math.random()<.2){z.lost=true;")
r("z.legR=0;z.bl=-9;","z.legR=z.armR=z.nt=0;z.nx=1e9;z.bl=-9;")
# the lantern fails now and then, not every twelve seconds, and scares have room around them
r("S.flkT=S.flk>0?rnd(6,18):.55","S.flkT=S.flk>0?rnd(24,55):.55")
r("S.dr=rnd(16,33)}","S.dr=rnd(24,44)}")
# the stained glass is dead and dark in Horror, a sick glow instead of a lamp
r("// stained glass, with its colours","const panes=[];\n// stained glass, with its colours")
r("gm.color.setRGB(2.1,2.1,2.1);","gm.color.setRGB(2.1,2.1,2.1);panes.push([gm,2.1,.5]);")
r("f.rotation.x=-Math.PI/2;f.rotation.z=.25;","panes.push([f.material,1,.35]);f.rotation.x=-Math.PI/2;f.rotation.z=.25;")
r("document.body.classList.toggle('dread',S.hor);$('brirow')","for(const[m,a,b]of panes)m.color.setScalar(S.hor?b:a);document.body.classList.toggle('dread',S.hor);$('brirow')")
