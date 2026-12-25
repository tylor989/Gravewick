# ================= HORROR: THE SOUND OF IT =================
# what makes a scream frightening is roughness: loudness that shakes 30 to 150 times a second. Horror has its own set of voices, built on that
r("make('coin',3,","""// shake a sound hard, at a rate that wanders
const shake_=(o,hz,k)=>{let p=0,w=0;for(let i=0;i<o.length;i++){if(!(i%400))w=w*.7+nz1()*.12;p+=hz*(1+w)/SR;o[i]*=1-k*(.5+.5*Math.sin(p*TAU))**1.5}return level(o)};
const lay=(...L)=>{let n=0;for(const[a,,at=0]of L)n=Math.max(n,a.length+(at*SR|0));const o=new Float32Array(n);for(const[a,v,at=0]of L){const s=at*SR|0;for(let i=0;i<a.length;i++)o[s+i]+=a[i]*v}for(let i=0;i<n;i++)o[i]=Math.tanh(o[i]*1.3);return level(o)};
// a scream: a throat forced past what it can hold. two notes that grind together, and cracks where it breaks
function shriek(o){const F=[1050,1800,3000,4300].map(f=>new Res().set(f*(o.size||1),2.6)),A=[1,.95,.7,.4],br=new Res().set(3400,.8),cr=[...Array(o.cracks??3)].map(()=>[rndv(.15,.85),rndv(.02,.07),Math.random()<.6?.5:1.42]);let a=0,b=0,r=0,j=0,odd=1;
  return bakeS(o.d,(t,k,i)=>{if(!(i%150))j=j*.7+nz1()*(o.jit??.03);let f=glide(o.f,k)*(1+j+.03*Math.sin(t*TAU*7));for(const[c,w,m]of cr)if(k>c&&k<c+w)f*=m;
    a+=f/SR;if(a>=1){a-=1;odd=odd===1?(o.sub??.45):1}b=(b+f*(o.two||1.061)/SR)%1;r+=(o.hz||62)*(1+j*4)/SR;
    const x=Math.tanh(((a<.35?Math.sin(a/.35*3.1416):-.35)*odd+(b<.35?Math.sin(b/.35*3.1416):-.35)*.8)*2.4),n=nz1();let y=0;for(let q=0;q<4;q++)y+=F[q].run(x+n*.25)*A[q];y=(y*1.2+br.run(n)*(o.air??.35));return Math.tanh(y*1.5)*(1-(o.deep??.88)*(.5+.5*Math.sin(r*TAU))**1.2)*hump(k,o.at||.03,o.re||.35)})}
// the rattle in a dead throat: single wet clicks, too slow to be a voice
const fat=(o,k)=>{for(let i=0;i<o.length;i++)o[i]=Math.tanh(o[i]*k);return level(o)};
function croak(o){const F=[520,1250,2500].map(f=>new Res().set(f*rndv(.9,1.1),7)),w=new Res().set(1900,1);let p=1,e=0;return fat(bakeS(o.d,(t,k)=>{p+=glide(o.f,k)*(1+nz1()*.5)/SR;let x=0;if(p>=1){p-=1;e=rndv(.5,1);x=9*e}e*=.9955;const n=nz1();return Math.tanh((F[0].run(x+n*e*.3)+F[1].run(x+n*e*.3)*.9+F[2].run(x)*.6+w.run(n)*e*.35)*1.5)*hump(k,o.at||.06,o.re||.3)}),5)}
make('scream',5,i=>shriek({d:rndv(.95,1.5),f:[[520,980,1120,900,480],[760,1240,1180,700],[430,880,820,1050,600],[980,1320,860,520],[600,700,1150,1080,380]][i%5].map(f=>f*rndv(.94,1.06)),hz:rndv(48,78),two:rndv(1.05,1.075),size:rndv(.92,1.08)}));
make('croak',5,i=>croak({d:rndv(1.1,1.9),f:[[26,38,21],[44,30,19],[20,34,46,24]][i%3]}));
make('sob',3,()=>{const L=[];let t=0;for(let i=0;i<4;i++){const d=rndv(.32,.6);L.push([voice({d,f:[340,430,300].map(f=>f*rndv(.92,1.08)),say:['oau','uao','eou'][i%3],size:1.18,rough:.03,fry:.12,air:.5,vib:7,drive:1.2,at:.15,re:.6,low:0}),rndv(.6,1),t]);t+=d+.05;if(i%2){L.push([sweep(.28,[900,2300],1.6,[0,.7,1,0]),.3,t]);t+=.32}}return lay(...L)});
make('scrape',3,()=>{const R=[rndv(1500,1900),rndv(2500,3100),rndv(3900,4700)].map(f=>new Res().set(f,14));let p=0,e=0;return fat(bakeS(rndv(1.3,2),(t,k)=>{p+=glide([46,88,60,104,50],k)*(1+nz1()*.4)/SR;if(p>=1){p-=1;e=rndv(.4,1)}e*=.994;const x=nz1()*e;return Math.tanh((R[0].run(x)+R[1].run(x)*1.1+R[2].run(x)*.6)*3)*hump(k,.15,.3)}),2.5)});
// the blow that lands with a scare: bows dragged across every wrong note at once, over something heavy falling
make('stab',3,()=>{const Q=[622,659,932,988,1319,1397,1865].map(f=>[f*rndv(.985,1.015),Math.random()]),l=new Res().set(2600,.7),h=new Res().set(520,.8);let r=0;return bakeS(1.9,(t,k)=>{let x=0;for(const q of Q){q[1]=(q[1]+q[0]*(1+.07*Math.min(1,t*1.6)+.012*Math.sin(t*41+q[0]))/SR)%1;x+=q[1]*2-1}r+=33/SR;const n=nz1();return Math.tanh((l.lp(x*.42)*(1-.6*(.5+.5*Math.sin(r*TAU)))**1.3*Math.exp(-t*1.7)*1.5+h.run(n)*Math.exp(-t*13)*3+Math.sin(TAU*(52*t+(1-Math.exp(-t*26))*2.4))*Math.exp(-t*5)*1.1)*1.9)*Math.min(1,t*300)*Math.min(1,(1-k)*4)})});
make('xgroan',8,i=>{const g=shake_(RECIPE.groan[1](i),rndv(30,44),.6);return i%3?g:lay([g,.7],[croak({d:g.length/SR*.8,f:[24,40,20]}),.7,.15])});
make('xsnarl',6,i=>lay([shake_(RECIPE.snarl[1](i),rndv(44,70),.75),1],[shriek({d:.5,f:[260,520,300],hz:55,size:.8,cracks:2}),.4,.06]));
make('xpain',6,i=>lay([shake_(RECIPE.pain[1](i),58,.6),.6],[shriek({d:rndv(.24,.4),f:[[330,520,240],[420,300],[280,610,330]][i%3],hz:66,size:.85,cracks:1,re:.6}),.7]));
make('xdeath',7,i=>i%2?lay([shriek({d:rndv(.5,.8),f:[[360,720,300],[540,620,240]][(i>>1)%2],hz:58,size:.84,cracks:3,re:.5}),.8],[croak({d:rndv(.8,1.2),f:[48,30,14],re:.6}),.8,.5]):shake_(RECIPE.death[1](i),rndv(38,60),.7));
make('xroar',3,i=>lay([shake_(RECIPE.roar[1](i),36,.7),1],[shriek({d:2,f:[190,330,300,150],hz:44,size:.62,two:1.13,cracks:4,at:.12}),.55,.1]));
make('xgrunt',4,i=>shake_(RECIPE.grunt[1](i),40,.7));
make('xwet',6,i=>{const a=flesh(rndv(.26,.44),12,500,1900,.5),b=crunch(.3,9,900,2600,2,6);return lift(lay([a,1],[b,.3,.03]),2)});
make('xheart',1,()=>{const h=RECIPE.heart[1](0),r=new Res().set(560,1.4);return lay([h,.5],[bakeS(.45,t=>r.run(nz1())*(Math.exp(-t*60)+(t>.17?Math.exp(-(t-.17)*55)*.8:0))),1.5])});
const HOR={screech:'scream',groan:'xgroan',snarl:'xsnarl',pain:'xpain',death:'xdeath',roar:'xroar',grunt:'xgrunt',squelch:'xwet',heart:'xheart'};
// a scare: the music stops dead, the blow lands, and it is a while before anything plays again
const sting=(v=.8,at=0)=>{if(!AC)return;const n=AC.currentTime+at;musG.gain.cancelScheduledValues(n);musG.gain.setValueAtTime(.0001,n);musG.gain.setValueAtTime(.0001,n+2.5);musG.gain.linearRampToValueAtTime(1,n+7);play('stab',{v,at,wet:.45,gap:.5,vary:.06})};
make('coin',3,""")
r("s.buffer=asBuf(get(n));","s.buffer=asBuf(get(S&&S.hor&&HOR[n]||n));")
# the four things that jump out
r("play('screech',{v:.85,rate:.9,wet:.5","sting(.85);play('screech',{v:.95,rate:.95,wet:.5")
r("play('screech',{v:1,rate:.85,wet:.25,gap:0}","sting(.8);play('screech',{v:1,rate:.9,wet:.25,gap:0}")
r("play('screech',{v:1,rate:.95,wet:.4,gap:0}","sting(.95);play('screech',{v:1,rate:1,wet:.4,gap:0}")
r("play('crack',{v:1,rate:.55,wet:.3,gap:0}","sting(.7);play('crack',{v:1,rate:.55,wet:.3,gap:0}")
# the one behind you: breath, or the rattle
r("S.brT=rnd(2.6,4.5);play('whisper',{p:n.pos,v:1.05,rate:.62,wet:.12,gap:0})","S.brT=rnd(2.6,4.5);if(Math.random()<.5)play('croak',{p:n.pos,v:1.05,rate:.95,wet:.12,gap:0});else play('whisper',{p:n.pos,v:1.05,rate:.62,wet:.12,gap:0})")
# far off, in the dark
r("['knock',{...o,v:.2,rate:.6}]","['knock',{...o,v:.2,rate:.6}],['scream',{...o,v:.13,rate:.78,wet:1.3}],['sob',{...o,v:.2,rate:.92,vary:.06}],['scrape',{...o,v:.15,rate:.8}],['croak',{...o,v:.2,rate:.8}]")
r("S.opn=1.5}","S.opn=1.5;sting(.75,.33)}")
r("RECIPE,SND,play,","RECIPE,BANK,HOR,sting,SND,play,")
