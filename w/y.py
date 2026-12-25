# ================= HORROR: CRAWLERS ARE RARE =================
# each zombie gets one roll in its life, not one a hit, and never two crawlers close together
# (and z.bl is cleared, or a body reused in the next run neither bleeds nor breaks)
r("&&Math.random()<(DEATHS[via]==='fling'?.6:.24))fellLegs(z,d)","&&S.round>1&&!z.legR&&(z.legR=1)&&S.time>(S.legAt||0)&&!zeds.some(q=>q.crawl&&!q.dead)&&Math.random()<(DEATHS[via]==='fling'?.14:.06)){S.legAt=S.time+35;fellLegs(z,d)}")
r("z.lost=false;z.feed=null;","z.lost=false;z.legR=0;z.bl=-9;z.feed=null;")
