/* ============ SOUND ============ */
// Everything heard is drawn here, sample by sample, when the game loads: throats, bones, stone, bells. No recordings.
let AC,lim_,master,noiseB,windG,windF,whistG,dry,wet,conv,revMap=-1,musG;const vol=()=>+$('vol').value/100;
const SR=24000,BANK={},RECIPE={},TAU=6.28318;
class Res{constructor(){this.a=this.b=0;this.set(1000,1)}set(f,q){const g=Math.tan(Math.PI*Math.min(f,SR*.45)/SR),k=1/q;this.k=k;this.c=1/(1+g*(g+k));this.g=g;return this}run(x){const v3=x-this.b,v1=this.c*this.a+this.c*this.g*v3,v2=this.b+this.g*v1;this.a=2*v1-this.a;this.b=2*v2-this.b;this.l=v2;return v1*this.k}lp(x){this.run(x);return this.l}hp(x){const b=this.run(x);return x-b-this.l}}
const nz1=()=>Math.random()*2-1,mix_=(a,b,t)=>a+(b-a)*t,glide=(p,t)=>{const n=p.length-1,x=clamp(t,0,1)*n,i=Math.min(n-1,x|0);return n?mix_(p[i],p[i+1],x-i):p[0]},hump=(t,a,r)=>Math.min(1,t/a)*Math.min(1,(1-t)/r);
const bakeS=(d,f)=>{const n=d*SR|0,o=new Float32Array(n);for(let i=0;i<n;i++)o[i]=f(i/SR,i/n,i);return level(o)};
function level(o,peak=.92){let m=0,s=0;for(let i=0;i<o.length;i++)if(!isFinite(o[i]))o[i]=0;for(const v of o)s+=v;s/=o.length;for(let i=0;i<o.length;i++){o[i]-=s;m=Math.max(m,Math.abs(o[i]))}const k=m>0?peak/m:0,f=Math.min(o.length>>2,120);for(let i=0;i<o.length;i++)o[i]*=k*Math.min(1,(o.length-1-i)/f,(i+1)/24);return o}
// a dead throat: a ragged buzz, shaped by the mouth
const VOW={a:[720,1150,2500,3400],o:[460,820,2400,3200],u:[330,720,2200,3100],e:[520,1750,2500,3500],i:[320,2100,2900,3600],r:[430,1250,1650,3000]};
function voice(o){
  const F=[0,1,2,3].map(()=>new Res()),br=new Res(),chest_=new Res().set(o.chest||140,1.6),size=o.size||1,A=[1,.75,.42,.22],seq=o.say.split('');let ph=0,jit=0,sub=1,fry=0,last=0;
  return bakeS(o.d,(t,k,i)=>{
    if(!(i&31)){const q=[0,1,2,3].map(j=>glide(seq.map(v=>VOW[v][j]),k)*size);F.forEach((f,j)=>f.set(q[j]*(1+.03*Math.sin(t*9+j)),[5,7,9,9][j]));br.set(q[1]*1.4,1.2)}
    if(!(i%180))jit=jit*.6+nz1()*(o.rough??.06);
    const f0=glide(o.f,k)*(1+jit+.02*Math.sin(t*(o.vib||5)*TAU));ph+=f0/SR;if(ph>=1){ph-=1;sub=Math.random()<(o.fry??.4)?rndv(.25,.7):1;last=nz1()*.25}
    const p=ph<.62?Math.sin(ph/.62*3.1416)**2*(1+last):-.5*Math.exp(-(ph-.62)*16),nn=nz1();
    let x=p*sub+nn*(o.air??.22)*(.35+.65*(ph<.5));x=Math.tanh(x*(o.drive||1.6));
    let y=0;for(let j=0;j<4;j++)y+=F[j].run(x)*A[j];y+=chest_.run(x)*(o.low??.5)+br.run(nn)*(o.wet??.1);
    if(o.gargle)y*=1-.55*Math.max(0,Math.sin(t*TAU*(o.gargle+4*Math.sin(t*3)))**3);
    return Math.tanh(y*1.7)*hump(k,o.at||.12,o.re||.4)*(o.env?glide(o.env,k):1)});
}
const rndv=(a,b)=>a+Math.random()*(b-a);
// a phone's speaker plays almost nothing below 300 Hz: lift what is above it, so weight is still heard there
const LIFT={groan:5,roar:7,grunt:9,growl:7,death:3,snarl:2,bell:5,drum:0,chant:2.4,cello:3,creak:2.4,chains:2.5,stone:2.4,plank:2,bigboom:3,slam:2.4,hurtme:1.6,gib:1.6,blood:2,knock:2.4,flap:1.5,shatter:1.8},lift=(o,k)=>{const h=new Res().set(420,.7);for(let i=0;i<o.length;i++)o[i]=Math.tanh((o[i]+h.hp(o[i])*k)*.95);return level(o)};
const make=(n,k,f)=>RECIPE[n]=[k,LIFT[n]?i=>lift(f(i),LIFT[n]):f];
// a struck thing: ringing partials [ratio, loudness, seconds] and a knock of noise
const struck=(d,f,P,nk=[2000,1,.02,.5],dr=1)=>{const r=new Res().set(nk[0],nk[1]),q=P.map(()=>Math.random()*TAU);return bakeS(d,t=>{let y=0;for(let i=0;i<P.length;i++)y+=Math.sin(TAU*f*P[i][0]*t+q[i])*P[i][1]*Math.exp(-t/P[i][2]);return Math.tanh((y+r.run(nz1())*Math.exp(-t/nk[2])*nk[3]*3)*dr)})};
// meat: a burst of wet little pops
const flesh=(d,n,lo,hi,thud=.8)=>{const pops=[...Array(n)].map(()=>[rndv(0,d*.6)**1.3,rndv(lo,hi),rndv(.3,1),rndv(.008,.03)]),r=new Res().set(rndv(500,900),1.1),b=new Res().set(2400,.8);return bakeS(d,(t,k)=>{let y=Math.sin(TAU*(48*t+34*(1-Math.exp(-t*30))/9))*Math.exp(-t*22)*thud*1.4+(r.run(nz1())*1.5+b.run(nz1())*.5)*Math.exp(-t*24);for(const[a,f,v,s]of pops){const u=t-a;if(u>0&&u<s*6)y+=Math.sin(TAU*f*u*(1+u*14))*v*.5*Math.exp(-u/s)*Math.min(1,u*900)}return Math.tanh(y*1.4)*Math.min(1,(1-k)*5)})};
const crunch=(d,n,lo,hi,q=3,fall=9)=>{const c=[...Array(n)].map(()=>[rndv(0,d*.7)**1.4,rndv(lo,hi),rndv(.3,1)]).sort((a,b)=>a[0]-b[0]),r=new Res();let j=0,e=0;return bakeS(d,t=>{while(j<n&&t>=c[j][0]){r.set(c[j][1],q);e=c[j][2];j++}e*=.9965;return Math.tanh(r.run(nz1())*e*5*Math.exp(-t*fall*.35))})};
const burstS=(d,f,low=1,dirt=1)=>{const a=new Res(),b=new Res().set(220,.8),db=[...Array(16)].map(()=>[rndv(.12,d*.7),rndv(300,1800),rndv(.05,.3)]),c=new Res();let e=0,j=0;db.sort((x,y)=>x[0]-y[0]);return bakeS(d,(t,k,i)=>{if(!(i&31))a.set(180+f*Math.exp(-t*7),.7);while(j<16&&t>=db[j][0]){c.set(db[j][1],4);e=db[j][2]*dirt;j++}e*=.9975;const n=nz1();return Math.tanh((a.lp(n)*2.6*Math.exp(-t*5/d)+Math.sin(TAU*(30*t+(1-Math.exp(-t*11))*7))*1.5*low*Math.exp(-t*4.2)+b.run(n)*.8*Math.exp(-t*2.6)+c.run(n)*e*3)*(1.6+2.4*Math.exp(-t*26)))*Math.min(1,(1-k)*4)})};
const sweep=(d,f,q,sh,am=0)=>{const r=new Res(),l=new Res();return bakeS(d,(t,k,i)=>{if(!(i&31)){const c=glide(f,k);r.set(c,q);l.set(c*.42,q)}const n=nz1();return(r.run(n)*1.6+l.run(n))*glide(sh,k)*(am?1-.6*(.5+.5*Math.sin(t*TAU*am)):1)})};
// a spell: a gliding, frequency-modulated body, a rush of air, a snap at the front, and a tail that rings
const spellS=o=>()=>{const R=new Res(),d=o.d||.5,sn=new Res().set(o.snap?.[0]||3000,.8),W=(o.ring||[]).map(f=>[f*rndv(.99,1.01),Math.random()*6]);let p=0,m=0;const v=rndv(.94,1.06);return bakeS(d,(t,k,i)=>{if(!(i&31))R.set(glide(o.air||[1200,400],k),o.q||1.2);const f=glide(o.f,Math.min(1,t/(o.fd||d)))*v;m+=f*(o.ratio||1.5)/SR;p+=f/SR;const e=Math.exp(-t*(o.dec||7))*Math.min(1,t/(o.at||.003));let y=Math.sin(TAU*p+Math.sin(TAU*m)*(o.fm||0)*Math.exp(-t*(o.fmd||8)))*e*(o.body??1);y+=R.run(nz1())*(o.wind??.8)*glide(o.wenv||[1,.4,0],k)*2;if(o.snap)y+=sn.run(nz1())*Math.exp(-t*160)*o.snap[1]*4;for(const[a,q]of W)y+=Math.sin(TAU*a*t+q)*(o.rv||.2)*Math.exp(-t*(o.rd||5))*Math.min(1,t*60);if(o.crackle&&Math.random()<o.crackle*(1-k))y+=nz1()*2.2;if(o.trem)y*=1-.5*(.5+.5*Math.sin(TAU*o.trem*t));return Math.tanh(y*(o.drive||1.3))})};

