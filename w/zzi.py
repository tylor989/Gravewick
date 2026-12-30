# ---- SEEN WHILE PLAYING: things a play-through turned up that the checks had not ----
# wood grain fine across and long along the board, instead of ridges as thick as a finger
r("dot(vOP,g1),dot(vOP,gA),dot(vOP,g2))*dp.x,","dot(vOP,g1)*2.6,dot(vOP,gA)*.6,dot(vOP,g2)*2.6)*dp.x,")
r("clamp(g*.35+gr*.75-.05,0,1)*255;woodA","clamp(g*.17+gr*.8+.02,0,1)*255;woodA")
r("stuff({def:'WOOD',tex:woodT,scale:.8,bump:.03,","stuff({def:'WOOD',tex:woodT,scale:.8,bump:.012,")
# the fortress doorways were lined with one flat sheet a side: now four boards, no two quite level
r("b(1,x+(r?0:a*1.86),d.b0+2.1,z+(r?a*1.86:0),0,r,0,.4,4.2,2.2);","{for(let n=0;n<4;n++){const o=(n-1.5)*.55,j=((d.x*7+d.z*3+n*5+(a>0?2:0))%4)*.012;b(n%2,x+(r?o:a*(1.86+j)),d.b0+2.1,z+(r?a*(1.86+j):o),0,r,0,.36,4.2,.52)}b(2,x+(r?0:a*1.93),d.b0+2.1,z+(r?a*1.93:0),0,r,0,.36,4.2,2.16);for(const y of[.55,3.05])b(2,x+(r?0:a*1.7),d.b0+y,z+(r?a*1.7:0),0,r,0,.1,.2,2.26)}")
# snow throws light back: the same flash that lights a dark abbey turned a whole courtyard white
r("l.intensity=i*1.7*(1-gloom","l.intensity=i*(wint()?.85:1.7)*(1-gloom")
r("boltL.intensity=(b0.id==='bolt'?2:3.6)*","boltL.intensity=(b0.id==='bolt'?2:wint()?2.2:3.6)*")
# a hint never shares the screen with a title, not even while one of them fades
r("if(up){$('toast').classList.remove('on');return}if(toastT>.35)","$('toast').classList.toggle('cut',up);if(up){toastW=.45;$('toast').classList.remove('on');return}if((toastW-=dt)>0)return;if(toastT>.35)")
r("let toastT=0;function toast","let toastT=0,toastW=0;function toast")
r("#toast.on{opacity:1}","#toast.on{opacity:1}#toast.cut{transition:none;opacity:0}")
# what you earn adds up in one number instead of piling on top of itself
r("function pop(t,neg){const e=","let popE=null,popN=0,popT=0,popY=0;function pop(t,neg){const now=performance.now(),q=/^\\+\\d+$/.test(t)?+t:0;if(q&&popE&&popE.isConnected&&now-popT<260){popN+=q;popE.textContent='+'+popN;return}const e=")
r("e.style.setProperty('--x',rnd(-70,-10)+'px');e.style.setProperty('--y',rnd(-50,40)+'px');","popY=(popY+1)%4;e.style.setProperty('--x',rnd(-34,-10)+'px');e.style.setProperty('--y',popY*22-44+'px');if(q){popE=e;popN=q;popT=now}")
# the spells in your other hand can be read, and what you did is written beside the list, not across it
r(".spell{font-size:18px;opacity:.62}",".spell{font-size:18px;opacity:.86;text-shadow:0 1px 2px #000,0 0 5px #000b}")
r("#pops span{position:absolute;right:0;","#pops span{position:absolute;right:0;white-space:nowrap;text-shadow:0 1px 2px #000,0 0 5px #000b;")
r("#pops .neg{color:#ff7b6e}","#pops .neg{color:#ff7b6e}@media (orientation:landscape){#pops,.touching #pops{right:236px}}")
r("window.gravewick={props,","window.gravewick={pop,props,")
# the northern lights are a veil, not a wall of white: thinner the nearer you stand, and over snow they tint before they brighten
r("depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{uT,dt:{value:noiseT}},vertexShader:'varying vec2 q;uniform","depthWrite:false,side:T.DoubleSide,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,uniforms:{uT,dt:{value:noiseT}},vertexShader:'varying float nr;varying vec2 q;uniform")
r("gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}',fragmentShader:'varying vec2 q;uniform float uT;uniform sampler2D dt;void main(){float r=","vec4 e=modelViewMatrix*vec4(p,1.);nr=-e.z;gl_Position=projectionMatrix*e;}',fragmentShader:'varying float nr;varying vec2 q;uniform float uT;uniform sampler2D dt;void main(){float r=")
r("gl_FragColor=vec4(c*a*1.6,1.);}","a*=.22+.78*smoothstep(1.,7.,nr);gl_FragColor=vec4(c*a*.95,a*.55);}")
# two lines of news never start in the same place
r("e.style.setProperty('--y',popY*22-44+'px');","e.style.top=popY*21-30+'px';e.style.setProperty('--y','-26px');")
