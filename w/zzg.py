# ---- STRIKE ON F: the staff strike moves from V to F, so F no longer doubles as the use key (E does that) ----
r("if(c==='KeyE'||c==='KeyF')use();","if(c==='KeyE')use();")
r("if(c==='KeyV')melee();","if(c==='KeyF')melee();")
r("if((keys.KeyE||keys.KeyF)&&near","if(keys.KeyE&&near")
r("'Press V'} just as","'Press F'} just as")
r("['V','strike, or turn a blow aside']","['F','strike, or turn a blow aside']")
