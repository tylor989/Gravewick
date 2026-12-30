# ---- EVERY ROUND BRINGS MORE THAN THE LAST, AND THEY ARE HARDER TO KILL ----
# no ceiling on numbers, and hound, boss and ley rounds follow the same rising count as the rest
r("roundCount=r=>Math.min(90,Math.round(6+(r-1)*3+r*r*.15))","roundCount=r=>Math.round(6+(r-1)*3+r*r*.15)")
r("S.toSpawn=S.hounds?Math.min(30,5+S.round):S.boss?26:Math.round(roundCount(S.round)*(S.event==='ley'?1.5:1));if(S.hor)S.toSpawn=Math.max(4,","S.toSpawn=roundCount(S.round);if(S.hor)S.toSpawn=Math.max(3+S.round,")
# a ley storm used to send half as many again, which made the round after it smaller: now they come faster instead
r("Many more enemies, and your mana refills three times as fast","They come twice as fast, and your mana refills three times as fast")
r("Math.max(.35,2.1*Math.pow(.92,S.round))*rnd(.7,1.3)*","Math.max(.35,2.1*Math.pow(.92,S.round))*(S.event==='ley'?.5:1)*rnd(.7,1.3)*")
# hounds and wolves were weaker than the dead of the round before
r("hound:.6,wolf:.7,","hound:.95,wolf:.95,")
# a long procession walks closer together, so it does not drag
r("S.spawnT=rnd(1.15,1.4)*(S.hor?1.5:1);","S.spawnT=rnd(1.15,1.4)*(S.hor?1.5:1)*Math.min(1,60/roundCount(S.round));")