make('groan',8,i=>voice({d:rndv(1.3,2.3),f:[[72,88,64],[95,80,70,58],[62,74,92,60],[110,96,78]][i%4].map(f=>f*rndv(.88,1.12)),say:['uoau','uaro','orou','aoru'][i%4],size:rndv(.8,.96),rough:.07,fry:.5,gargle:i%2?rndv(17,26):0,at:.25,re:.5,wet:.16,low:.7}));
make('snarl',6,i=>voice({d:rndv(.55,.85),f:[105,178,150,92].map(f=>f*rndv(.85,1.2)),say:['raea','oaer','aear'][i%3],size:rndv(.84,1),rough:.12,fry:.55,air:.4,drive:3.2,at:.1,re:.35,gargle:i%2?31:0,low:.6}));
make('pain',6,i=>voice({d:rndv(.24,.42),f:[185,150,96].map(f=>f*rndv(.8,1.2)),say:['ao','ea','au'][i%3],size:rndv(.82,1),rough:.12,fry:.4,air:.35,drive:2.6,at:.04,re:.6}));
make('death',7,i=>voice({d:rndv(.9,1.6),f:[[170,150,95,55],[130,190,120,60],[150,105,80,48]][i%3].map(f=>f*rndv(.85,1.15)),say:['aaou','eaou','aoru'][i%3],size:rndv(.8,.98),rough:.1,fry:.65,air:.35,drive:2.2,at:.04,re:.65,gargle:i%2?22:0,wet:.2}));
make('roar',3,i=>voice({d:rndv(2.1,2.7),f:[46,74,66,40].map(f=>f*rndv(.9,1.1)),say:'uoaaou',size:.62,rough:.11,fry:.6,air:.5,drive:4,at:.12,re:.5,low:1.3,chest:75,gargle:19}));
make('grunt',4,()=>voice({d:.6,f:[58,72,44].map(f=>f*rndv(.9,1.1)),say:'uou',size:.64,rough:.1,fry:.6,air:.4,drive:3,at:.08,re:.5,low:1.2,chest:80}));
make('bark',5,()=>voice({d:rndv(.2,.32),f:[190,330,150].map(f=>f*rndv(.85,1.15)),say:'uao',size:.92,rough:.1,fry:.3,air:.5,drive:3.6,at:.05,re:.6,low:.7}));
make('growl',4,()=>voice({d:rndv(.8,1.3),f:[62,70,58].map(f=>f*rndv(.9,1.2)),say:'rur',size:.8,rough:.05,fry:.8,air:.35,drive:3,gargle:27,at:.2,re:.4,low:.9,chest:110}));
make('howl',3,()=>voice({d:rndv(2.2,3),f:[230,420,455,430,300].map(f=>f*rndv(.95,1.05)),say:'uuoou',size:.95,rough:.008,fry:.02,air:.1,vib:4.4,at:.15,re:.4,low:.2,drive:1.1}));
make('yelp',3,()=>voice({d:.32,f:[420,620,300].map(f=>f*rndv(.9,1.1)),say:'eau',size:1.05,rough:.05,fry:.1,air:.25,at:.05,re:.7,drive:2}));
make('screech',3,()=>voice({d:rndv(.7,1),f:[320,760,690,280].map(f=>f*rndv(.9,1.1)),say:'eiea',size:1.15,rough:.16,fry:.35,air:.7,drive:4,at:.06,re:.5,low:.1}));
make('whisper',4,i=>voice({d:rndv(1.4,2),f:[130,118],say:['iaueoi','uoiaeu','aeiuoa','oiueia'][i%4],size:1.05,rough:.1,air:1.6,fry:.95,drive:1,at:.25,re:.4,low:0,wet:.7,env:[.3,1,.5,1,.4,.9,.2]}));
make('hurtme',4,()=>voice({d:rndv(.26,.4),f:[150,175,110].map(f=>f*rndv(.92,1.1)),say:'uao',size:1.02,rough:.05,fry:.15,air:.45,drive:1.8,at:.05,re:.6}));
make('chant',2,i=>{const v=[0,1,2,3,4].map(()=>[rndv(.992,1.008),Math.random()]),F=[0,1,2].map(j=>new Res().set(VOW[i?'a':'o'][j]*.95,8)),n=4*SR,o=new Float32Array(n);for(let q=0;q<n;q++){const t=q/SR;let x=0;for(const a of v){a[1]+=110*a[0]*(1+.006*Math.sin(t*TAU*4.7+a[0]*900))/SR;a[1]%=1;x+=a[1]<.5?Math.sin(a[1]*TAU)**2:0}x=x*.4+nz1()*.03;o[q]=(F[0].run(x)+F[1].run(x)*.6+F[2].run(x)*.22)*Math.min(1,t/.7,(4-t)/1.6)}return level(o)});
make('cello',2,()=>{const l=new Res().set(900,.8),b=new Res().set(290,2.5);let a=0,c=0;return bakeS(2.4,(t,k)=>{const f=110*(1+.005*Math.sin(t*TAU*5.2)*Math.min(1,t*2));a=(a+f/SR)%1;c=(c+f*1.004/SR)%1;const x=a+c-1+nz1()*.05;return(l.lp(x)+b.run(x)*.7)*Math.min(1,t/.09)*Math.min(1,(1-k)*2.6)})});
make('drum',3,()=>{const r=new Res().set(420,.8);return bakeS(.9,t=>Math.tanh((Math.sin(TAU*(52*t+(1-Math.exp(-t*34))*1.9))*Math.exp(-t*6)*1.6+r.run(nz1())*Math.exp(-t*30)*3.4+Math.sin(TAU*(210*t+(1-Math.exp(-t*30))*3))*Math.exp(-t*13)*.75+Math.sin(TAU*425*t)*Math.exp(-t*20)*.4)*1.4))});
make('chime',1,()=>struck(2.4,440,[[1,.6,.9],[2.76,.3,.5],[5.4,.16,.25],[1.003,.4,1.1]],[4000,1,.01,.15]));
make('bell',1,()=>struck(6,98,[[.5,.5,3.2],[1,.7,2.4],[1.006,.5,2.6],[1.19,.4,1.7],[1.5,.24,1.2],[2,.5,1.5],[2.01,.3,1.4],[2.52,.2,.8],[2.98,.2,.7],[4.1,.14,.45],[5.3,.1,.28],[6.7,.07,.18]],[1300,.8,.03,.7],1.1));
make('squelch',6,()=>flesh(rndv(.22,.38),7,140,700));make('gib',4,()=>flesh(rndv(.6,.85),20,90,620,1.3));
make('crack',5,()=>crunch(rndv(.12,.2),7,1100,3400,3.4,12));make('shatter',3,()=>{const P=[...Array(15)].map(()=>[rndv(.6,4.2),rndv(.05,.2),rndv(.04,.3)]);const a=struck(.9,1500,P,[5200,.7,.05,1]),b=crunch(.9,26,2600,8000,6,5);for(let i=0;i<a.length&&i<b.length;i++)a[i]=a[i]*.6+b[i]*.6;return level(a)});
make('thud',4,()=>{const r=new Res().set(rndv(260,380),.8),h=new Res().set(rndv(620,900),1);return bakeS(.36,t=>Math.tanh((Math.sin(TAU*(44*t+(1-Math.exp(-t*40))*1.1))*Math.exp(-t*15)*1.1+r.lp(nz1())*Math.exp(-t*26)*1.7+h.run(nz1())*Math.exp(-t*38)*2.6)*1.5))});
make('stone',6,()=>{const r=new Res().set(rndv(700,1100),1),h=new Res().set(rndv(2600,3800),1.4),g=rndv(.02,.05);return bakeS(.17,t=>r.lp(nz1())*Math.exp(-t*70)*1.5+h.run(nz1())*(Math.exp(-t*190)+.35*Math.exp(-((t-g)**2)*9000))*1.1+Math.sin(TAU*90*t)*Math.exp(-t*50)*.6)});
make('snow',6,()=>crunch(rndv(.18,.26),34,900,3000,1.3,5));make('plank',4,()=>struck(.24,rndv(95,125),[[1,1,.05],[2.3,.5,.035],[3.9,.3,.02]],[900,1,.018,.7]));
make('drag',5,()=>sweep(rndv(.3,.45),[500,900,420],.8,[0,1,.5,.8,0],0));
make('smash',4,()=>{const a=struck(.55,rndv(130,175),[[1,.8,.08],[2.4,.6,.06],[4.3,.5,.04],[6.8,.3,.03]],[1300,.7,.04,1.2],1.5),b=crunch(.55,15,700,3600,4,7);for(let i=0;i<a.length&&i<b.length;i++)a[i]=a[i]*.7+b[i]*.6;return level(a)});
make('hammer',3,()=>struck(.3,rndv(210,250),[[1,.8,.06],[2.7,.5,.04],[7.1,.4,.05]],[2600,1,.012,.9],1.3));
make('dirt',3,()=>{const a=crunch(1.1,60,250,1500,1,2),b=new Res().set(130,1);for(let i=0;i<a.length;i++)a[i]=a[i]*.7+b.lp(nz1())*Math.sin(i/a.length*3.14)*1.2;return level(a)});
make('boom',4,()=>burstS(1.5,2600));make('bigboom',2,()=>burstS(2.6,1700,1.6,1.4));make('slam',3,()=>burstS(.8,900,1.3,.6));
make('clang',3,()=>struck(1.1,rndv(560,680),[[1,.6,.3],[1.52,.5,.36],[2.43,.5,.24],[3.31,.36,.2],[4.77,.3,.14],[6.9,.22,.08]],[5200,.8,.012,1],1.3));
make('swing',3,()=>sweep(rndv(.24,.32),[350,1500,500],1.4,[0,.3,1,.1,0]));make('gust',3,()=>sweep(1.3,[260,900,320],.9,[0,1,.5,0]));make('flap',3,()=>sweep(.3,[130,420,160],.8,[0,1,.15,.5,0]));
make('heart',1,()=>bakeS(.5,t=>Math.tanh((Math.sin(TAU*46*t)*Math.exp(-t*20)*Math.min(1,t*160)+(t>.17?Math.sin(TAU*39*(t-.17))*Math.exp(-(t-.17)*18)*.8:0)+Math.sin(TAU*390*t)*Math.exp(-t*55)*.55+(t>.17?Math.sin(TAU*340*(t-.17))*Math.exp(-(t-.17)*50)*.42:0))*1.6)));
make('coin',3,()=>struck(.5,rndv(2100,2500),[[1,.5,.12],[1.47,.4,.16],[2.63,.3,.07]],[6000,1,.006,.5]));make('page',2,()=>sweep(.4,[1800,4200,2200],.9,[0,1,.2,.7,0]));make('knock',2,()=>struck(.2,150,[[1,1,.05],[1.9,.4,.03]],[600,1,.02,.5]));
make('drip',3,()=>{const f=rndv(900,1500);return bakeS(.2,t=>Math.sin(TAU*f*t*(1+t*5))*Math.exp(-t*34))});make('chains',2,()=>{const o=new Float32Array(1.4*SR|0);for(let k=0;k<13;k++){const g=struck(.16,rndv(1400,3300),[[1,.5,.03],[1.7,.4,.04]],[5000,1,.01,.6]),a=rndv(0,1.15)*SR|0,v=rndv(.2,1);for(let i=0;i<g.length&&a+i<o.length;i++)o[a+i]+=g[i]*v}return level(o)});
make('creak',3,()=>{let p=0;const r=new Res().set(rndv(600,900),7),b=new Res().set(1700,6),n=bakeS(1.1,(t,k)=>{p+=glide([34,58,42,75],k)/SR;const x=p%1<.06?1:0;return(r.run(x)+b.run(x)*.6)*hump(k,.2,.3)});return n});make('crow',2,i=>{const a=voice({d:.34,f:[330,300,240],say:'aae',size:1.3,rough:.2,fry:.7,air:.6,drive:4,at:.08,re:.4,low:0}),o=new Float32Array(1.4*SR|0);for(let k=0;k<3-i;k++)for(let j=0;j<a.length;j++)o[(k*.42*SR|0)+j]+=a[j]*(1-k*.2);return level(o)});

