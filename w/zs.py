# ================= THE STONE KING =================
# in Horror he follows you with his head, then with all of him, but only while your back is turned. when the Winter King comes, the plinth is empty
r("{ // his statue has stood in the courtyard longer than anyone remembers","const king={};\n{ // his statue has stood in the courtyard longer than anyone remembers")
r("mk(kingG.head,0,1.77,.03).rotation.x=.12;","king.h=mk(kingG.head,0,1.77,.03);king.h.rotation.x=.12;king.h.rotation.order='YXZ';king.g=q;")
r("function stepSaints(dt,t){if(mapId||pitOn)return;","""const kingSeen=()=>{const p=king.g.position,dx=p.x-P.pos.x,dz=p.z-P.pos.z,d=Math.hypot(dx,dz)||1;return(-Math.sin(P.yaw)*dx-Math.cos(P.yaw)*dz)/d>.2};
function stepKing(dt){const g=king.g,on=mode==='play'&&S;if(!on){if(!g.visible||g.rotation.y||king.h.rotation.y){g.visible=true;g.rotation.y=0;king.h.rotation.set(.12,0,0)}return}
  const down=S.boss||S.round>15;if(down&&g.visible&&(!kingSeen()||S.bossT<.05)){g.visible=false;if(S.boss){const p=V(g.position.x,2.4,g.position.z);smoke(p,7,0x9fb4cc,2,1.4,.6);puff(p,0xcfe4ff,40,5,.24,.9,6);play('smash',{p,v:.9,rate:.55,wet:.7});play('scrape',{p,v:.9,rate:.45,wet:.7})}}else if(!down&&!g.visible)g.visible=true;
  if(!S.hor){if(g.rotation.y||king.h.rotation.y){g.rotation.y=0;king.h.rotation.set(.12,0,0)}return}
  if((king.t=(king.t||0)-dt)>0||!g.visible||kingSeen())return;king.t=.1;const dx=P.pos.x-g.position.x,dz=P.pos.z-g.position.z,d=Math.hypot(dx,dz),want=Math.atan2(dx,dz),wr=a=>((a%6.2832)+9.4248)%6.2832-3.1416;
  if(S.round>=4&&Math.abs(wr(want-g.rotation.y))>1.1&&S.time>(king.n||0)){king.n=S.time+rnd(5,11);g.rotation.y=want;if(d<17)play('scrape',{p:g.position,v:.6,rate:.45,wet:.6})}
  king.h.rotation.set(clamp(Math.atan2(2.6,d),.08,.6),clamp(wr(want-g.rotation.y),-1.15,1.15),0)}
function stepSaints(dt,t){if(pitOn)return;if(mapId)return stepKing(dt);""")
r("window.gravewick={","window.gravewick={king,kingSeen,")
# the bottom edge of every flame drew a hard white line when seen from close below
r("float f=smoothstep(w,w*.15,abs(x)+(k-.5)*.35*q.y);","float f=(1.-smoothstep(w*.15,w+.004,abs(x)+(k-.5)*.35*q.y))*smoothstep(0.,.03,q.y)*(1.-smoothstep(.96,1.,q.y));")
