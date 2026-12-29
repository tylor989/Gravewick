# ---- NO TWO COME AT YOU THE SAME WAY: bent backs, hanging heads, one arm leading; and cold light in the Cinderworks ----
r("z.ch={h:rnd(.12,.42),","z.ch={st:Math.random()*5|0,h:rnd(.2,.52),")
r("tw:rnd(-.16,.16),sd:rnd(-.22,.22),at:","tw:rnd(-.24,.24),sd:rnd(.1,.4)*(Math.random()<.5?-1:1),at:")
# 0 one arm out, 1 both low like claws, 2 one arm dead, 3 clutching itself, 4 the full reach (now one in five)
r("    if(br&&S.hor&&!z.big){const q=z.t*","""    if(!z.big&&!br&&up>0){const o=REACH[ch.st||0][hit_?0:1],k=up*(1-run*.35);x+=(o[0]+Math.sin(z.t*(3.1+i)+ch.h*40)*o[3]-x)*k;f+=(o[1]+Math.sin(z.t*(4.3+i))*o[3]-f)*k;zz+=(sg*o[2]-zz)*k}
    if(br&&S.hor&&!z.big){const q=z.t*""")
r("function pickWin(){","const REACH=[[[-1.5,-.18,.02,.07],[-.25,-.75,.2,.04]],[[-.75,-1.05,.3,.1],[-.62,-1.25,.34,.1]],[[-1.35,-.3,.1,.08],[.06,-.06,.1,.02]],[[-1.2,-.5,-.1,.06],[-.5,-1.9,-.32,.05]],[[-1.45,-.2,.08,.08],[-1.3,-.3,.1,.08]]];\nfunction pickWin(){")
# cold sky against warm gas and iron, in place of one brown
r("fog:0x2b2c1b,dens:.0145,moon:0xd6d2a0,sky:0x6d6f52,ground:0x33241a,torch:0xf4d08a","fog:0x1c2a30,dens:.0145,moon:0x9fc4dc,sky:0x4d6a78,ground:0x3a2214,torch:0xffb45e")
r("c=l*vec3(1.05,1.02,.66)*1.15+mix(vec3(.052,.054,.03),vec3(.012,.013,.009),","c=l*vec3(.62,.92,1.08)*1.15+mix(vec3(.030,.050,.060),vec3(.007,.012,.017),")
# the head you hit is the head you see, however it hangs
r("else {const b=z.tor?z.tor.rotation.x:0,h=.12+.8*Math.sin(b),t=.25*Math.sin(b);","else if(z.tor&&!z.big&&z.type!=='wraith'&&z.body){const e=z.tor.rotation,sn=Math.sin(a),cs=Math.cos(a),put=(y,q,r,hd)=>{hsV.set(0,y,q).applyEuler(e);hsV.y+=.97;hsV.applyEuler(z.body.rotation);out.push([p.x+(hsV.x*cs+hsV.z*sn)*s,p.y+(hsV.y+z.body.position.y)*s,p.z+(hsV.z*cs-hsV.x*sn)*s,r*s,hd])};put(.9,.06,.29,1);put(.28,0,.42,0);out.push([p.x,p.y+.6*s,p.z,.42*s,0])}else {const b=z.tor?z.tor.rotation.x:0,h=.12+.8*Math.sin(b),t=.25*Math.sin(b);")
r("function spheres(z){","const hsV=V();function spheres(z){")
# in Horror, the moment before a blow: the head shudders and the jaw falls far too wide
r("wind*.75,blow*.6);z.fx.jaw","wind*(S.hor&&!z.big?1.15:.75),blow*(S.hor&&!z.big?1:.6));if(S.hor&&!z.big&&wind>.15){const q=wind*(calm?.35:1);z.head.rotation.y+=Math.sin(z.t*67)*.3*q;z.head.rotation.z+=Math.sin(z.t*53+1)*.24*q;z.head.rotation.x-=.16*q}z.fx.jaw")