// ---- the spells ----
for(const[k,n,o]of[
  ['bolt',3,{d:.42,f:[620,150],fd:.16,fm:3,ratio:2.01,dec:12,air:[4200,700],wenv:[1,.25,0],snap:[2600,.7],ring:[1240,1865],rv:.1,rd:9}],
  ['frost',3,{d:.6,f:[1500,900],body:.25,dec:9,air:[7600,2600],q:2,wenv:[1,.5,.2,0],snap:[6500,.8],ring:[2093,3140,4310],rv:.16,rd:7,crackle:.02}],
  ['fire',3,{d:.85,f:[130,52],dec:5,fm:1.2,ratio:.5,air:[420,1700,500],q:.7,wenv:[.4,1,.5,0],wind:1.4,crackle:.012,drive:1.8}],
  ['chain',3,{d:.5,f:[210,90],fm:9,ratio:7.1,fmd:5,dec:8,air:[6500,1800],q:.8,snap:[4200,1.3],crackle:.09,drive:2.4,trem:47}],
  ['swarm',3,{d:.5,f:[520,1040,780],fm:.8,ratio:3,dec:6,at:.03,air:[2600,3800],wind:.3,ring:[1560,2340],rv:.12}],
  ['beam',3,{d:.2,f:[196,200],fm:2.2,ratio:2,fmd:1,dec:7,at:.03,air:[3400,3000],wind:.35,drive:1.6}],
  ['rift',2,{d:1.4,f:[240,34],fm:4,ratio:.51,fmd:1.5,dec:1.8,at:.06,air:[200,2400,160],q:2.2,wenv:[.2,1,0],drive:2.2}],
  ['grasp',2,{d:1.1,f:[70,44],fm:3,ratio:1.41,fmd:2,dec:3,air:[240,700,160],q:.7,wenv:[1,.7,.4,0],wind:1.4,crackle:.02,drive:2.2}],
  ['spear',3,{d:.6,f:[1900,420],fd:.1,body:.5,dec:15,air:[7000,1500],q:1.8,snap:[5200,1.4],ring:[1660,2490,3730],rv:.2,rd:8}],
  ['avalanche',2,{d:1.8,f:[62,38],dec:1.7,at:.1,air:[180,620,240],q:.6,wenv:[.3,1,.7,0],wind:2,crackle:.03,drive:2}],
  ['aurora',2,{d:2.2,f:[392,396],body:.15,dec:1.4,at:.2,air:[3200,5200],q:3,wenv:[0,.4,.2,0],wind:.3,ring:[392,494,587,880,1175],rv:.22,rd:1.6}],
  ['hex',3,{d:.6,f:[330,62],fm:6,ratio:1.33,fmd:5,dec:6,air:[1700,240],q:2,snap:[1500,.6],drive:2,trem:23}],
  ['saw',3,{d:.6,f:[820,1480,900],fm:1.4,ratio:2.76,dec:6,air:[5200,2600],q:3.5,wind:.6,ring:[2210,3330],rv:.15,trem:31}],
  ['barrage',4,{d:.17,f:[760,230],fm:2.4,ratio:1.5,dec:24,air:[3600,900],snap:[3400,.8]}],
  ['wyrm',4,{d:.4,f:[88,70],fm:2,ratio:.7,dec:4,at:.04,air:[520,1100,420],q:.6,wenv:[.5,1,0],wind:1.7,crackle:.02,drive:2}],
  ['gale',2,{d:1.1,f:[210,120],body:.2,dec:4,air:[300,2400,500],q:1.6,wenv:[.2,1,.4,0],wind:1.8}],
  ['storm',2,{d:2,f:[52,84,48],fm:2,ratio:.5,dec:1.2,at:.2,air:[180,760,300],q:.8,wenv:[.2,1,.8,0],wind:1.9,crackle:.02,drive:2}],
  ['meteor',2,{d:1.1,f:[980,130],body:.5,dec:2,at:.05,air:[3000,380],q:1.2,wenv:[.2,.6,1,0],wind:1.4,crackle:.01,drive:1.8}],
  ['ember',4,{d:.26,f:[300,110],fm:1.6,ratio:.5,dec:14,air:[900,2600],q:.8,wenv:[1,.4,0],snap:[1800,.6],crackle:.03}],
  ['bone',4,{d:.24,f:[340,120],fm:3,ratio:3.7,fmd:30,dec:22,air:[2600,700],snap:[2100,1.4],ring:[910,1430],rv:.2,rd:30}],
  ['needle',4,{d:.24,f:[2400,420],fd:.06,fm:2,ratio:1.7,dec:20,air:[7000,2400],q:2.4,snap:[6200,1],crackle:.03}],
  ['rime',2,{d:.9,f:[900,300],body:.2,dec:5,air:[7600,1300],q:1.6,wenv:[1,.6,.2,0],wind:1.2,ring:[2637,3520,5274],rv:.15,rd:4,crackle:.03}],
  ['blood',3,{d:.32,f:[92,140],fm:1.4,ratio:.5,dec:7,at:.02,air:[380,900],wind:.8,drive:2.4}],
  ['shade',2,{d:1.2,f:[420,58],fm:1.6,ratio:1.01,fmd:2,dec:2.4,at:.03,air:[900,140],q:2.6,wenv:[.6,1,0]}],
  ['tollS',2,{d:1.8,f:[196,194],fm:1.8,ratio:1.4,fmd:3,dec:1.8,air:[900,200],wind:.5,ring:[392,466,588],rv:.3,rd:1.5,snap:[900,.8]}],
  ['blink',2,{d:.45,f:[180,980],fd:.2,fm:2,ratio:1.5,dec:8,air:[500,6500,1500],q:2,wenv:[.4,1,0]}],
  ['raise',2,{d:1.4,f:[98,196],fm:1.2,ratio:1.5,fmd:1,dec:1.4,at:.2,air:[500,3200],wenv:[.2,1,0],ring:[392,588,784],rv:.2,rd:1.6}],
  ['zap',3,{d:.6,f:[90,46],fm:12,ratio:9,fmd:7,dec:6,air:[7600,900],q:.6,snap:[3600,2],crackle:.12,drive:3}]
])make(k,n,spellS(o));

