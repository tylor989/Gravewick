# ================= HORROR, FROM WATCHING REAL ROUNDS: STAY DARK WHILE YOU FIGHT, READABLE TEXT, CHEAPER BODIES =================
# a bolt in the air is a spark in the dark, not a floodlight
r("boltL.intensity=(b0.id==='bolt'?2:3.6)*(1+.7*gloom)}","const near_=Math.min(1,b0.p.distanceTo(cam.position)/5);boltL.intensity=(b0.id==='bolt'?2:3.6)*(1-gloom*(1-.42*(.35+.65*near_)))}")
# the room's name stays short while a tip is up, so neither covers the other
r("(dusk()>.02?', dark':'')+(left>0&&left<6&&!S.boss?`   ${left} left`:'')","(isTouch&&$('toast').classList.contains('on')?'':(dusk()>.02?', dark':'')+(left>0&&left<6&&!S.boss?`   ${left} left`:''))")
# a body on the floor needs less detail than one coming at you
r("if(z.lie===undefined){z.lie=rnd(9,14);","if(z.lie===undefined){z.lie=rnd(9,14);if(isTouch){z.lod=1;for(const m of z.parts){m.geometry=m.userData.g[1];m.castShadow=false}}")
# the bosses bleed too, and lose their heads
r("function gore(z,o){ // dead\n  if(dryOne(z)||z.type==='boss')return;","""function gore(z,o){ // dead
  if(z.type==='boss'){const c=chest(z),d=awayFrom(z,P.pos);tear(z,'head',d,4);if(z.stubs?.[0])z.stubs[0].scale.setScalar(.1);tear(z,'arm'+(Math.random()*2|0),d,5);spray(c,d,50,6,4.5,.034,.9);meat(c,d,16,5);stain('splat',z.pos.x,z.pos.y,z.pos.z,2.8);S.spurts.push({z,x:0,y:1.6,t:3.2,n:0,up:1.7});S.pools.push({z,t:.6,w:3});play('gib',{p:c,v:1,rate:.7,gap:0});play('crack',{p:c,v:.9,rate:.55,gap:0});return}
  if(dryOne(z))return;""")
r("s.up?3.6*k:1.2,.019,.4)","s.up?3.6*s.up*k:1.2,.019*(s.up>1?1.5:1),.4)")
r("+(q.head?.12:.075);","+(q.head?.12:.075)*q.g.scale.x;")
# the big ones lie where they fall as well, without the gold
r("if(!S.hor||z.big||dryOne(z)||z.dead<","if(!S.hor||dryOne(z)||z.dead<")
r("flash(c,0xffb040,9);ring(c,0xffb638,14,1.2);puff(c,0xffb050,160,11,.3,1.4,3,3);","if(S.hor){flash(c,0xff3020,4);ring(z.pos,0x8a0a08,9,1.1)}else{flash(c,0xffb040,9);ring(c,0xffb638,14,1.2);puff(c,0xffb050,160,11,.3,1.4,3,3)}")
