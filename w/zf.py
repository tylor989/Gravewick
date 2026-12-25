# ================= THE GARGOYLE: LOW, IN FRONT OF YOU, AND IT LANDS WHERE YOU STOOD =================
r("tip1('garg','Gargoyles perch on the walls. When one screeches it is about to dive: step aside with a wall behind you and it will hit the stone')","tip1('garg','A gargoyle hovers in front of you. When it screeches it is about to pounce: step aside and it crashes at your feet')")
r("say:'Make three gargoyles crash into the walls in one run in the Abbey'","say:'Make three gargoyles miss you and crash in one run in the Abbey'")
# it wakes on a lower wall, one you can see if there is one
r("if(d>7&&d<17&&tall[i]-P.fy<9)o.push(i)}","if(d>6&&d<15&&tall[i]-P.fy<9)o.push([i,tall[i]-P.fy+(((mid(x)-P.pos.x)*-Math.sin(P.yaw)+(mid(i/GW|0)-P.pos.z)*-Math.cos(P.yaw))/d<.6?6:0)+rnd(2)])}o.sort((a,b)=>a[1]-b[1]);o.length=Math.min(o.length,6);o.forEach((q,i)=>o[i]=q[0]);")
r("groundAt(c.x,c.z)+6,c.z)}else","groundAt(c.x,c.z)+3,c.z)}else")
# Horror's extra health is not for this one
r("z.max=z.hp*=Math.min(2.8,1.35+S.round*.08)","z.max=z.hp*=type==='garg'?1.1:Math.min(2.8,1.35+S.round*.08)")
# the pounce: it stops at you, or at the spot you left
i=s.index("  else if(z.dive>0){z.dive-=dt;const v=(z.slow>0?9:15.5)*dt");j=s.index("  else if(z.cast>0){z.cast-=dt;pitch=-.25;beat=16;",i)
s=s[:i]+"""  else if(z.dive>0){z.dive-=dt;const v=(z.slow>0?6.5:11)*dt,q=z.dv,nx=z.pos.x+q.x*v,ny=z.gy+q.y*v,nz=z.pos.z+q.z*v;pitch=1.05;beat=0;spread=.8;yaw=Math.atan2(q.x,q.z);
    if(Math.random()<dt*40)puff(V(z.pos.x,z.gy+1,z.pos.z),0x9a969c,1,.6,.12,.35);
    const ql=Math.hypot(q.x,q.z)||1,ahead=((px-nx)*q.x+(pz-nz)*q.z)/ql,wide=Math.abs((px-nx)*q.z-(pz-nz)*q.x)/ql;if(ahead<1.85&&ahead>-.6&&wide<.95&&Math.abs(P.fy-ny)<1.7){hitPlayer(24,z);P.vx+=q.x*6;P.vz+=q.z*6;z.dive=0;z.air=1;z.cool=rnd(3,4.6);flap(z)} // it hits, and springs back off you
    else if(blocksShot(nx+q.x*.5,ny+.9,nz+q.z*.5)){crash(z);return true}
    else{z.pos.x=nx;z.pos.z=nz;z.gy=Math.max(groundAt(nx,nz)+.05,ny);z.dl-=v*Math.hypot(q.x,q.z);if(z.dl<=0||z.dive<=0){z.gy=Math.max(groundAt(nx,nz),Math.min(z.gy,P.fy+.3));crash(z);return true}}}
"""+s[j:]
i=s.index("if(z.cast<=0){const t=Math.max(.2,Math.hypot(dist,z.gy-P.fy)/15.5)");j=s.index("\n",i)
s=s[:i]+"z.gy+=dt*.5;z.fx.hit.value=Math.max(z.fx.hit.value,.16+.16*Math.sin(z.cast*30));z.eye.scale.setScalar((S.hor?1.18:1)*(z.cast>0?1.9:1));if(z.cast<.38&&!z.aim){z.aim=V(px,P.fy,pz);play('growl',{p:g.position,v:1,rate:.8,gap:0})}if(z.aim)yaw=Math.atan2(z.aim.x-z.pos.x,z.aim.z-z.pos.z);if(z.cast<=0){const ax=z.aim.x-z.pos.x,az=z.aim.z-z.pos.z;z.dv=V(ax,z.aim.y+.2-z.gy,az).normalize();z.dl=Math.max(.3,Math.hypot(ax,az)-1.75);z.dive=1.6;hiss(900,200,.6,.45*place(g.position)[1],1.2,place(g.position)[0])}}"+s[j:]
r("Math.max(h+4,over(","Math.max(h+2,over(")
# the hover: head height, an arm's swing either side of where you are looking. it goes round you, never over you
i=s.index("  else{z.lt=null;z.cool-=dt*(z.slow>0?.4:1);z.orb_=");j=s.index("  z.pos.y=z.gy;z.lift=0;{let e=",i)
s=s[:i]+"""  else{z.lt=null;z.cool-=dt*(z.slow>0?.4:1);const TR=6.2832,HR=5,wrap=a=>((a%TR)+TR*1.5)%TR-Math.PI,near_=(a,m)=>{const o=V(px,P.fy+1.4,pz),q=V(Math.sin(a),0,Math.cos(a));return Math.min(m,wallDist(o,q,m+1)-.9)};
    const cur=Math.atan2(-dx,-dz),front=P.yaw+Math.PI,off=Math.sin(z.t*.8+z.side)*.24+(zeds.some(k=>k!==z&&!k.dead&&k.type==='garg'&&k.air===1)?z.side*.28:0);let to=front+off,R=near_(to,HR);if(R<3.2)for(const a of[.35,-.35,.7,-.7,1.1,-1.1]){const r_=near_(front+a,HR);if(r_>R+.4){R=r_;to=front+a;if(R>=3.2)break}}
    const a=cur+clamp(wrap(to-cur),-.55,.55),r1=Math.max(1.8,Math.min(R,near_(a,HR))),tx=px+Math.sin(a)*r1-z.pos.x,tz=pz+Math.cos(a)*r1-z.pos.z,l=Math.hypot(tx,tz)||1,v=Math.min(l*2.4,(z.slow>0?2.6:7.5)*(z.stun>0?.2:1)),need=Math.max(over(z.pos.x,z.pos.z),over(z.pos.x+tx/l*Math.min(l,1.3),z.pos.z+tz/l*Math.min(l,1.3))),k=z.gy<need-.8?.15:1;
    z.pos.x+=tx/l*v*k*dt;z.pos.z+=tz/l*v*k*dt;z.gy+=clamp(Math.max(P.fy+(S.hor?.95:1.25)+Math.sin(z.t*1.3)*.2,need)-z.gy,-6*dt,9*dt);yaw=dist<10?yaw:Math.atan2(tx,tz);
    const seen=Math.abs(wrap(cur-front))<.5;if(z.cool<=0&&dist<8.5&&z.gy-P.fy<3&&(seen||z.cool<-6)){const o=V(z.pos.x,z.gy+1,z.pos.z),q=V(px,P.fy+1.45,pz).sub(o),d=q.length();if(wallDist(o,q.divideScalar(d),d)>=d-.4&&!zeds.some(k=>k!==z&&!k.dead&&k.type==='garg'&&(k.cast>0||k.dive>0))){z.cast=1.15;z.aim=null;screech(z)}}}
"""+s[j:]
# in Horror it catches your light, so you can tell what is hanging there
r("  if(type==='garg'||type==='wraith'){z.state='chase';","  if(type==='garg'){const k=S.hor?1.9:1;z.m.color.setRGB(1.5*k,1.62*k,1.85*k)}if(type==='garg'||type==='wraith'){z.state='chase';")