const get=n=>{const b=BANK[n]||(BANK[n]=[]),[k,f]=RECIPE[n];if(!b.length)b.push(f(0));return b[Math.random()*b.length|0]};
// the rest of the takes are made a few at a time, so nothing stutters
const stock=()=>{const t0=performance.now();for(const n in RECIPE){const b=BANK[n]||(BANK[n]=[]);while(b.length<RECIPE[n][0]){if(performance.now()-t0>9)return setTimeout(stock,24);b.push(RECIPE[n][1](b.length))}}stock.done=1};
const bufs=new Map(),asBuf=a=>{let b=bufs.get(a);if(!b){b=AC.createBuffer(1,a.length,SR);b.getChannelData(0).set(a);bufs.set(a,b)}return b};
function hall(m){ // the echo of the place: a long stone vault, or snow and far cliffs
  const n=AC.sampleRate*(m?1.7:2.6)|0,b=AC.createBuffer(2,n,AC.sampleRate);for(let c=0;c<2;c++){const d=b.getChannelData(c);let l=0;for(let i=0;i<n;i++){const t=i/AC.sampleRate,k=clamp(.62-t*.28,.06,1)*(m?.6:1);l+=(nz1()-l)*k;d[i]=l*Math.exp(-t*(m?4.6:2.35))*Math.min(1,t*70)*(m?.6:.8)}for(let k=0;k<(m?5:11);k++){const t=m?rndv(.12,.55):rndv(.009,.09),i=t*AC.sampleRate|0;for(let j=0;j<40;j++)d[i+j]+=nz1()*(m?.8:1.1)*(1-t)*Math.exp(-j/12)}}return b}
