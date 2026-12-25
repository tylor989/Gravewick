# ================= HORROR: ARMS THROUGH THE WINDOWS =================
# they used to stand two metres back from the boards. now they press against them and reach in for you
r("else if(z.state==='break'){face=[-w.dx,-w.dz];if(w.planks<=0)","else if(z.state==='break'){face=[-w.dx,-w.dz];if(S.hor&&!z.big)press(z,w,dt);if(w.planks<=0)")
r("if(dist<2.6&&!z.big&&lvl){z.atk+=dt;if(z.atk>1.1){z.atk=0;hitPlayer(35,z)}}}","if(dist<(S.hor?1.75:2.6)&&!z.big&&lvl){z.atk+=dt;if(z.atk>(S.hor?1.6:1.1)){z.atk=0;hitPlayer(S.hor?8:35,z)}}else if(S.hor)z.atk=0}")
r("function stepZed(z,dt){\n","""function press(z,w,dt){const k=(z.pos.x-w.pos.x)*w.dx+(z.pos.z-w.pos.z)*w.dz,m=(-.12-k)*Math.min(1,dt*4);z.pos.x+=w.dx*m;z.pos.z+=w.dz*m;w.im.position.x=Math.sin(z.t*41)*.014*Math.max(0,Math.sin(z.t*4.3));if((z.kn=(z.kn??.4)-dt)<0){z.kn=rnd(1.1,2.2);z.jo=1;if(z.pos.distanceTo(P.pos)<13){play('thud',{p:w.pos,v:.75,rate:.8,wet:.4});play('plank',{p:w.pos,v:.35,rate:.7,at:.05})}}}
function stepZed(z,dt){
""")
r("if(br){x=-1.75-(i?br:-br)*.75;f=-.5}if(z.atk>0)","if(br&&S.hor&&!z.big){const q=z.t*(i?5.1:3.7)+i*2.4;x=-1.6+Math.sin(q)*.2;f=-.08-.3*Math.max(0,Math.sin(q*.63));zz=sg*(.02+.22*Math.sin(q*1.31))}else if(br){x=-1.75-(i?br:-br)*.75;f=-.5}if(z.atk>0&&!(br&&S.hor))")
# the symbol on the boards is faint, so what is behind them is what you see
r("w.run.position.set(0,.55,(w.dx?-w.dx:-w.dz)*.7)","panes.liq.push([w.run.material,w.run.material.color.clone(),.1]);w.run.position.set(0,.55,(w.dx?-w.dx:-w.dz)*.7)")
# the gargoyle is black wet stone, not camouflage
r("b=mix(b,vec3(.05,.075,.035),smoothstep(.55,.8,lo)*.55);}","b=mix(b,vec3(.05,.075,.035),smoothstep(.55,.8,lo)*.55*(1.-hr));b=mix(b,vec3(.046,.048,.053)*(.35+1.*zq.a),hr*.88);}")
r("x.r-max(x.g,x.b)*2.1-.015","x.r-max(x.g,x.b)*2.1-.015-max(0.,x.g-x.b)*3.5*(1.-smoothstep(.16,.45,l))")
r("w.im.position.x=Math.sin(z.t*41)","if(z.pw!==w){z.pw=w;z.pl=0}z.pl+=(w.pos.y-1.5-z.pos.y-z.pl)*Math.min(1,dt*4);z.lift=z.pl;w.im.position.x=Math.sin(z.t*41)")
r("z.state='climb';z.ct=0;z.from=z.pos.clone()","z.state='climb';z.ct=0;z.from=z.pos.clone();if(S.hor){z.from.y+=z.lift;z.lift=0;z.pw=null;w.im.position.x=0}")
r("z.legR=z.armR=z.nt=0;","z.legR=z.armR=z.nt=0;z.pw=null;")
