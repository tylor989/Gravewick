# ================= A CLEAR VIEW ON A PHONE, AND HORROR FROM LATER ROUNDS =================
# ---- what you can use is written along the bottom edge, never over whoever is coming at you
r("#touch [data-k=strike]{right:196px;","""@media (orientation:landscape) and (max-height:500px){.touching #prompt{top:auto;bottom:10px;left:78px;right:326px;width:auto;transform:none;font-size:16px;line-height:1.2}.touching #prompt b{display:inline;margin:0 8px 0 0;padding:0 8px;font-size:14px}.touching #prompt small{font-size:13px;line-height:1.2}.touching #pops{top:132px}}
.touching #timers{left:18px;bottom:78px;transform:none;font-size:15px;flex-direction:column;gap:2px}
@media (orientation:portrait){.touching #prompt{bottom:258px;left:12px;right:12px;width:auto;transform:none;font-size:16px;line-height:1.2}.touching #prompt b{display:inline;margin:0 8px 0 0;padding:0 8px;font-size:15px}.touching #prompt small{font-size:13px;line-height:1.2}}
@media (orientation:landscape) and (max-width:760px){.touching #timers{bottom:94px}}
/* fainter buttons, so you can see who is behind them */
#touch button{background:#f0e4cf1a;box-shadow:inset 0 0 0 2px #f0e4cf6b;text-shadow:0 1px 3px #000,0 0 6px #000}#touch button:active{background:#f0e4cf4d}
@media(max-height:500px) and (orientation:landscape){.stats{gap:6px 30px;margin:8px 0 18px}.stats b{font-size:42px}}
#killer{margin:0 0 6px;font-size:20px;color:#e2574c}#killer:empty{display:none}
.dread #over{background:linear-gradient(90deg,#050304f5 0,#050304e0 45%,#05030470 75%,#05030433 100%)}
#touch [data-k=strike]{right:196px;""")
# ---- the big ones stop an arm's length away instead of standing inside your eyes
r("near:type==='boss'?1.75:.9,","near:type==='boss'?1.75:BIG[type]?1.55:.9,")
# ---- the lantern feels for walls beside you as well as ahead
r("const w=S.down?9:wallDist(P.pos,fwd(),8);wallK+=((.34+.66*sst(1.2,6.5,w))-wallK)*.12}","const i=wallI++%3,a=P.yaw+(i-1)*.95;wallR[i]=wallDist(P.pos,_wd.set(-Math.sin(a),i===1?Math.sin(P.pitch):0,-Math.cos(a)).normalize(),8);const w=S.down?9:Math.min(wallR[1],wallR[0]*1.35,wallR[2]*1.35);wallK+=((.3+.7*sst(1,6.5,w))-wallK)*.12}")
r("let wallK=1;","let wallK=1,wallI=0;const wallR=[8,8,8],_wd=V();")
# ---- how it ended
r("""<div class="stats" id="stats">""","""<p id="killer"></p><div class="stats" id="stats">""")
r("function gameOver(){","""function howItEnded(){const z=S.kl;if(!S.down||!S.hor)return'';if(!z)return'Nobody saw what took you';if(z.type==='boss')return M().boss+' was waiting for you';if(z.crawl)return'You did not look down';if(z.rose)return'You had already killed that one';if(z.dog)return mapId?'The wolves ran you down':'The hounds ran you down';if(z.type==='garg')return'It came from above';if(z.type==='wraith')return'It came through the wall';if(z.big)return'You should have run';return dusk()>.4?'You stayed too long in the dark':zeds.filter(q=>q.feed).length>2?'They took their time with you':'It got close enough'}
function gameOver(){$('killer').textContent=howItEnded();""")
