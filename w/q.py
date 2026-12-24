# ================= HORROR, SECOND PASS: SCARES YOU CAN HEAR, A DARKER WINTERHOLD, FAIRER EYES, BETTER TIMING =================
# --- Winterhold's snow kept too much of the sky
r("(1-.9*gloom);hemi.intensity=(mapId?.6:.3)*(1-.82*gloom);dimU[0].setScalar(1-(mapId?.9:.84)*gloom);uDk.value=1-.86*gloom;","(1-(mapId?.965:.9)*gloom);hemi.intensity=(mapId?.6:.3)*(1-(mapId?.95:.82)*gloom);dimU[0].setScalar(1-(mapId?.955:.84)*gloom);uDk.value=1-(mapId?.92:.86)*gloom;")
# --- every spell you throw pushes the dark back for a moment
r("boltL.intensity=b0.id==='bolt'?2:3.6}","boltL.intensity=(b0.id==='bolt'?2:3.6)*(1+.7*gloom)}")
# --- a pillar or a statue between you hides it from you, so it is free to move
r("-Math.cos(P.yaw)*dz)/d>Math.cos(Math.min(1.35,Math.atan(Math.tan(cam.fov*Math.PI/360)*cam.aspect)+.07))&&clearLine(x,z,P.pos.x,P.pos.z)}","-Math.cos(P.yaw)*dz)/d>Math.cos(Math.min(1.35,Math.atan(Math.tan(cam.fov*Math.PI/360)*cam.aspect)+.07))&&clearLine(x,z,P.pos.x,P.pos.z)&&openView(x,z)}")
# --- the scares were hardly louder than the wind
r("[[0,.7],[.34,.75],[.68,.8],[1.9,1]])play(t>1?'smash':'thud',{p:w.pos,v,at:t,gap:0,wet:.5});","[[0,1.7],[.34,1.9],[.68,2.1],[2.1,2.2]]){play(t>1?'smash':'thud',{p:w.pos,v,at:t,gap:0,wet:.5,roll:.07});if(t<1)play('plank',{p:w.pos,v:v*.8,rate:.6,at:t,gap:0,wet:.4,roll:.07})}")
r("{p:behindAt(a,6.5-i*1.15),v:.55,rate:.8,","{p:behindAt(a,6.5-i*1.15),v:.85+i*.22,rate:.8,");r("play('whisper',{p:behindAt(a,1),v:.5,at:2.5,wet:.6});","play('whisper',{p:behindAt(a,.8),v:1.15,at:2.5,wet:.5,gap:0});")
r("play('creak',{v:.25,rate:.5,wet:.8});return true","play('creak',{v:.6,rate:.5,wet:.8});return true")
r("play('gust',{v:.55,rate:.7,wet:.5});play('whisper',{v:.4,at:.7,","play('gust',{v:.8,rate:.7,wet:.5});play('whisper',{v:.65,at:.7,")
# --- timing: never in the thick of a fight, sooner when it has been quiet, and no false face while a real one is on you
r("if(!S.down&&(S.dr-=dt)<0){","let busy=0;for(const z of zeds)if(!z.dead&&z.pos.distanceTo(P.pos)<7)busy++;\n  if(!S.down&&(S.dr-=dt*(busy>2?0:busy||S.gap<=0?1:1.35))<0){")
r("const s=S.jump<0&&Math.random()<.6&&","const s=S.jump<0&&nd>4&&Math.random()<.6&&")
# --- nothing over the face of whatever killed you
r("S.kl=z&&z.pos&&z.g?z:null;play(","S.kl=z&&z.pos&&z.g?z:null;toasts.length=0;toastT=Math.min(toastT,.3);$('toast').classList.remove('on');play(")
