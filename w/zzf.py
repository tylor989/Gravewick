# ---- ROOM TO RUN: the ring of rooms on every map is clear from doorway to doorway, and lone objects are round to the touch ----
# the Abbey: Nave, Library, Still Room, Cloister, Black Chapel, Chantry and back
r("for(const x of[3,4,8])prop('shelf',x,16,3.4);","for(const[x,z]of[[3,16],[4,16],[10,14]])prop('shelf',x,z,3.4);")
r("[[25,16],[29,16],[25,20],[29,20]])prop('tomb'","[[23,14],[29,16],[25,20],[29,20]])prop('tomb'")
r("prop('tree',14,8,6);prop('tree',20,8,6);","prop('tree',10,11,6);prop('tree',23,11,6);")
r("prop('cauldron',17,7,1.4);","prop('cauldron',17,4,1.4);")
r("prop('table',4,8,1);prop('table',5,8,1);","prop('table',3,8,1);prop('table',4,8,1);")
r("caul:[17,7]","caul:[17,4]")
r("pos:V(mid(17),1.2,mid(7))","pos:V(mid(17),1.2,mid(4))")
s=s.replace("position.set(mid(17),1.7,mid(7))","position.set(mid(17),1.7,mid(4))").replace("position.set(mid(17),4.2,mid(7))","position.set(mid(17),4.2,mid(4))").replace("position.set(mid(17),2.2,mid(7))","position.set(mid(17),2.2,mid(4))")
r("[20,.5,8,-.3,.75]","[23,.5,11,-.3,-.75]")
r("[mid(20)-.3,.5,mid(8)+.75]","[mid(23)-.3,.5,mid(11)-.75]")
# Winterhold: Courtyard, Mere, Barracks, Chapel, Throne Room, Ramparts, Armoury, Kennels
r("by([[12,31],[21,29],[16,19],[5,20],[30,21],[22,8],[7,6],[27,10],[6,26],[28,27]])","by([[12,31],[20,26],[16,19],[2,22],[31,22],[22,8],[2,8],[25,11],[7,24],[30,29]])")
r("['pew',1,[[3,9],[6,9],[3,11],[6,11]]]","['pew',1,[[3,9],[8,9],[3,11],[8,11]]]")
# the Cinderworks: Casting Floor, Loft, Deck, Furnace Hall, Gallery, Hammer Shop, Cooling Yard
r("[[6,24],[13,23],[4,32],[24,21],[22,26],[29,25]]","[[3,26],[13,23],[4,32],[24,21],[22,26],[30,27]]")
r("[14,5],[25,4],[31,5],[28,16],[20,30]]","[14,5],[25,4],[31,5],[27,17],[19,29]]")
r("[[14,28],[15,29],[22,32],[26,33],[31,34],[29,31],[31,16],[28,11]]","[[8,34],[9,34],[22,33],[26,33],[31,34],[29,31],[31,16],[27,4]]")
r("[[4,16],[5,16],[9,15],[31,12],[31,13]]","[[2,17],[3,17],[10,17],[31,12],[31,13]]")
r("['crucible',1.4,[[30,21]]]","['crucible',1.4,[[31,23]]]")
r("caul:[OW+30,21]","caul:[OW+31,23]")
# a lone object pushes you round it instead of catching you on the corner of its square. Never lets you into the square itself
r("if(kind[I(x,z)]===FLOOR&&cellH(I(x,z),nx,nz)<=y)continue;const dx=p.x-nx","if(kind[I(x,z)]===FLOOR&&cellH(I(x,z),nx,nz)<=y)continue;if(p===P.pos&&lone(x,z)){const X=p.x-mid(x),Z=p.z-mid(z),D=Math.hypot(X,Z);if(D>0&&D<1.425){p.x=mid(x)+X/D*1.425;p.z=mid(z)+Z/D*1.425}continue}const dx=p.x-nx")
r("function pushOut(","const lone=(x,z)=>{if(kind[I(x,z)]!==PROP)return false;for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]])if(kind[I(x+a,z+b)]!==FLOOR)return false;return true};\nfunction pushOut(")
