# Speed: the picture finds the sharpness a machine can hold, quickly, and remembers it
i=s.index("function ease(raw){");j=s.index("function frame(now){",i)
s=s[:i]+r"""// each rung draws fewer pixels than the last; writing and buttons are never touched
const RUNG=isTouch?[1,.88,.77,.67,.6]:[1,.9,.8,.7,.62,.55,.5];let easeN=0,easeT=0,easeQ=0,easeCap=0,easeArea=0,easeW=[];
const area=()=>canvas.width*canvas.height;
function rung(n){eco=n;scl=RUNG[n];size()}
function easeKeep(){store.set('ease',{q:qName,a:area(),e:eco})}
function easeReset(){eco=easeOff=slow=easeN=easeT=easeQ=easeCap=0;easeW.length=0;easeArea=area();rung(0)}
function easeRecall(){easeReset();const k=store.get('ease',null);if(k&&k.q===qName&&k.e>0&&k.e<RUNG.length&&Math.abs(k.a/easeArea-1)<.25)rung(k.e)}
function ease(raw){
  easeW.push(raw);ftm+=raw;if(easeW.length<50&&ftm<1)return;
  // the odd hitch is not the picture's fault: leave out the slowest few
  easeW.sort((a,b)=>a-b);const n=Math.max(1,Math.floor(easeW.length*.94));let a=0;for(let i=0;i<n;i++)a+=easeW[i];a/=n;const T_=ftm;ftm=0;easeW.length=0;if(easeOff)return;
  if(a<=.0195){slow=0;easeQ+=T_;
    // it has kept up for a while: see whether a sharper picture would too, until one does not
    if(eco&&!easeCap&&easeQ>8){easeQ=0;easeT=eco;rung(eco-1)}else if(easeQ>8){easeQ=0;easeT=0;easeKeep()}return}
  if(easeT){easeCap=1;rung(easeT);easeT=easeQ=0;easeKeep();return}
  if(++slow<2)return;slow=easeQ=0;
  if(!easeN){easeN=1;easeA=a}
  if(eco<RUNG.length-1){const want=scl*Math.sqrt(.0155/a);let k=eco+1;while(k<RUNG.length-1&&RUNG[k]>want)k++;rung(k);return}
  easeOff=1;if(a<easeA*.93){easeKeep();return}rung(0)}
addEventListener('resize',()=>{if(easeArea&&Math.abs(area()/easeArea-1)>.25)easeReset()});
"""+s[j:]
r("scl=1;eco=easeOff=slow=0;torchL","easeReset();torchL")
r("$('gfx').value=qName;setQuality(qName);","$('gfx').value=qName;setQuality(qName);easeRecall();")
r("&&raw<.12&&!document.hidden&&finish.done)ease(raw)","&&raw<.3&&!document.hidden&&finish.done)ease(raw)")
# contact shadows stay until the last rungs: they keep feet on the floor
r("if(Q.ao&&eco<2){","if(Q.ao&&eco<4){")
# a stretched picture is sharpened a little more, to keep edges crisp
r("const fxP=pass('t px',`uniform sampler2D t;uniform vec2 px;","const fxP=pass('t px sh',`uniform sampler2D t;uniform vec2 px;uniform float sh;")
r("o+=(o*4.-N-S-E-W)*.16;","o+=(o*4.-N-S-E-W)*sh;")
r("draw(fxP,null,{t:RT.ldr.texture,px:px(RT.ldr)})","draw(fxP,null,{t:RT.ldr.texture,px:px(RT.ldr),sh:.16+(1-scl)*.34})")
# computers get the shorter soft-shadow and reflected-light sums phones already use
r("if(isTouch){const k=T.ShaderChunk.shadowmap_pars_fragment","{const k=T.ShaderChunk.shadowmap_pars_fragment")
r("if(isTouch){T.ShaderLib.physical.uniforms.shU","{T.ShaderLib.physical.uniforms.shU")
r("// phones: the same soft shadow edge","// the same soft shadow edge")
# near things are painted first, so what they hide is not worked out at all
r("const HDR=R.capabilities","R.setOpaqueSort((a,b)=>a.groupOrder-b.groupOrder||a.renderOrder-b.renderOrder||(a.z*(isTouch?60:250)|0)-(b.z*(isTouch?60:250)|0)||a.program.id-b.program.id||a.material.id-b.material.id||a.z-b.z||a.id-b.id);\nconst HDR=R.capabilities")
r("window.gravewick={","window.gravewick={RUNG,setRung:n=>rung(n),easeRecall,")