function audio(){if(AC){AC.resume();return}try{AC=new(window.AudioContext||webkitAudioContext)();master=AC.createGain();master.gain.value=vol();
  const co=AC.createDynamicsCompressor();co.threshold.value=-16;co.ratio.value=5;co.attack.value=.004;co.release.value=.18;const lim=AC.createWaveShaper(),cv=new Float32Array(1025);for(let i=0;i<1025;i++){const x=i/512-1;cv[i]=Math.tanh(x*1.15)*.97}lim.curve=cv;lim_=lim;master.connect(co);co.connect(lim);lim.connect(AC.destination);
  dry=AC.createGain();dry.connect(master);wet=AC.createGain();conv=AC.createConvolver();const wl=AC.createBiquadFilter();wl.type='highpass';wl.frequency.value=130;wet.connect(wl);wl.connect(conv);const wo=AC.createGain();wo.gain.value=.95;conv.connect(wo);wo.connect(master);musG=AC.createGain();musG.connect(master);const ms=AC.createGain();ms.gain.value=.35;musG.connect(ms);ms.connect(wet);
  noiseB=AC.createBuffer(1,AC.sampleRate*2,AC.sampleRate);const d=noiseB.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=nz1();
  const loop=(f,q,type)=>{const n=AC.createBufferSource(),b=AC.createBiquadFilter(),g=AC.createGain();n.buffer=noiseB;n.loop=true;b.type=type;b.frequency.value=f;b.Q.value=q;g.gain.value=0;n.connect(b);b.connect(g);g.connect(master);n.start(0,Math.random());return[g,b]};
  [windG,windF]=loop(380,.9,'bandpass');whistG=loop(1050,16,'bandpass');
}catch{AC=null}}
// ---- playing: nearer is louder and brighter, walls muffle, the hall answers ----
let live=0;const recent={};
function play(n,o={}){
  if(!AC||live>34)return;const now=AC.currentTime,gap=o.gap??.03;if(recent[n]&&now<recent[n]+gap)return;recent[n]=now;
  let v=o.v??.5,pan=o.pan||0,cut=0,far=0;if(o.p){const dx=o.p.x-P.pos.x,dz=o.p.z-P.pos.z,d=Math.hypot(dx,dz)||1,side=(dx*Math.cos(P.yaw)-dz*Math.sin(P.yaw))/d,back=(dx*Math.sin(P.yaw)+dz*Math.cos(P.yaw))/d;pan=side*.85*Math.min(1,d/1.5);const wall=d>2.5&&!clearLine(o.p.x,o.p.z,P.pos.x,P.pos.z);v*=1/(1+d*(o.roll||.13))*(wall?.62:1);cut=Math.max(500,15000*Math.exp(-d/16)*(wall?.3:1)*(back>.3?.62:1));far=Math.min(1,d/18)}
  if(v<.006)return;const s=AC.createBufferSource(),g=AC.createGain();s.buffer=asBuf(get(n));s.playbackRate.value=(o.rate||1)*(1+(Math.random()-.5)*(o.vary??.12));let q=s;if(cut&&cut<11000){const f=AC.createBiquadFilter();f.type='lowpass';f.frequency.value=cut;f.Q.value=.4;q.connect(f);q=f}
  g.gain.value=v;q.connect(g);out(g,pan,(o.wet??.22)+far*.35,o.bus);live++;s.onended=()=>{live--;g.disconnect()};s.start(now+(o.at||0));return s}
