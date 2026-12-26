# ================= FAIR DEATHS: YOU SEE IT COMING, AND YOU GET A BREATH =================
# in Horror one bite buys you half a second (less, the longer you hide in one room) before the next can land, and no single blow takes two thirds of a full life
r("if(S.down||S.safe>S.time)return;S.hp-=S.hor?d*1.3:d;","if(S.down||S.safe>S.time||S.hor&&!S.grab&&S.mercy>S.time)return;if(S.hor&&!S.grab)S.mercy=S.time+.5*(1-dusk());S.hp-=S.hor?Math.min(62,d*1.3):d;")
# whoever throws curses has to be on your screen to do it. out of sight it walks round to where you are looking, and only after a long wait throws anyway, with a whisper first
r("  if(z.cool<=0&&!S.down){z.cast=1;const[a,v]=place(z.pos);","  const c=((Math.atan2(-dx,-dz)-P.yaw-Math.PI)%6.2832+15.708)%6.2832-3.1416,hid=Math.abs(c)>.62;if(hid)z.side=c>0?-1:1;\n  if(z.cool<=0&&!S.down&&(!hid||z.cool<-8)){if(hid)play('whisper',{p:z.pos,v:1.1,rate:.8,wet:.3,gap:0});z.cast=1;const[a,v]=place(z.pos);")
r("if(Math.random()<dt*.35)z.side*=-1;const r=dist<7","if(!hid&&Math.random()<dt*.35)z.side*=-1;const tx=z.pos.x-dz/dist*z.side*1.1,tz=z.pos.z+dx/dist*z.side*1.1,wl=hid&&(solidAt(tx,tz,z.pos.y)||!clearLine(tx,tz,P.pos.x,P.pos.z)),r=(z.inw=wl?.7:Math.max(0,(z.inw||0)-dt))>0?(dist>2.4?1:0):hid&&dist>7?1:dist<(hid?4.5:7)")
r("k=sp*.75,ux=dx/dist","k=sp*(hid?2.3:.75),ux=dx/dist")
# nothing can jam a round: whatever has stood still for half a minute, far off and out of sight, comes in again by a window
r("function stepRound(dt){\n","""function unjam(dt){if(S.down||(S.jamT=(S.jamT||0)+dt)<3)return;S.jamT=0;for(const z of zeds){if(z.dead||z.big||z.air||z.type==='wraith'||z.rise>0||z.rouse>0)continue;
  if(!z.jp||Math.hypot(z.pos.x-z.jp[0],z.pos.z-z.jp[1])>1.2||z.pos.distanceTo(P.pos)<6||z.state==='break'&&z.win.planks>0||z.state==='climb'||inSight(z.pos.x,z.pos.z)){z.jp=[z.pos.x,z.pos.z,S.time];continue}
  if(S.time-z.jp[2]<30)continue;const w=pickWin();if(!w)return;z.win=w;z.state='walk';z.pos.set(w.pos.x+w.dx*8,0,w.pos.z+w.dz*8);z.pos.y=groundAt(z.pos.x,z.pos.z);z.lift=0;z.atk=0;z.stun=0;z.lx=null;z.direct=false;z.stalk=false;z.held=z.halted=false;z.eye.visible=true;z.jp=null;S.unjams=(S.unjams||0)+1}}
function stepRound(dt){
  unjam(dt);
""")
r("z.legR=z.armR=z.nt=0;","z.legR=z.armR=z.nt=0;z.jp=null;")
