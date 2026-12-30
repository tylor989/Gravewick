# ---- THE CAULDRON: one even roll over every spell in the game, whichever map it comes from ----
span("function brew(){ // roll the rarity","// the staff itself: every spell gains","""function brew(){ // every spell has the same chance, except the one everybody starts with and any you already carry
  return pick(Object.values(RARITY).flatMap(r=>r.spells).filter(i=>i!=='bolt'&&!S.slots.some(s=>s.id===i)));
}
""")
r("// how rare each spell is: odds are the cauldron's chances out of 100","// how strong each spell is. The cauldron does not look at this: it rolls them all evenly")
for o in('44','32','17','7'):r("',odds:"+o+",col:","',col:")
r("c='A random spell rises'","c='Any spell in the game may rise'")