function out(g,pan,w,bus){let q=g;if(AC.createStereoPanner&&pan){q=AC.createStereoPanner();q.pan.value=clamp(pan,-1,1);g.connect(q)}q.connect(bus||dry);if(w>0){const k=AC.createGain();k.gain.value=w;q.connect(k);k.connect(wet)}}
function env(v,t,pan=0){const g=AC.createGain(),n=AC.currentTime,a=Math.min(.012,t*.15);g.gain.setValueAtTime(.0001,n);g.gain.exponentialRampToValueAtTime(Math.max(.0002,v),n+a);g.gain.exponentialRampToValueAtTime(.0001,n+t);out(g,pan,.3);return g}
function tone(f,f2,t,v=.2,type='sine',pan=0){if(!AC)return;const n=AC.currentTime,harsh=type==='square'||type==='sawtooth',e=env(v*(harsh?.75:.8),t,pan);let to=e;if(harsh){to=AC.createBiquadFilter();to.type='lowpass';to.frequency.setValueAtTime(Math.min(5200,f*5),n);to.frequency.exponentialRampToValueAtTime(Math.max(120,Math.min(f,f2)*2.2),n+t);to.connect(e)}
  for(const[k,a]of harsh?[[1,.6],[1.007,.5]]:[[1,.72],[1.004,.3],[2.005,.13]]){const o=AC.createOscillator(),g=AC.createGain();g.gain.value=a;o.type=type;o.frequency.setValueAtTime(f*k,n);o.frequency.exponentialRampToValueAtTime(Math.max(20,f2*k),n+t);o.connect(g);g.connect(to);o.start();o.stop(n+t)}}
