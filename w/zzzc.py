# Rounds: a steady drip that lasts a little longer each round, the dead learning to run, and a longer breath between
r("const roundCount=r=>Math.round(6+(r-1)*3+r*r*.15);","""// how many come in a round, and how many seconds the last of them takes to appear
const COUNTS=[0,6,9,13,18,24,27,29,31,33,36],LASTS=[0,10.5,15.5,23.5,31,38,40,41,42,43,45],roundCount=r=>r<=10?COUNTS[r]:Math.round(36+(r-10)*3.85+(r-10)*(r-10)*.055),lastOut=r=>r<=10?LASTS[r]:45+(r-10)*.7,dripGap=r=>Math.max(.25,lastOut(r)/(roundCount(r)-1)),
// how many can be up at once: phones keep to what they can draw
crowd=r=>isTouch?22:r>=20?28:24;""")
r("S.boss?9:22)","S.boss?9:crowd(S.round))")
r("Math.max(.35,2.1*Math.pow(.92,S.round))","dripGap(S.round)")
r("S.gap=S.hor?10:6;","S.gap=10;")
# walkers in round 1, runners from round 2, sprinters from round 6; Horror keeps more of its shamblers
r("const run=clamp((r-2)*.11,0,.85);","const run=(r>=10?.95:[0,0,.2,.4,.55,.7,.8,.85,.9,.93][r]||0)*(S.hor?.7:1),fast=clamp((r-5)*.17,0,.85)*(S.hor?.5:1);")
r("Math.random()<run?rnd(3.5,Math.min(5.3,4.1+r*.07)):","Math.random()<run?Math.random()<fast?rnd(4.7,5.3):rnd(3.2,Math.min(4.7,3.9+r*.08)):")
# rounds 4 to 9: the last one standing runs for you
r("  if(S.hor){const L=!S.toSpawn","""  if(!S.hor&&!S.toSpawn&&S.round>3&&S.round<10&&!S.hounds&&!(S.gap>0)){let z=null,n=0;for(const q of zeds)if(!q.dead){n++;z=q}if(n===1&&z.type==='zed'&&!z.last&&!z.crawl&&z.state==='chase'&&!z.air&&!(z.rise>0)){z.last=1;z.speed=Math.max(z.speed,5);z.halted=false;z.jo=1.6;play('screech',{p:z.pos,v:.8,rate:.95,wet:.5,gap:0})}}
  if(S.hor){const L=!S.toSpawn""")
r("z.mad=0;z.jp=null;","z.mad=z.last=0;z.jp=null;")
r("window.gravewick={","window.gravewick={roundCount,dripGap,crowd,")
