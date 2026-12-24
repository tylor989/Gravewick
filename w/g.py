# ================= CLEAR SIGHT: on touch screens, tips and banners stay out of the middle of the view =================
r("window.gravewick={","window.gravewick={banner,toast,")
r("#tiny,#timers{white-space:pre}","""#tiny,#timers{white-space:pre}
/* touch: tips and banners share the empty strip above the horizon, one at a time */
.touching #toast{background:rgba(20,8,12,.5);text-shadow:0 1px 2px #000,0 0 6px #1b0a0e;font-size:15px;line-height:1.25;padding:5px 12px}.touching .banner{text-shadow:0 1px 2px #000,0 0 7px #1b0a0e}
@media (orientation:portrait){.touching #toast{top:232px;max-width:92vw}.touching .banner{top:232px}.touching .banner b{font-size:34px}.touching .banner span{font-size:16px}.touching #boss:not([hidden])~#toast,.touching #boss:not([hidden])~.banner{top:268px}}
@media (orientation:landscape){.touching #toast{top:8px;left:184px;right:262px;width:fit-content;max-width:none;margin:0 auto;transform:none}.touching .banner{top:8px;left:184px;right:262px;padding:0}.touching .banner b{font-size:clamp(26px,4vw,40px)}.touching .banner span{display:block;font-size:15px;line-height:1.2}.touching #boss:not([hidden])~#toast,.touching #boss:not([hidden])~.banner{top:50px}}
@media (orientation:landscape) and (max-width:760px){.touching #toast,.touching .banner span{font-size:13px}}""")
r("function stepToast(dt){","function stepToast(dt){if(touch){const up=$('banner').classList.contains('on');if(up){$('toast').classList.remove('on');return}if(toastT>.35)$('toast').classList.add('on')}")
