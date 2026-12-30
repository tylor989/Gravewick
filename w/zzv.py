# ---- NUMBERS, NOT HEALTH: later rounds get harder because there are more of them ----
r("Math.round(950*Math.pow(1.1,r-9))","Math.round(950*Math.pow(1.03,r-9))")
# horror's extra health stops growing at round 9 too
r("Math.min(2.8,1.35+S.round*.08)","1.35+Math.min(9,S.round)*.08")
# hounds match the dead of their own round, and the first boss is as tough as before
r("boss:45,hound:.95,wolf:.95,","boss:67,hound:1,wolf:1,")