function hiss(f,f2,t,v=.2,q=1,pan=0,type='bandpass'){if(!AC)return;const s=AC.createBufferSource(),b=AC.createBiquadFilter(),n=AC.currentTime;s.buffer=noiseB;s.loop=true;b.type=type;b.Q.value=q;b.frequency.setValueAtTime(f,n);b.frequency.exponentialRampToValueAtTime(Math.max(30,f2),n+t);s.connect(b);b.connect(env(v,t,pan));s.start(n,rnd(1.4));s.stop(n+t)}
const place=p=>{const dx=p.x-P.pos.x,dz=p.z-P.pos.z,d=Math.hypot(dx,dz)||1;return[(dx*Math.cos(P.yaw)-dz*Math.sin(P.yaw))/d*.8,1/(1+d*.13)]};
const SND={
  boom(p){play('boom',{p,v:.95,wet:.4,roll:.08})},big(p){play('bigboom',{p,v:1,wet:.5,roll:.05})},
  hit(z){play(z&&z.type==='garg'?'stone':'squelch',{p:z&&z.pos,v:.5,roll:.05,vary:.3,gap:.05});if(z&&Math.random()<.3)SND.cry(z)},crit(z){play('crack',{p:z&&z.pos,v:.62,roll:.05,vary:.2});play('squelch',{p:z&&z.pos,v:.42,roll:.05});play('knock',{v:.16,rate:2.6,wet:0})},
  cry(z){const n=z.dog?'yelp':z.type==='garg'?'stone':z.type==='wraith'?'whisper':z.big?'grunt':'pain';play(n,{p:z.pos,v:.5,rate:z.vo,gap:.16})},
  groan(p,z){if(z&&z.type==='garg')return play('creak',{p,v:.4,rate:.6});if(z&&z.type==='wraith')return play('whisper',{p,v:.55,wet:.7});play(z&&z.big?'roar':'groan',{p,v:z&&z.big?.6:.72,rate:z&&z.vo,wet:.34,gap:.35});if(z)z.jo=1.1},
  snarl(z){play(z.dog?'bark':z.big?'grunt':'snarl',{p:z.pos,v:.72,rate:z.vo,gap:.12});play('swing',{p:z.pos,v:.3,rate:z.big?.6:.95,at:z.big?.8:.38})},
  die(p,z){play('gib',{p,v:.6,vary:.25});if(z&&z.dog)play('yelp',{p,v:.55,rate:.9});else if(z&&z.big)play('roar',{p,v:.8,rate:.85});else if(z&&z.type==='garg')play('smash',{p,v:.6,rate:.6});else if(z&&z.type==='wraith')play('screech',{p,v:.4,rate:.7,wet:.7});else play('death',{p,v:.62,rate:z&&z.vo,gap:.1,wet:.32});if(z&&z.type!=='garg'&&z.type!=='wraith')play('thud',{p,v:.5,at:.52})},
  wood(p){play('smash',{p,v:.75})},mend(p){play('hammer',{p,v:.6})},hurt(){play('thud',{v:.8,wet:.1});play('squelch',{v:.4,wet:.1});play('hurtme',{v:.5,wet:.12,gap:.25})},
  buy(){play('coin',{v:.3});play('coin',{v:.24,at:.07,rate:1.25});play('chime',{v:.2,rate:1.19,at:.1})},no(){play('knock',{v:.5,wet:.1});play('knock',{v:.4,at:.11,rate:.8,wet:.1,gap:0})},
  bell(){play('bell',{v:.8,wet:.5,vary:0,gap:.2})},drop(){[1,1.335,2].forEach((r,i)=>play('chime',{v:.26,rate:r,at:i*.1,vary:0,gap:0}))},
  step(z){const big=z.big,s=mapId?'snow':'stone';play(big?'slam':s,{p:z.pos,v:big?.42:.2,rate:big?rndv(.8,1):rndv(.75,.95),roll:.3,gap:.05,wet:big?.4:.2});if(!big&&!z.dog&&z.ch&&z.ch.lm>.3&&Math.random()<.6)play('drag',{p:z.pos,v:.13,roll:.3,gap:.12})},
  walk(run){const y=groundAt(P.pos.x,P.pos.z);play(mapId?(y>.5?'plank':'snow'):'stone',{v:run?.26:.17,rate:run?1.05:.95,wet:mapId?.05:.2,gap:.1});if(run)play('drag',{v:.05,rate:1.4,wet:.05})}
};
// ---- what the place itself sounds like ----
function stepAir(dt){
  if(!AC)return;if(revMap!==mapId){revMap=mapId;conv.buffer=hall(mapId)}
  const t=S.time,crypt=P.fy<-3,open_=!crypt&&!!ROOMS[roomOf[I(at(P.pos.x),at(P.pos.z))]]?.dig,g=.5+.5*Math.sin(t*.23)*Math.sin(t*.61+1);wet.gain.setTargetAtTime(mapId?.6:crypt?1.25:open_?.55:.95,AC.currentTime,.4);
  const w=crypt?.012:mapId?.075+g*.09+S.wx*.2:(open_?.05:.028)+g*.03;windG.gain.setTargetAtTime(w,AC.currentTime,.5);windF.frequency.setTargetAtTime((mapId?420:240)+g*(mapId?520:200),AC.currentTime,.7);whistG[0].gain.setTargetAtTime(crypt?0:(mapId?.05:.012)*Math.max(0,g-.45)*(1+S.wx*2),AC.currentTime,.6);whistG[1].frequency.setTargetAtTime(800+g*700,AC.currentTime,.8);
  if((S.airT=(S.airT??5)-dt)<0){S.airT=rnd(5,13);const a=rnd(6.28),r=rnd(16,30),p={x:P.pos.x+Math.cos(a)*r,z:P.pos.z+Math.sin(a)*r},o={pan:rnd(-.8,.8),wet:.9,vary:.25};play(...(crypt?pick([['drip',{...o,v:.3}],['drip',{...o,v:.2}],['chains',{...o,v:.12}],['groan',{...o,v:.08,rate:.7}]]):mapId?pick([['howl',{...o,v:.09,rate:.8}],['creak',{...o,v:.09,rate:.5}],['gust',{...o,v:.25,rate:.6}],['gust',{...o,v:.2}]]):pick([['crow',{...o,v:.1}],['creak',{...o,v:.1}],['chains',{...o,v:.08}],['groan',{...o,v:.07,rate:.75}],['bell',{...o,v:.05,rate:.8}],['gust',{...o,v:.16,rate:.7}]])))}
  if(crypt&&Math.random()<dt*.5)play('drip',{pan:rnd(-.8,.8),v:rnd(.05,.2),wet:.9,vary:.4});
  if(!S.down&&S.hp<maxHp()*.35){if((S.hbT=(S.hbT||0)-dt)<0){S.hbT=.62+S.hp/maxHp();play('heart',{v:.75,wet:0,vary:.02})}}
  const n=Math.floor((P.bob||0)/3.1416*1.15);if(n!==S.stepN){S.stepN=n;const v=Math.hypot(P.vx,P.vz);if(v>1.5&&P.vy===0)SND.walk(v>5.4)}
}
/* ---- music: low voices, a bowed string and a drum that quickens as the dead close in ---- */
const TUNES=[[[110,130.8,164.8],[98,116.5,146.8],[87.3,110,130.8],[82.4,98,123.5]],[[73.4,110,146.8],[87.3,130.8,174.6],[65.4,98,155.6],[77.8,116.5,146.8]]];
function stepMusic(dt){const v=$('mus').value/100;stepAir(dt);if(!AC||!v)return;S.beat=(S.beat||0)-dt;if(S.beat>0)return;const near=zeds.reduce((n,z)=>n+(!z.dead&&z.pos.distanceTo(P.pos)<14),0),h=S.heat=(S.heat||0)+((S.boss?1:clamp(near/9,0,1))-(S.heat||0))*.25;
  S.beat+=S.boss?.3:.42;if(S.beat<0)S.beat=.3;const n=S.bn=(S.bn||0)+1,c=TUNES[mapId][(n>>4)%4],k=n%8,m=(w,f,b,vv,e)=>play(w,{rate:f/b,v:vv*v,bus:musG,wet:0,vary:.004,gap:0,...e});
  if(n%16===0){m('chant',c[0],110,.2+.1*h,{pan:-.3});m('chant',c[1],110,.12+.08*h,{pan:.35})}if(k===0)m('cello',c[0]/2,110,.3);if(k===4)m('cello',c[0]/2*(n%16>8?1.5:1),110,.18);
  if(h>.2&&n%2===0)m('cello',c[(n>>1)%3],110,.16*h,{pan:.2});if(k===0)m('drum',1,1.25,.16+.3*h);if(h>.35&&(k===3||k===6))m('drum',1,1,.34*h);if(h>.7&&k%2===1)m('drum',1.5,1,.13*h);
  if(h<.35&&k===(n>>3)%3*2+1)m('chime',c[2]*4,440,.07,{pan:rnd(-.6,.6)})}

