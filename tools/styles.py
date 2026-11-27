# -*- coding: utf-8 -*-
"""Shared layout CSS + the five visual directions."""

BASE_CSS = r'''
:root{--barh:40px;--acc:#D6A21E;--acc2:#E9B83A;--acc-ink:#111;--r:0px;--wrap:1320px;--gut:max(5vw,16px);--navbg:rgba(14,14,14,.92)}
*{box-sizing:border-box;min-width:0}
html{overflow-x:clip;scroll-behavior:smooth;scroll-padding-top:calc(84px + var(--barh));-webkit-text-size-adjust:100%}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 var(--fb);overflow-x:clip;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
p{margin:0 0 1em}
ul,ol{margin:0;padding:0;list-style:none}
h1,h2,h3,h4{font-family:var(--fd);margin:0;line-height:1;font-weight:800}
figure{margin:0}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.skip{position:absolute;left:12px;top:-60px;z-index:99;background:var(--acc);color:#111;padding:10px 14px;font-weight:700}
.skip:focus{top:12px}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
.wrap{max-width:calc(var(--wrap) + 2*var(--gut));margin-inline:auto;padding-left:max(var(--gut),env(safe-area-inset-left,0px));padding-right:max(var(--gut),env(safe-area-inset-right,0px))}
.sec{padding-block:clamp(72px,9vw,136px)}
.lbl{font:600 13px/1.3 var(--fb);letter-spacing:.18em;text-transform:uppercase;color:var(--mute);margin:0 0 14px}
.sec-head{margin-bottom:clamp(32px,4vw,56px)}
.sec-head h2{font-size:clamp(40px,5.6vw,84px);text-transform:uppercase;letter-spacing:-.01em;line-height:.92}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.5em;min-height:54px;padding:0 28px;font:700 15px/1.1 var(--fb);letter-spacing:.06em;text-transform:uppercase;text-decoration:none;text-align:center;border:2px solid var(--acc);border-radius:var(--r);cursor:pointer;transition:background .2s,color .2s,border-color .2s,transform .2s}
.btn:active{transform:translateY(1px)}
.btn.sm{min-height:44px;padding:0 18px;font-size:13px}
.btn-acc{background:var(--acc);color:var(--acc-ink)}
.btn-acc:hover{background:var(--acc2);border-color:var(--acc2)}
.btn-ghost{--cl:14px;color:#fff;border-color:transparent;background-origin:border-box;background-repeat:no-repeat;background-image:linear-gradient(var(--acc),var(--acc)),linear-gradient(var(--acc),var(--acc)),linear-gradient(var(--acc),var(--acc)),linear-gradient(var(--acc),var(--acc)),linear-gradient(var(--acc),var(--acc)),linear-gradient(var(--acc),var(--acc)),linear-gradient(var(--acc),var(--acc)),linear-gradient(var(--acc),var(--acc));background-position:0 0,0 0,100% 0,100% 0,0 100%,0 100%,100% 100%,100% 100%;background-size:var(--cl) 2px,2px var(--cl),var(--cl) 2px,2px var(--cl),var(--cl) 2px,2px var(--cl),var(--cl) 2px,2px var(--cl);transition:background-size .25s,color .2s}
.btn-ghost:hover{--cl:24px;color:var(--acc)}
.hero .btn-acc:hover{transform:scale(.95)}
.hero .btn-acc:active{transform:scale(.93)}
.btn-line{background:transparent;color:inherit;border-color:currentColor}
.btn-line:hover{background:var(--acc);border-color:var(--acc);color:#111}
.btn-dark{background:#111;border-color:#111;color:#fff}
.btn-dark:hover{background:#000;border-color:#000;color:var(--acc)}
/* top bar */
.topbar{background:var(--acc);color:#111;min-height:var(--barh);display:grid;place-items:center;padding:6px 16px;text-align:center}
.topbar a{font:700 13px/1.3 var(--fb);letter-spacing:.1em;text-transform:uppercase;text-decoration:none;display:inline-flex;align-items:center;gap:10px;flex-wrap:wrap;justify-content:center}
.topbar strong{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}
.topbar a:hover strong{text-decoration:none}
.topbar svg{transition:transform .2s}
.topbar a:hover svg{transform:translateX(3px)}
@media(max-width:600px){:root{--barh:52px}.topbar a{font-size:11.5px;letter-spacing:.05em;gap:4px 8px}}
/* nav */
.nav{position:fixed;inset:0 0 auto;z-index:60;color:#fff;padding-top:env(safe-area-inset-top,0px);background:linear-gradient(180deg,rgba(0,0,0,.6),rgba(0,0,0,0))}
@supports (animation-timeline:scroll()){.nav{animation:navbg linear both;animation-timeline:scroll();animation-range:0 320px}}
@keyframes navbg{to{background-image:none;background-color:var(--navbg);color:var(--navink,#fff);box-shadow:0 1px 0 var(--navline,rgba(255,255,255,.08))}}
.nav-in{display:flex;align-items:center;gap:28px;height:76px;max-width:calc(var(--wrap) + 2*var(--gut));margin:auto;padding-left:max(var(--gut),env(safe-area-inset-left,0px));padding-right:max(var(--gut),env(safe-area-inset-right,0px))}
.brand{display:block;color:inherit;flex:none}
.logo{display:inline-flex;align-items:center;gap:9px;color:inherit;white-space:nowrap}
.logo-v5{font:800 43px/38.7px 'Barlow Condensed',sans-serif}
.logo-fc{font:700 10px/13px Manrope,sans-serif;letter-spacing:.24em;text-transform:uppercase}
.nav nav{margin-left:auto}
.links{display:flex;gap:clamp(14px,1.6vw,28px);font:600 13px/1 var(--fb);letter-spacing:.12em;text-transform:uppercase}
.links a{text-decoration:none;opacity:.86;padding:8px 0;display:block}
.links a:hover{opacity:1;color:var(--acc)}
.nav-r{display:flex;align-items:center;gap:14px}
.lang{display:flex;border:1px solid color-mix(in srgb,currentColor 35%,transparent);border-radius:var(--r);overflow:hidden}
.lang a{display:grid;place-items:center;min-width:44px;height:40px;font:700 13px/1 var(--fb);letter-spacing:.08em;text-decoration:none}
.lang a[aria-current]{background:var(--acc);color:#111}
.menu{display:none;position:relative}
.menu summary{list-style:none;width:44px;height:44px;display:grid;place-content:center;gap:6px;cursor:pointer}
.menu summary::-webkit-details-marker{display:none}
.menu summary span{display:block;width:24px;height:2px;background:currentColor;transition:transform .2s,opacity .2s}
.menu[open] summary span:nth-child(1){transform:translateY(8px) rotate(45deg)}
.menu[open] summary span:nth-child(2){opacity:0}
.menu[open] summary span:nth-child(3){transform:translateY(-8px) rotate(-45deg)}
.menu-panel{color:#F3F2EE;position:fixed;left:0;right:0;top:calc(76px + var(--barh) + env(safe-area-inset-top,0px));background:#111;padding:20px max(var(--gut),16px) 28px;border-top:1px solid #2a2a2a;display:grid;gap:18px}
.menu-panel ul{display:grid}
.menu-panel a:not(.btn){display:block;padding:12px 0;font:800 30px/1 var(--fd);text-transform:uppercase;text-decoration:none;border-bottom:1px solid #222}
@media(max-width:1120px){.nav nav{display:none}.nav-r{margin-left:auto}.menu{display:block}}
@media(max-width:560px){.nav-cta{display:none}.nav-in{gap:12px}}
/* hero */
.hero{--hh:clamp(620px,min(100svh,177vw),1100px);position:relative;height:var(--hh);color:#fff;overflow:hidden;background:#0b0b0b;isolation:isolate}
.hero-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% var(--hero-y,61%);z-index:-2}
@media(min-aspect-ratio:1/1){.hero{--iw:max(calc(var(--hh)*.9),min(66vw,calc(var(--hh)*1.1)))}.hero-img{inset:auto;right:0;left:auto;top:calc(var(--hh)*.15 - var(--iw)*1.773*.43);width:var(--iw);height:auto;max-width:none;object-fit:fill;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 20%);mask-image:linear-gradient(90deg,transparent 0,#000 20%)}.hero::before{background:linear-gradient(90deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.3) 45%,rgba(0,0,0,.18) 100%),linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 20%,rgba(0,0,0,0) 75%,rgba(0,0,0,.5) 100%)}}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(0,0,0,.74) 0%,rgba(0,0,0,.5) 48%,rgba(0,0,0,.34) 100%),linear-gradient(180deg,rgba(0,0,0,.5) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 72%,rgba(0,0,0,.55) 100%)}
.hero-in{position:relative;height:100%;display:flex;flex-direction:column;padding-top:calc(76px + var(--barh) + env(safe-area-inset-top,0px) + clamp(24px,5vh,64px))}
.kicker{font:600 clamp(12px,1vw,14px)/1 var(--fb);letter-spacing:.26em;text-transform:uppercase;margin:0 0 clamp(14px,2vh,24px)}
.hero h1{font:800 clamp(64px,13.2vw,190px)/.84 'Barlow Condensed',sans-serif;letter-spacing:-.01em;text-transform:uppercase;margin-left:-.04em}
.hero h1 span{display:block}
.hero-row{display:flex;flex-direction:column;align-items:flex-start;gap:clamp(20px,3vh,32px);margin-top:clamp(22px,4vh,40px)}
.lead{max-width:560px;font-size:clamp(16px,1.25vw,18px);line-height:1.5;margin:0;color:rgba(255,255,255,.9)}
.ctas{display:flex;flex-wrap:wrap;gap:12px}
.hero-bar{margin-top:auto;display:flex;justify-content:space-between;align-items:center;gap:16px;border-top:1px solid rgba(255,255,255,.28);padding-block:10px 14px;font-size:14px;font-weight:500}
.hero-bar a{display:inline-flex;align-items:center;gap:10px;min-height:44px;text-decoration:none}
.hero-bar a:hover{color:var(--acc)}
@media(max-width:480px){.ctas{width:100%}.ctas .btn{flex:1 1 100%}.hero-bar{font-size:13px}}
.sec{position:relative;isolation:isolate}
.streak{position:absolute;pointer-events:none;z-index:-1;height:auto}
@media(max-width:760px){.streak{top:-64px!important;bottom:auto!important;right:-16vw!important;left:auto!important;width:62vw!important;z-index:-1!important}.about .streak{top:-8px!important}.streak.left{left:-16vw!important;right:auto!important}}
/* about */
@keyframes shake{0%,34%,100%{transform:rotate(-2deg) translateX(0)}5%{transform:rotate(-4deg) translateX(-5px)}10%{transform:rotate(1deg) translateX(5px)}15%{transform:rotate(-3.5deg) translateX(-4px)}20%{transform:rotate(0) translateX(3px)}26%{transform:rotate(-2.5deg) translateX(-1px)}}
.about-note{animation:shake 1.5s ease-in-out infinite;transform-origin:30% 60%}
.about-grid{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(36px,6vw,96px);align-items:start}
.about .sec-head h2{font-size:clamp(32px,3.6vw,54px);line-height:1}
.about-text p{font-size:17px;max-width:62ch}
.about-pics{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));grid-auto-rows:clamp(56px,6.4vw,96px);gap:12px}
.about-pics figure{overflow:hidden;border-radius:var(--r)}
.about-pics img{width:100%;height:100%;object-fit:cover}
.ap1{grid-column:1/5;grid-row:1/5}.ap2{grid-column:5/7;grid-row:2/6}.ap3{grid-column:1/3;grid-row:5/8}.ap4{grid-column:3/7;grid-row:6/9}
.pillars{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(20px,3vw,40px);margin-top:clamp(56px,7vw,104px)}
.pillars h3,.steps h3{font-size:clamp(24px,2.2vw,30px);text-transform:uppercase;margin:10px 0 10px}
.pillars p,.steps p{color:var(--mute);margin:0;font-size:15.5px}
.num{font:800 clamp(34px,3.4vw,48px)/1 var(--fd);color:var(--acc)}
@media(max-width:960px){.about-grid{grid-template-columns:1fr}.pillars{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.pillars{grid-template-columns:1fr}.about-pics{grid-auto-rows:13vw;gap:8px}}
/* schedule */
.sched-head{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:clamp(28px,3.6vw,48px)}
.sched-head .sec-head{margin:0}
.sched-info{margin:0;color:var(--mute);font-size:15px;text-align:right}
.sched-info strong{color:var(--ink);font-weight:600}
.tt-wrap{overflow-x:auto}
.tt{width:100%;border-collapse:collapse;min-width:960px}
.tt th,.tt td{text-align:left;vertical-align:top;padding:22px 14px}
.tt thead th{font:700 13px/1.2 var(--fb);letter-spacing:.06em;text-transform:uppercase;padding-block:22px}
.tt tbody th{font:700 34px/1 var(--fd);white-space:nowrap;width:96px}
.tt tbody tr+tr th,.tt tbody tr+tr td{border-top:1px solid var(--line)}
.tt td.has-g{padding:6px}
.tt-btn{display:block;width:100%;text-align:left;background:none;border:0;color:inherit;font:inherit;padding:16px 10px;border-radius:var(--r);cursor:pointer;position:relative;transition:background .2s,color .2s,box-shadow .2s}
.tt-btn:hover,.tt-btn:focus-visible{background:var(--acc);color:#111;--mute:#3A2F10;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.tt-btn:hover .who{color:#3A2F10}
.tt-btn::after{content:"+";position:absolute;right:10px;top:12px;font:700 18px/1 var(--fb);opacity:0;transition:opacity .2s}
.tt-btn:hover::after{opacity:1}
.day li.has-g{padding:0;display:block}
.day .tt-btn{display:grid;grid-template-columns:72px minmax(0,1fr);gap:12px;padding:14px 16px;border-radius:0}
.day .tt-btn:hover time{color:#111}
.li-txt{display:block}
.cls{display:block;font-weight:600;font-size:15px;line-height:1.3}
.who{display:block;font-size:13px;line-height:1.35;color:var(--mute);margin-top:6px}
.fri .cls{color:var(--mute);font-weight:500}
.empty{color:var(--mute)}
.sat{text-align:center;vertical-align:middle!important;width:17%}
.sat strong{display:block;font:800 40px/1 var(--fd);text-transform:uppercase}
.sat-time{display:block;font:700 22px/1 var(--fd);margin:14px 0 10px;color:var(--acc)}
.days{display:none}
@media(max-width:900px){.tt-wrap{display:none}.days{display:grid;gap:14px}.sched-info{text-align:left}}
.day h3{font-size:26px;text-transform:uppercase;padding:14px 16px;background:var(--dayh,#111);color:var(--dayhi,#fff)}
.day ul{border:1px solid var(--line);border-top:0}
.day li{display:grid;grid-template-columns:72px minmax(0,1fr);gap:12px;padding:14px 16px}
.day li+li{border-top:1px solid var(--line)}
.day time{font:700 22px/1.1 var(--fd);color:var(--acc)}
.sched-note{color:var(--mute);font-size:14px;margin:28px 0 0}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(20px,3vw,40px);margin-top:clamp(48px,6vw,80px);padding-bottom:clamp(32px,4vw,48px);border-bottom:1px solid var(--line)}
.js .steps li{opacity:0;transform:translateY(28px);transition:opacity 1s ease,transform 1s cubic-bezier(.2,.7,.2,1)}
.js .steps.in li{opacity:1;transform:none}
.js .steps.in li:nth-child(1){transition-delay:.2s}
.js .steps.in li:nth-child(2){transition-delay:1.1s}
.js .steps.in li:nth-child(3){transition-delay:2s}
@media(max-width:760px){.steps{grid-template-columns:1fr}}
/* coaches */
.coaches{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(16px,2vw,28px)}
.coach{position:relative;display:flex;flex-direction:column}
.coach figure{aspect-ratio:4/5;overflow:hidden;border-radius:var(--r)}
.coach figure img{width:100%;height:100%;object-fit:cover;transition:transform .5s,filter .5s}
.coach:hover figure img{transform:scale(1.04)}
.c-body{padding-top:20px;display:flex;flex-direction:column;flex:1}
.c-body h3{font-size:clamp(30px,2.8vw,40px);text-transform:uppercase}
.role{font-weight:600;margin:8px 0 4px}
.ach{color:var(--mute);margin:0 0 16px}
.gcount{margin:auto 0 14px;font-size:15px}
.gcount strong{font:800 28px/1 var(--fd);color:var(--acc);margin-right:4px}
.c-open{align-self:flex-start;background:none;border:0;padding:12px 0;font:700 14px/1 var(--fb);letter-spacing:.1em;text-transform:uppercase;color:inherit;cursor:pointer;border-bottom:2px solid var(--acc)}
.c-open::after{content:"";position:absolute;inset:0;z-index:1}
.coach:hover .c-open{color:var(--acc)}
@media(max-width:900px){.coaches{grid-template-columns:1fr 1fr}}
@media(max-width:600px){.coaches{grid-template-columns:1fr}}
/* popover */
.pop{border:0;padding:0;margin:auto;width:min(1000px,calc(100% - 24px));max-height:calc(100dvh - 24px);overflow:auto;background:var(--popbg,#141414);color:var(--popink,#F3F2EE);border-radius:var(--r);overscroll-behavior:contain}
.pop::backdrop{background:rgba(0,0,0,.72);backdrop-filter:blur(6px)}
.pop:popover-open{animation:popin .28s ease-out}
@keyframes popin{from{opacity:0;transform:translateY(16px)}}
.pop-x{position:absolute;top:10px;right:10px;z-index:2;width:44px;height:44px;border:0;border-radius:var(--r);background:rgba(0,0,0,.6);color:#fff;font-size:28px;line-height:1;cursor:pointer}
.pop-x:hover{background:var(--acc);color:#111}
.pop-grid{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr)}
.pop-img img{width:100%;height:100%;object-fit:cover}
.pop-body{padding:clamp(24px,3.4vw,44px)}
.pop-body h3{font-size:clamp(40px,4.6vw,64px);text-transform:uppercase;margin:4px 0 8px}
.pop-body .role{color:var(--acc);margin:0}
.pop-contact{display:flex;flex-wrap:wrap;gap:8px 20px;margin:0 0 26px;font-weight:600}
.pop-contact a{text-decoration:none;border-bottom:1px solid currentColor;padding:6px 0;display:inline-block}
.pop-body h4{font:700 13px/1 var(--fb);letter-spacing:.16em;text-transform:uppercase;opacity:.7;margin-bottom:10px}
.pgroups li{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 0;border-top:1px solid color-mix(in srgb,currentColor 14%,transparent)}
.pgroups li div{display:grid;gap:2px}
.pgroups span{font-size:14px;opacity:.7}
.pop-banner{margin-top:24px;background:var(--acc);color:#111;padding:20px 22px;border-radius:var(--r);display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
.pop-banner div{display:grid;gap:4px;flex:1 1 260px}
.pop-banner strong{font:800 24px/1 var(--fd);text-transform:uppercase}
.pop-banner span{font-size:14px}
@media(max-width:760px){.pop-grid{grid-template-columns:1fr}.pop-img{aspect-ratio:16/10}.pgroups li{flex-wrap:wrap}}
/* private popup form */
.pop-form{width:min(620px,calc(100% - 24px))}
.pop-form .reg{border:0;background:transparent}
.pop-form h3{font-size:clamp(36px,4vw,52px);text-transform:uppercase}
.pp-lead{color:var(--mute);margin:0}
.pop-form .pop-x{background:transparent;color:inherit}
/* group registration popup */
.reg-pop{width:min(980px,calc(100% - 24px))}
.rp-grid{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr)}
.rp-img{display:grid;gap:2px;min-height:100%;background:#0b0b0b}
.rp-img[data-n="2"]{grid-template-rows:1fr 1fr}
.rp-img figure{position:relative;overflow:hidden;min-height:220px}
.rp-img img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.rp-img figcaption{position:absolute;left:0;bottom:0;right:0;padding:40px 20px 16px;background:linear-gradient(transparent,rgba(0,0,0,.85));font:800 26px/1 var(--fd);text-transform:uppercase;color:#fff}
.rp-form{background:transparent;border:0}
.rp-form h3{font-size:clamp(32px,3.4vw,48px);text-transform:uppercase}
.rp-when{color:var(--acc);font-weight:600;margin:0}
.rp-form .lbl{margin:0}
@media(max-width:760px){.rp-grid{grid-template-columns:1fr}.rp-img{grid-template-rows:none!important;grid-auto-flow:column}.rp-img figure{min-height:200px}}
/* lightbox */
.lb{border:0;padding:0;background:transparent;max-width:100vw;max-height:100dvh;width:100vw;height:100dvh;margin:0;overflow:hidden}
.lb::backdrop{background:rgba(0,0,0,.92)}
.lb[open]{display:grid;place-items:center}
.lb img{max-width:min(92vw,1200px);max-height:86dvh;width:auto;height:auto;object-fit:contain}
.lb-btn{position:fixed;width:52px;height:52px;border:0;background:rgba(255,255,255,.08);color:#fff;font:400 34px/1 var(--fb);cursor:pointer;border-radius:var(--r)}
.lb-btn:hover{background:var(--acc);color:#111}
.lb-prev{left:max(12px,2vw);top:50%;translate:0 -50%}.lb-next{right:max(12px,2vw);top:50%;translate:0 -50%}.lb-x{right:max(12px,2vw);top:max(12px,2vw)}
.gal-a{display:block;width:100%;height:100%;cursor:zoom-in}
/* google map */
.gmap{background:#1b1b1a;display:block;text-decoration:none}
.gmap iframe{pointer-events:none}
.gmap-open{position:absolute;right:12px;bottom:12px;background:#111;color:var(--acc);font:700 12px/1 var(--fb);letter-spacing:.1em;text-transform:uppercase;padding:11px 14px;border-radius:var(--r);transition:background .2s,color .2s}
.gmap:hover .gmap-open,.gmap:focus-visible .gmap-open{background:var(--acc);color:#111}
.gmap iframe{position:absolute;inset:0;width:100%;height:100%;border:0;filter:grayscale(1) invert(.92) contrast(1.05) brightness(1.02)}
.gmap-tint{position:absolute;inset:0;background:var(--acc);mix-blend-mode:color;opacity:.5;pointer-events:none}
.gmap .gmap-pin{position:absolute;inset:auto;left:50%;top:50%;width:58px;height:76px;translate:-50% -100%;pointer-events:none;filter:drop-shadow(0 8px 14px rgba(0,0,0,.55))}
.gmap::after{content:"";position:absolute;inset:0;box-shadow:inset 0 0 0 2px var(--acc);pointer-events:none;border-radius:var(--r)}
/* gallery */
.gal{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:clamp(150px,17vw,250px);gap:clamp(8px,1vw,14px)}
.gal li{overflow:hidden;border-radius:var(--r)}
.gal img{width:100%;height:100%;object-fit:cover;transition:transform .6s}
.gal li:hover img{transform:scale(1.05)}
.g1{grid-row:span 2}.g2{grid-row:span 2}.g3{grid-column:span 2}.g4{grid-column:span 2}.g5{grid-row:span 2}.g6{grid-row:span 2}.g7{grid-column:span 2;grid-row:span 2}
.g7 img{object-position:50% 25%}
@media(max-width:760px){.gal{grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:42vw}.g7{grid-column:span 2}}
/* private */
.private-in{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(32px,5vw,80px);align-items:end}
.private h2{font-size:clamp(40px,4.8vw,72px);line-height:.95;text-transform:uppercase}
.private-sub{font-size:clamp(17px,1.4vw,20px);line-height:1.5;margin:18px 0 0;max-width:46ch}
.ticks.nums{counter-reset:t}
.ticks.nums li{counter-increment:t;padding-left:48px}
.ticks.nums li::before{content:counter(t,decimal-leading-zero);border:0;transform:none;width:auto;height:auto;top:-.05em;font:800 24px/1 var(--fd)}
.ticks{display:grid;gap:12px;margin-bottom:28px}
.ticks li{position:relative;padding-left:34px;font-weight:600;font-size:17px}
.ticks li::before{content:"";position:absolute;left:0;top:.32em;width:18px;height:10px;border-left:3px solid currentColor;border-bottom:3px solid currentColor;transform:rotate(-45deg)}
.private-note{font-size:13px;margin:16px 0 0;opacity:.75}
@media(max-width:900px){.private-in{grid-template-columns:1fr;align-items:start}}
/* prices */
.price-list{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,2vw,24px)}
.price{display:flex;flex-direction:column;padding:clamp(24px,3vw,40px);border-radius:var(--r)}
.price h3{font-size:clamp(24px,2.2vw,30px);text-transform:uppercase}
.amt{margin:18px 0 16px;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.amt strong{font:800 clamp(56px,6vw,84px)/.9 var(--fd)}
.p3 .amt strong{font-size:clamp(36px,3.4vw,48px);line-height:1}
.amt span{font-weight:600;color:var(--mute)}
.price p:not(.amt){color:var(--mute);font-size:15.5px}
.price .btn{margin-top:auto}
.prices-note{margin:28px 0 0;color:var(--mute);font-size:15px}
@media(max-width:900px){.price-list{grid-template-columns:1fr}}
/* registration */
.reg-in{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(32px,6vw,96px);align-items:start}
.register .sec-head h2{font-size:clamp(32px,3.6vw,52px);line-height:1}
.steps.mini{grid-template-columns:1fr;margin-top:24px;padding-bottom:24px;gap:20px}
.steps.mini h3{font-size:22px;margin:4px 0}
.steps.mini .num{font-size:28px}
.reg{display:grid;gap:18px;padding:clamp(22px,3vw,40px);border-radius:var(--r);background:var(--card)}
.f-type{border:0;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:10px}
.f-type legend{font-weight:700;font-size:14px;margin-bottom:10px;padding:0}
.chip{position:relative}
.chip input{position:absolute;opacity:0;inset:0}
.chip span{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border:2px solid var(--line);border-radius:var(--r);font-weight:600;cursor:pointer}
.chip input:checked+span{background:var(--acc);border-color:var(--acc);color:#111}
.chip input:focus-visible+span{outline:3px solid var(--acc);outline-offset:3px}
.f-row{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.f{display:grid;gap:6px}
.f span{font-weight:600;font-size:14px}
.f input,.f select,.f textarea{width:100%;font:16px/1.4 var(--fb);color:var(--ink);background:var(--field,transparent);border:1.5px solid var(--line);border-radius:var(--r);padding:12px 14px;min-height:50px}
.f input:focus,.f select:focus,.f textarea:focus{outline:none;border-color:var(--acc);box-shadow:0 0 0 3px color-mix(in srgb,var(--acc) 35%,transparent)}
.f select option{background:var(--card,#fff);color:var(--ink)}
.reg:not(:has(#f-type-private:checked)) .p-only{display:none}
.reg:has(#f-type-private:checked) .g-only{display:none}
.consent{display:flex;gap:10px;align-items:flex-start;font-size:14px;color:var(--mute)}
.consent input{width:20px;height:20px;margin:1px 0 0;accent-color:var(--acc);flex:none}
.reg .btn{justify-self:start}
.f-note{font-size:13px;color:var(--mute);margin:0}
.f-demo{margin:0;padding:12px 14px;border-left:4px solid var(--acc);background:color-mix(in srgb,var(--acc) 14%,transparent);font-weight:600}
@media(max-width:960px){.reg-in{grid-template-columns:1fr}}
@media(max-width:560px){.f-row{grid-template-columns:1fr}.reg .btn{justify-self:stretch}}
/* faq */
.faq-in{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:clamp(32px,6vw,96px);align-items:start}
.faq .sec-head h2{font-size:clamp(32px,3.6vw,52px);line-height:1}
.faq-list details{border-top:1px solid var(--line)}
.faq-list details:last-child{border-bottom:1px solid var(--line)}
.faq-list summary{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:20px;padding:22px 0;cursor:pointer;font-weight:700;font-size:clamp(17px,1.5vw,20px)}
.faq-list summary::-webkit-details-marker{display:none}
.faq-list summary i{flex:none;width:32px;height:32px;position:relative;border-radius:var(--r);background:var(--acc)}
.faq-list summary i::before,.faq-list summary i::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:2px;background:#111;translate:-50% -50%;transition:transform .25s}
.faq-list summary i::after{transform:rotate(90deg)}
.faq-list details[open] summary i::after{transform:rotate(0)}
.faq-list details p{color:var(--mute);margin:0;padding:0 48px 24px 0;max-width:70ch}
@media(max-width:900px){.faq-in{grid-template-columns:1fr}}
/* contact */
.contact-in{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(32px,5vw,80px);align-items:stretch}
.contact{padding-block:clamp(56px,6vw,96px)}
.contact-text{display:flex;flex-direction:column;justify-content:center;gap:26px}
.contact h2{font-size:clamp(48px,6vw,88px);text-transform:uppercase;line-height:.88;margin:-.06em 0 22px}
.contact address{font-style:normal;font-size:22px;font-weight:600;margin-bottom:24px}
.contact address a{text-decoration:none}
.call{margin:0;color:var(--mute)}
.call a{font:800 32px/1.3 var(--fd);color:var(--ink);text-decoration:none}
.map{position:relative;min-height:380px;border-radius:var(--r);overflow:hidden}
.map svg{position:absolute;inset:0;width:100%;height:100%}
.m-bg{fill:var(--mbg,#1a1a1a)}.m-green{fill:var(--mgreen,#1f2a1d)}.m-water{fill:var(--mwater,#1c2328)}
.m-road path{stroke:var(--mroad,#2f2f2f);stroke-width:16;fill:none}
.m-small path{stroke-width:6}
.m-lbl{font:600 15px var(--fb);fill:var(--mlbl,#9a988f);letter-spacing:.06em}
.m-pin{fill:var(--acc)}.m-dot{fill:#111}.m-pulse{fill:var(--acc);opacity:.18}
.map-note{position:absolute;left:12px;bottom:12px;right:12px;margin:0;font-size:12.5px;color:var(--mlbl,#9a988f)}
@media(max-width:900px){.contact-in{grid-template-columns:1fr}.map{min-height:300px}}
/* footer */
.foot{padding-block:clamp(56px,7vw,96px) 28px;background:#0c0c0c;color:#d9d7cf;border-top:1px solid rgba(255,255,255,.1)}
.foot-in{display:grid;grid-template-columns:minmax(0,4fr) repeat(3,minmax(0,2.4fr));gap:32px}
.foot .logo{color:#F5F3ED;margin-bottom:20px}
.foot p{color:#97958d;font-size:15px}
.foot h2{font:700 13px/1 var(--fb);letter-spacing:.16em;text-transform:uppercase;color:#F3F2EE;margin-bottom:16px}
.foot ul{display:grid;gap:4px}
.foot ul a{text-decoration:none;color:#b9b7ae;display:inline-block;padding:5px 0;font-size:15px}
.foot ul a:hover{color:var(--acc)}
.foot-phones li{font-size:14px;color:#8c8a82}
.foot-phones span{display:block;color:#d9d7cf}
.foot .lang{display:inline-flex;margin-top:8px}
.foot-bottom{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:56px;padding-top:24px;border-top:1px solid #222;font-size:13px;color:#7d7b74}
.foot-bottom p{margin:0;color:inherit;font-size:13px}
.foot-bottom a{color:#b9b7ae}
@media(max-width:900px){.foot-in{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.foot-in{grid-template-columns:1fr}}
'''

GF = 'https://fonts.googleapis.com/css2?'

# ---------------------------------------------------------------- V1 Betonas
V1 = r'''
/* VOICE occasion, gritty  IDEA a concrete fight-gym wall
   COLOUR charcoal ground, bone ink, gym mustard  TYPE Barlow Condensed + Barlow */
.v1 .brand{color:#F5F3ED}
.v1{color-scheme:dark;--bg:#121212;--ink:#F1EFE9;--mute:#A3A098;--line:#2B2B2A;--card:#1A1A19;--field:#121212;--fd:'Barlow Condensed',sans-serif;--fb:'Barlow',sans-serif;--popbg:#171716;--dayh:#D6A21E;--dayhi:#111}
.v1::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:100;opacity:.07;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
.v1 .hero h1{text-shadow:0 6px 40px rgba(0,0,0,.5)}
.v1 .sec-head h2{color:var(--ink)}
.v1 .lbl{color:var(--acc)}
.v1 .s-about{right:-3vw;top:40%;width:min(58vw,820px)}
.v1 .s-coaches{left:-4vw;top:-150px;width:min(32vw,440px)}
.v1 .s-prices{right:-3vw;top:-90px;width:min(36vw,500px)}
.v1 .private{z-index:1}
.v1 .s-faq{left:-8vw;top:40%;width:min(48vw,680px)}
.chain-img{position:absolute;pointer-events:none;z-index:-1;height:auto}
.c-move{--cx:68%;--cy:-190px;--cw:300px;--cr:-12deg;--cf:1;left:var(--cx);top:var(--cy);width:min(var(--cw),60vw);transform:translateX(-50%) rotate(var(--cr)) scaleX(var(--cf));transform-origin:50% 50%}
.chain-edit .c-move{pointer-events:auto;cursor:move;outline:1px dashed rgba(214,162,30,.7);z-index:5}
.v1 .c-sched{left:calc(50% - 150px);top:-110px;width:min(21vw,280px);transform:rotate(-10deg)}
.v1 .c-gallery{right:max(3vw,12px);top:-60px;width:min(28vw,380px)}
@media(max-width:760px){.v1 .c-sched{display:none}.v1 .c-gallery{width:34vw;top:-40px;right:-2vw}}
.v1 .s-contact{right:-4vw;bottom:-30px;width:min(54vw,760px)}
.v1 .about-pics figure{filter:grayscale(.25) contrast(1.05)}
.v1 .ap1{outline:6px solid #121212}
.v1 .ap2{transform:rotate(1.5deg);box-shadow:0 18px 40px rgba(0,0,0,.6)}
.v1 .ap4{transform:rotate(-1deg)}
.v1 .about-note{font:800 clamp(22px,2vw,28px)/1 var(--fd);text-transform:uppercase;color:#111;background:var(--acc);display:inline-block;padding:10px 14px;transform:rotate(-2deg);margin-top:12px}
.v1 .pillars li{border-top:3px solid var(--acc);padding-top:18px}
.v1 .sched{background:#181817}
.v1 .tt thead th{background:var(--acc);color:#111}
.v1 .tt tbody th{color:var(--acc)}
.v1 .sat{background:#222220}
.v1 .sat strong{color:var(--ink)}
.v1 .coach figure img{filter:grayscale(1) contrast(1.1)}
.v1 .coach:hover figure img{filter:none}
.v1 .coach figure{position:relative}
.v1 .c-body h3{margin-top:-58px;position:relative;z-index:1;text-shadow:0 2px 20px rgba(0,0,0,.6);font-size:clamp(34px,3.2vw,48px)}
.v1 .gallery{background:#181817}
.v1 .gal img{filter:grayscale(.15)}
.v1 .private{background:var(--acc);color:#111;--mute:#3a2f10}
.v1 .private .lbl{color:#111}
.v1 .price{background:var(--card);border:1px solid var(--line)}
.v1 .p1{background:var(--acc);color:#111;border-color:var(--acc);--mute:#3a2f10}
.v1 .p1 .btn-acc{background:#111;border-color:#111;color:#fff}
.v1 .register{background:#181817}
.v1 .reg{border:1px solid var(--line)}
.v1 .map{--mbg:#1b1b1a;--mroad:#2e2e2c;--mgreen:#1e261b;--mwater:#1a2126;border:1px solid var(--line)}
'''
# ---------------------------------------------------------------- V2 Fight poster
V2 = r'''
/* VOICE occasion, loud  IDEA a fight-night poster and ticket printed on newsprint
   COLOUR newsprint ground, black ink, mustard  TYPE Barlow Condensed + Archivo */
.v2{--bg:#ECE8DF;--ink:#121212;--mute:#59554B;--line:#CFC9BB;--card:#F7F4EE;--field:#fff;--fd:'Barlow Condensed',sans-serif;--fb:'Archivo',sans-serif;--popbg:#121212;--dayh:#121212}
.v2 .hero-in{align-items:center;text-align:center}
.v2 .hero h1{font-style:italic;letter-spacing:-.01em}
.v2 .lead{margin-inline:auto}
.v2 .ctas{justify-content:center}
.v2 .kicker{border-top:2px solid var(--acc);border-bottom:2px solid var(--acc);padding:10px 4px 9px}
.v2 .marquee{background:var(--acc);color:#111;overflow:hidden;white-space:nowrap;border-block:3px solid #111}
.v2 .marquee div{display:inline-flex;animation:mq 38s linear infinite;padding-block:14px}
.v2 .marquee span{font:800 italic clamp(26px,3vw,40px)/1 var(--fd);text-transform:uppercase;padding-inline:22px}
.v2 .marquee span::after{content:"✕";margin-left:44px;font-style:normal;font-size:.6em;vertical-align:middle}
@keyframes mq{to{transform:translateX(-50%)}}
.v2 .sec-head h2{font-style:italic}
.v2 .lbl{color:#111;display:inline-block;background:var(--acc);padding:6px 10px 5px;letter-spacing:.14em}
.v2 .about-pics figure{border:6px solid #fff;box-shadow:0 2px 0 var(--line)}
.v2 .ap3{background:var(--acc)}
.v2 .ap3 img{mix-blend-mode:multiply;filter:grayscale(1) contrast(1.2)}
.v2 .pillars li{background:#fff;padding:24px;border-bottom:6px solid #111}
.v2 .pillars .num{color:#111;-webkit-text-stroke:0;background:radial-gradient(circle,#111 1.2px,transparent 1.6px) 0 0/6px 6px,var(--acc);display:inline-block;padding:6px 10px}
.v2 .sched{background:#121212;color:#F1EEE6;--ink:#F1EEE6;--mute:#A29E94;--line:#2E2D2A;--dayh:#D6A21E;--dayhi:#111}
.v2 .sched .lbl{color:#111}
.v2 .tt thead th{border-bottom:3px solid var(--acc)}
.v2 .tt tbody th{color:var(--acc);font-style:italic}
.v2 .sat{background:var(--acc);color:#111;--mute:#3A2F10}
.v2 .sat .sat-time{color:#111}
.v2 .coaches-sec{background:var(--acc);--mute:#3A2F10;--line:#111;background-image:radial-gradient(circle,rgba(0,0,0,.14) 1.3px,transparent 1.7px);background-size:7px 7px}
.v2 .coaches-sec .lbl{background:#111;color:var(--acc)}
.v2 .coach{background:#fff;padding:12px 12px 20px;box-shadow:8px 8px 0 #111}
.v2 .c-body{padding:16px 8px 0}
.v2 .gcount strong,.v2 .c-open{color:#111}
.v2 .c-open{border-color:#111}
.v2 .coach figure img{filter:grayscale(1) contrast(1.1)}
.v2 .coach:hover figure img{filter:none}
.v2 .gal{padding:28px 18px;background:#121212;background-image:repeating-linear-gradient(90deg,#ECE8DF 0 10px,transparent 10px 24px),repeating-linear-gradient(90deg,#ECE8DF 0 10px,transparent 10px 24px);background-size:100% 8px,100% 8px;background-position:0 9px,0 calc(100% - 9px);background-repeat:no-repeat;--r:0px}
.v2 .about-grid{grid-template-columns:minmax(0,6fr) minmax(0,5fr)}
.v2 .about-pics{order:-1}
@media(max-width:960px){.v2 .about-pics{order:0}}
.v2 .gal{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;padding-block:30px;scrollbar-width:thin}
.v2 .gal li{flex:0 0 auto;height:clamp(260px,32vw,440px);scroll-snap-align:start}
.v2 .gal img{width:auto;height:100%}
.v2 .private{background:#121212;color:#F1EEE6}
.v2 .private .lbl{color:#111}
.v2 .private .btn-dark{background:var(--acc);border-color:var(--acc);color:#111}
.v2 .price{background:#fff;position:relative;border:2px solid #111;-webkit-mask:radial-gradient(circle 14px at 0 62%,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 14px at 100% 62%,transparent 98%,#000) right/51% 100% no-repeat;mask:radial-gradient(circle 14px at 0 62%,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 14px at 100% 62%,transparent 98%,#000) right/51% 100% no-repeat}
.v2 .price h3{font-style:italic}
.v2 .p1{background:var(--acc);--mute:#3A2F10}
.v2 .p1 .btn-acc{background:#111;border-color:#111;color:#fff}
.v2 .reg{border:2px solid #111;box-shadow:10px 10px 0 var(--acc)}
.v2 .faq-list summary i{border-radius:50%}
.v2 .contact{background:#121212;color:#F1EEE6;--ink:#F1EEE6;--mute:#A29E94}
.v2 .contact .lbl{color:#111}
.v2 .contact h2{font-style:italic;color:var(--acc)}
.v2 .map{border:3px solid var(--acc);--mbg:#ECE8DF;--mroad:#fff;--mgreen:#D6D9C4;--mwater:#C9D3D6;--mlbl:#59554B}
'''
# ---------------------------------------------------------------- V3 Graffiti
V3 = r'''
/* VOICE occasion, raw  IDEA the club's own mural wall: spray paint, paste-ups and marker notes
   COLOUR black wall, chalk ink, spray mustard  TYPE Barlow Condensed + Work Sans + Permanent Marker */
.v3{--bg:#0E0E0D;--ink:#F0EDE5;--mute:#A09C92;--line:#2A2926;--card:#161614;--field:#0E0E0D;--fd:'Barlow Condensed',sans-serif;--fb:'Work Sans',sans-serif;--popbg:#161614;--r:2px}
.v3 .marker{font-family:'Permanent Marker',cursive;color:var(--acc);text-transform:none;letter-spacing:0;font-weight:400}
.v3 .splat{position:absolute;pointer-events:none;z-index:-1;fill:var(--acc)}
.v3 .hero .splat{right:3vw;top:13vh;width:min(32vw,440px);opacity:.88}
.v3 .hero-in{padding-bottom:clamp(48px,9vh,110px)}
.v3 .kicker{font-family:'Permanent Marker',cursive;letter-spacing:.04em;color:var(--acc);font-size:clamp(20px,2vw,30px);transform:rotate(-2deg);font-weight:400;text-transform:none}
.v3 .hero h1{text-shadow:4px 4px 0 rgba(0,0,0,.6)}
.v3 .btn{transform:rotate(-1deg)}
.v3 .btn:hover{transform:rotate(0)}
.v3 .drip{display:block;height:46px;background:var(--acc);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 46' preserveAspectRatio='none'%3E%3Cpath d='M0 0h400v10c-8 0-9 30-14 30s-5-24-12-24-5 10-11 10-4-8-12-8-6 34-12 34-7-30-14-30-6 6-14 6-6-14-12-14-8 24-14 24-6-20-14-20-10 8-16 8-5-6-12-6-6 28-12 28-6-28-12-28-6 8-14 8-8-10-14-10-6 18-12 18-8-14-14-14-6 22-12 22-6-22-14-22-8 4-14 4-6-8-12-8-6 30-12 30-8-28-14-28-6 10-14 10-6-6-12-6-8 16-14 16-6-16-12-16-8 6-14 6-6-4-12-4-6 26-12 26-6-24-12-24-8 8-14 8-6-12-12-12-4 18-10 18-8-18-12-18V0z'/%3E%3C/svg%3E") 0 0/100% 100%;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 46' preserveAspectRatio='none'%3E%3Cpath d='M0 0h400v10c-8 0-9 30-14 30s-5-24-12-24-5 10-11 10-4-8-12-8-6 34-12 34-7-30-14-30-6 6-14 6-6-14-12-14-8 24-14 24-6-20-14-20-10 8-16 8-5-6-12-6-6 28-12 28-6-28-12-28-6 8-14 8-8-10-14-10-6 18-12 18-8-14-14-14-6 22-12 22-6-22-14-22-8 4-14 4-6-8-12-8-6 30-12 30-8-28-14-28-6 10-14 10-6-6-12-6-8 16-14 16-6-16-12-16-8 6-14 6-6-4-12-4-6 26-12 26-6-24-12-24-8 8-14 8-6-12-12-12-4 18-10 18-8-18-12-18V0z'/%3E%3C/svg%3E") 0 0/100% 100%}
.v3 .lbl{font-family:'Permanent Marker',cursive;font-size:22px;letter-spacing:.02em;text-transform:none;color:var(--acc);transform:rotate(-2deg);display:inline-block}
.v3 .sec-head h2{text-shadow:3px 3px 0 #000}
.v3 .about{position:relative;isolation:isolate}
.v3 .about-pics figure{border:8px solid #EDE9DE;box-shadow:0 14px 30px rgba(0,0,0,.6);position:relative}
.v3 .ap1{transform:rotate(-2deg)}.v3 .ap2{transform:rotate(3deg)}.v3 .ap3{transform:rotate(2deg)}.v3 .ap4{transform:rotate(-1.5deg)}
.v3 .about-note{font-family:'Permanent Marker',cursive;font-size:clamp(28px,3vw,42px);color:var(--acc);transform:rotate(-4deg);margin-top:28px;line-height:1.1}
.v3 .pillars li{background:#161614;padding:26px 22px;border:1px dashed #3a3934}
.v3 .pillars li:nth-child(odd){transform:rotate(-.8deg)}.v3 .pillars li:nth-child(even){transform:rotate(.8deg)}
.v3 .pillars .num{font-family:'Permanent Marker',cursive;font-weight:400}
.v3 .sched{background:#141412}
.v3 .tt{background:#EDE9DE;color:#141412;--mute:#5E5A50;--line:#CFC9BA;transform:rotate(-.4deg);box-shadow:0 20px 40px rgba(0,0,0,.6)}
.v3 .tt thead th{background:#141412;color:var(--acc)}
.v3 .tt tbody th{color:#141412}
.v3 .sat{background:var(--acc)}
.v3 .sat .sat-time{color:#141412}
.v3 .tt-wrap{padding:10px}
.v3 .day h3{background:var(--acc);color:#111}
.v3 .coach{background:#EDE9DE;color:#141412;padding:12px 12px 22px;--mute:#5E5A50;box-shadow:0 18px 40px rgba(0,0,0,.6)}
.v3 .coach.c1{transform:rotate(-1.5deg)}.v3 .coach.c2{transform:rotate(1deg) translateY(18px)}.v3 .coach.c3{transform:rotate(-.5deg)}
.v3 .coach::before{content:"";position:absolute;top:-14px;left:50%;width:110px;height:28px;translate:-50% 0;rotate:-3deg;background:rgba(214,162,30,.85);z-index:2}
.v3 .c-body{padding:16px 8px 0}
.v3 .gcount strong{color:#141412}
.v3 .c-open{border-color:#141412}
.v3 .gal li{border:6px solid #EDE9DE}
.v3 .gal li:nth-child(3n){transform:rotate(1.2deg)}.v3 .gal li:nth-child(3n+1){transform:rotate(-1deg)}
.v3 .private{background:var(--acc);color:#111;position:relative;--mute:#3A2F10}
.v3 .private .lbl{color:#111}
.v3 .price{background:var(--card);border:2px solid #2E2D29;position:relative}
.v3 .p1{background:#EDE9DE;color:#141412;--mute:#5E5A50;transform:rotate(-1deg)}
.v3 .p1::after{content:"Top";position:absolute;top:-18px;right:16px;font:400 24px 'Permanent Marker',cursive;background:var(--acc);color:#111;padding:4px 14px;transform:rotate(6deg)}
.v3 .reg{border:2px dashed #3a3934}
.v3 .contact h2{font-family:'Permanent Marker',cursive;font-weight:400;text-transform:none;color:var(--acc);font-size:clamp(48px,6.6vw,96px);transform:rotate(-2deg)}
.v3 .map{border:8px solid #EDE9DE;--mbg:#1b1b19;--mroad:#33322e;--mgreen:#1d261b;--mwater:#192126;transform:rotate(.6deg)}
@media(max-width:600px){.v3 .coach.c2{transform:rotate(1deg)}.v3 .hero .splat{width:26vw;top:96px;right:5vw}}
'''
# ---------------------------------------------------------------- V4 Swiss street
V4 = r'''
/* VOICE everyday-premium  IDEA a printed class timetable on gym concrete: grid, rules, big numbers
   COLOUR warm paper, black, olive from the plants, mustard for action  TYPE Barlow Condensed + Manrope */
.v4{--bg:#F3F2EE;--ink:#111;--mute:#5F5E57;--line:#D9D6CC;--card:#fff;--field:#fff;--olive:#6E7A55;--fd:'Barlow Condensed',sans-serif;--fb:'Manrope',sans-serif;--r:2px;--popbg:#111;--dayh:#111}
.v4 .hero::before{background:linear-gradient(90deg,rgba(0,0,0,.72) 0%,rgba(0,0,0,.35) 55%,rgba(0,0,0,.15) 100%),linear-gradient(180deg,rgba(0,0,0,.4),transparent 30%,rgba(0,0,0,.6))}
.v4 .hero-in{display:grid;grid-template-columns:minmax(0,1fr);align-content:end}
.v4 .hero h1{border-bottom:2px solid rgba(255,255,255,.3);padding-bottom:clamp(14px,1.6vw,24px)}
.v4 .hero-bottom{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}
.v4 .kicker{color:var(--acc)}
.v4 .stats{background:#111;color:#F3F2EE}
.v4 .stats ul{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.v4 .stats li{padding:28px 20px 26px;border-left:1px solid #2A2A2A;display:grid;gap:4px}
.v4 .stats li:first-child{border-left:0;padding-left:0}
.v4 .stats strong{font:800 clamp(34px,3.6vw,52px)/1 var(--fd);color:var(--acc);white-space:nowrap}
.v4 .stats span{font-size:14px;color:#A9A79F}
@media(max-width:760px){.v4 .stats ul{grid-template-columns:1fr 1fr}.v4 .stats li:nth-child(3){border-left:0;padding-left:0}.v4 .stats li{border-top:1px solid #2A2A2A}}
.v4 .sec-head{display:grid;grid-template-columns:minmax(0,1fr);border-top:2px solid #111;padding-top:18px}
.v4 .lbl{color:var(--olive)}
.v4 .sec-head h2 em{font-style:normal;color:var(--olive)}
.v4 .about .sec-head{border:0;padding:0}
.v4 .pillars{border-top:2px solid #111;padding-top:28px;gap:0}
.v4 .pillars li{padding:0 24px;border-left:1px solid var(--line)}
.v4 .pillars li:first-child{padding-left:0;border-left:0}
.v4 .pillars .num{color:var(--olive)}
@media(max-width:960px){.v4 .pillars{gap:28px}.v4 .pillars li{padding:0;border:0}}
.v4 .sched .sec-head{border:0;padding:0}
.v4 .sched .sec-head h2{font-size:clamp(56px,8vw,120px);text-transform:none;letter-spacing:-.02em}
.v4 .tt thead th{background:#111;color:#fff}
.v4 .tt tbody th{font-weight:600}
.v4 .sat{background:#E5E3DB}
.v4 .sat strong{text-transform:none}
.v4 .sat-time{color:var(--olive)}
.v4 .steps .num{color:var(--olive)}
.v4 .coaches-sec{background:#E9E7E0}
.v4 .coach{background:#fff}
.v4 .c-body{padding:22px 22px 24px}
.v4 .gcount strong{color:#111}
.v4 .gal{grid-template-columns:repeat(7,minmax(0,1fr));grid-auto-rows:auto;gap:10px}
.v4 .gal li{grid-row:auto;grid-column:auto;aspect-ratio:3/4}
@media(max-width:900px){.v4 .gal{display:flex;overflow-x:auto;scroll-snap-type:x mandatory}.v4 .gal li{flex:0 0 46vw;scroll-snap-align:start}}
.v4 .private{background:linear-gradient(90deg,rgba(17,17,17,.96) 40%,rgba(17,17,17,.7)),url(img/sale-2.webp) center/cover}
.v4 .private{color:#F3F2EE}
.v4 .private .lbl{color:var(--acc)}
.v4 .private .btn-dark{background:var(--acc);border-color:var(--acc);color:#111}
.v4 .price-list{gap:0;border-top:2px solid #111;border-bottom:1px solid var(--line)}
.v4 .price{padding:32px 28px 32px 0;border-left:1px solid var(--line);padding-left:28px}
.v4 .price:first-child{border-left:0;padding-left:0}
.v4 .p1 .amt strong{color:var(--olive)}
@media(max-width:900px){.v4 .price{border-left:0;padding-left:0;border-top:1px solid var(--line)}}
.v4 .register{background:#E9E7E0}
.v4 .reg{border:1px solid var(--line)}
.v4 .contact h2{text-transform:none;letter-spacing:-.02em}
.v4 .map{--mbg:#E7E5DD;--mroad:#fff;--mgreen:#D4D9C6;--mwater:#CCD6D9;--mlbl:#6B6A62;border:1px solid var(--line)}
'''
# ---------------------------------------------------------------- V5 Night gym
V5 = r'''
/* VOICE occasion, moody  IDEA the gym at night: angled LED ceiling strips and ring ropes
   COLOUR deep black-olive, warm LED white, mustard, ring red/blue as tiny accents  TYPE Barlow Condensed + DM Sans */
.v5{--bg:#0B0C0A;--ink:#EEECE5;--mute:#979A8F;--line:rgba(238,236,229,.12);--card:#121410;--field:#0B0C0A;--led:#FFF4D6;--fd:'Barlow Condensed',sans-serif;--fb:'DM Sans',sans-serif;--r:6px;--popbg:#121410;--dayh:#171a14}
.v5 .led{position:absolute;pointer-events:none;fill:none;stroke:var(--led);stroke-width:3;filter:drop-shadow(0 0 6px rgba(255,214,140,.9)) drop-shadow(0 0 18px rgba(255,190,90,.5))}
.v5 .hero .led{inset:auto 0 0 auto;width:100%;height:100%;z-index:-1;opacity:.75}
.v5 .hero-in{align-items:center;text-align:center;justify-content:center;padding-top:76px}
.v5 .hero h1{text-shadow:0 0 40px rgba(255,214,140,.25)}
.v5 .lead{margin-inline:auto}
.v5 .ctas{justify-content:center}
.v5 .kicker{color:var(--led);text-shadow:0 0 12px rgba(255,214,140,.8)}
.v5 .ropes{position:relative;height:56px;margin-inline:max(var(--gut),16px);display:grid;align-content:center;gap:9px}
.v5 .ropes i{display:block;height:3px;border-radius:3px;background:linear-gradient(90deg,#c9c6bd,#f6f3ea 50%,#c9c6bd)}
.v5 .ropes::before,.v5 .ropes::after{content:"";position:absolute;top:0;bottom:0;width:12px;border-radius:3px}
.v5 .ropes::before{left:0;background:#C8312B}
.v5 .ropes::after{right:0;background:#2A55B8}
.v5 .sec-head{position:relative;padding-left:22px}
.v5 .sec-head::before{content:"";position:absolute;left:0;top:4px;bottom:4px;width:3px;border-radius:3px;background:var(--led);box-shadow:0 0 10px rgba(255,214,140,.9),0 0 24px rgba(255,190,90,.5)}
.v5 .lbl{color:var(--acc)}
.v5 .about-pics figure{border-radius:10px;box-shadow:0 0 0 1px var(--line)}
.v5 .pillars li{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:24px;position:relative}
.v5 .pillars li::after{content:"";position:absolute;right:14px;top:14px;width:14px;height:14px;border-top:2px solid var(--acc);border-right:2px solid var(--acc)}
.v5 .sched{background:linear-gradient(180deg,#0B0C0A,#10130E)}
.v5 .tt-wrap{border:1px solid var(--line);border-radius:12px;background:var(--card)}
.v5 .tt thead th{border-bottom:1px solid var(--line);color:var(--acc)}
.v5 .tt tbody th{color:var(--led);text-shadow:0 0 14px rgba(255,214,140,.5)}
.v5 .sat{background:rgba(214,162,30,.08);border-left:1px solid var(--line)}
.v5 .day{border-radius:10px;overflow:hidden}
.v5 .coach{background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;transition:border-color .3s,box-shadow .3s}
.v5 .coach:hover{border-color:rgba(214,162,30,.6);box-shadow:0 0 0 1px rgba(214,162,30,.4),0 20px 60px rgba(0,0,0,.6)}
.v5 .coach figure{border-radius:0}
.v5 .c-body{padding:22px 22px 24px}
.v5 .gal li{border-radius:10px}
.v5 .private{background:#11140F;border-block:1px solid var(--line);position:relative;overflow:hidden;isolation:isolate}
.v5 .private .led{inset:0;width:100%;height:100%;z-index:-1;opacity:.5}
.v5 .private .btn-dark{background:var(--acc);border-color:var(--acc);color:#111}
.v5 .price{background:var(--card);border:1px solid var(--line);border-radius:12px}
.v5 .p1{border-color:var(--acc);box-shadow:0 0 0 1px var(--acc),0 0 40px rgba(214,162,30,.18)}
.v5 .reg{border:1px solid var(--line)}
.v5 .faq-list summary i{border-radius:50%}
.v5 .contact h2{color:var(--led);text-shadow:0 0 30px rgba(255,214,140,.35)}
.v5 .map{border-radius:12px;border:1px solid var(--line);--mbg:#10120E;--mroad:#22261E;--mgreen:#172115;--mwater:#121a1f}
'''

SPLAT = '''<svg class="splat" viewBox="0 0 600 600" aria-hidden="true"><defs><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="7"/><feDisplacementMap in="SourceGraphic" scale="46"/></filter></defs>
<g filter="url(#rough)"><circle cx="300" cy="300" r="190"/><circle cx="470" cy="190" r="34"/><circle cx="120" cy="460" r="26"/><circle cx="510" cy="420" r="18"/><circle cx="90" cy="160" r="14"/><path d="M300 470c8 40 4 80 10 120h-16c2-40-4-80 6-120z"/></g></svg>'''

LED = '''<svg class="led" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<path d="M-20 120L380 60L460 260L40 340Z"/><path d="M980 40L1460 -10L1500 180L1040 230Z"/><path d="M1080 600L1460 560"/></svg>'''
LED2 = '''<svg class="led" viewBox="0 0 1440 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M900 -20L1500 60L1440 380L860 300Z"/></svg>'''

VARIANTS = [
    dict(id='v1', name='Betonas', fonts=GF + 'family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700&display=swap', css=V1,
         hooks=dict(about_note='<p class="about-note">{SLOGAN}</p>')),
    dict(id='v2', name='Fight Night plakatas', fonts=GF + 'family=Barlow+Condensed:ital,wght@0,600;0,700;0,800;1,800&family=Archivo:wght@400;500;600;700&display=swap', css=V2,
         hooks=dict(after_hero='<div class="marquee" aria-hidden="true"><div>{MARQUEE}{MARQUEE}</div></div>')),
    dict(id='v3', name='Grafiti siena', fonts=GF + 'family=Barlow+Condensed:wght@600;700;800&family=Permanent+Marker&family=Work+Sans:wght@400;500;600;700&display=swap', css=V3,
         hooks=dict(hero_deco=SPLAT, after_hero='<div class="drip" aria-hidden="true"></div>', about_note='<p class="about-note">{SLOGAN}</p>')),
    dict(id='v4', name='Šveicariškas gatvės tinklelis', fonts=GF + 'family=Barlow+Condensed:wght@600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap', css=V4,
         hooks=dict(after_hero='<div class="stats"><div class="wrap"><ul>{STATS}</ul></div></div>')),
    dict(id='v5', name='Naktinė salė', fonts=GF + 'family=Barlow+Condensed:wght@500;600;700;800&family=DM+Sans:wght@400;500;600;700&display=swap', css=V5,
         hooks=dict(hero_deco=LED, after_hero='<div class="ropes" aria-hidden="true"><i></i><i></i><i></i></div>',
                    before_coaches='<div class="ropes" aria-hidden="true"><i></i><i></i><i></i></div>')),
]

# ======================================================================= light set (round 2)
from streaks import streak

LIGHT_COMMON = r'''
.lt{--navbg:rgba(250,250,248,.94);--navink:#141414;--navline:rgba(0,0,0,.1);--popbg:#FFFFFF;--popink:#141414}
.lt .foot{background:#141414}
'''
# ---------------------------------------------------------------- V6 Šviesus betonas
V6 = LIGHT_COMMON.replace('.lt', '.v6') + r'''
/* light sibling of V1: pale concrete, bone cards, mustard slashes peeking behind photos */
.v6{--bg:#E6E5E1;--ink:#161616;--mute:#5B5A55;--line:#CBC9C2;--card:#F3F2EF;--field:#fff;--fd:'Barlow Condensed',sans-serif;--fb:'Barlow',sans-serif;--dayh:#161616;--dayhi:#fff}
.v6 .lbl{color:#8A6508}
.v6 .about-pics figure{box-shadow:0 20px 40px rgba(0,0,0,.18)}
.v6 .s-about{right:-3vw;top:42%;width:min(58vw,820px)}
.v6 .about-note{font:800 clamp(22px,2vw,28px)/1 var(--fd);text-transform:uppercase;background:#161616;color:var(--acc);display:inline-block;padding:10px 14px;transform:rotate(-2deg);margin-top:12px}
.v6 .pillars li{border-top:3px solid #161616;padding-top:18px}
.v6 .pillars .num{color:#161616}
.v6 .sched{background:var(--card)}
.v6 .tt thead th{background:#161616;color:#fff}
.v6 .tt tbody th{color:#161616}
.v6 .sat{background:var(--acc);color:#161616;--mute:#3A2F10}
.v6 .sat .sat-time{color:#161616}
.v6 .s-coaches{right:-2vw;top:40px;width:min(40vw,560px)}
.v6 .coach figure img{filter:grayscale(1) contrast(1.05)}
.v6 .coach:hover figure img{filter:none}
.v6 .gcount strong{color:#161616}
.v6 .gallery{background:var(--card)}
.v6 .private{background:#161616;color:#F3F2EE}
.v6 .private .lbl{color:var(--acc)}
.v6 .private .btn-dark{background:var(--acc);border-color:var(--acc);color:#111}
.v6 .s-private{left:-6vw;bottom:-30px;width:min(46vw,620px);opacity:.9}
.v6 .s-prices{right:-3vw;top:30px;width:min(40vw,540px)}
.v6 .price{background:var(--card);border:1px solid var(--line)}
.v6 .p1{background:var(--acc);border-color:var(--acc);--mute:#3A2F10}
.v6 .p1 .btn-acc{background:#161616;border-color:#161616;color:#fff}
.v6 .register{background:var(--card)}
.v6 .reg{background:#fff;border:1px solid var(--line)}
.v6 .contact h2{color:transparent;-webkit-text-stroke:2px #161616}
.v6 .contact h2::first-line{color:#161616}
.v6 .s-contact{right:-4vw;bottom:-20px;width:min(54vw,760px)}
.v6 .map{--mbg:#F3F2EF;--mroad:#fff;--mgreen:#D6D9CB;--mwater:#CDD5D8;--mlbl:#5B5A55;border:1px solid var(--line)}
'''
# ---------------------------------------------------------------- V7 Balta ir juoda
V7 = LIGHT_COMMON.replace('.lt', '.v7') + r'''
/* pure white paper and solid black blocks; one huge slash cuts across every block boundary */
.v7{--bg:#FFFFFF;--ink:#0F0F0F;--mute:#5E5E5E;--line:#E1E1DE;--card:#F3F3F1;--field:#fff;--fd:'Barlow Condensed',sans-serif;--fb:'Archivo',sans-serif;--dayh:#0F0F0F;--dayhi:#fff}
.v7 .dark{background:#0F0F0F;color:#F4F4F2;--ink:#F4F4F2;--mute:#A6A6A2;--line:#2A2A2A;--card:#1A1A1A;--field:#0F0F0F;--dayh:#D6A21E;--dayhi:#0F0F0F}
.v7 .sec-head h2{font-size:clamp(48px,7vw,112px)}
.v7 .lbl{color:var(--ink);font-weight:700}
.v7 .about .sec-head h2,.v7 .register .sec-head h2,.v7 .faq .sec-head h2{font-size:clamp(32px,3.6vw,54px)}
.v7 .s-about{right:-8vw;top:-150px;width:min(70vw,980px);z-index:1}
.v7 .about-pics{position:relative;z-index:2}
.v7 .pillars{gap:0;border:2px solid #0F0F0F}
.v7 .pillars li{padding:28px 24px}
.v7 .pillars li+li{border-left:2px solid #0F0F0F}
.v7 .pillars .num{color:#0F0F0F}
@media(max-width:960px){.v7 .pillars li+li{border-left:0;border-top:2px solid #0F0F0F}}
.v7 .s-sched{right:-6vw;bottom:-220px;width:min(46vw,640px)}
.v7 .tt thead th{color:var(--acc);border-bottom:2px solid var(--acc)}
.v7 .tt tbody th{color:#fff}
.v7 .sat{background:var(--acc);color:#0F0F0F;--mute:#3A2F10}
.v7 .sat .sat-time{color:#0F0F0F}
.v7 .coach figure{outline:2px solid #0F0F0F;outline-offset:-2px}
.v7 .gcount strong{color:#0F0F0F}
.v7 .s-gallery{left:-8vw;bottom:-160px;width:min(46vw,620px)}
.v7 .private{background:var(--acc);color:#0F0F0F;--mute:#3A2F10}
.v7 .price{border:2px solid #0F0F0F}
.v7 .p1{background:#0F0F0F;color:#F4F4F2;--mute:#A6A6A2}
.v7 .p1 .amt strong{color:var(--acc)}
.v7 .register{background:var(--card)}
.v7 .reg{background:#fff;border:2px solid #0F0F0F}
.v7 .s-contact{right:-6vw;top:-70px;width:min(50vw,700px)}
.v7 .contact h2{color:var(--acc)}
.v7 .map{--mbg:#1A1A1A;--mroad:#2E2E2E;--mgreen:#1F261C;--mwater:#1B2126}
'''
# ---------------------------------------------------------------- V8 Komiksas
V8 = LIGHT_COMMON.replace('.lt', '.v8') + r'''
/* comic-book panels: thick black frames, hard mustard offsets, halftone, speed-line slashes */
.v8{--bg:#FFFFFF;--ink:#121212;--mute:#4F4F4C;--line:#121212;--card:#fff;--field:#fff;--fd:'Barlow Condensed',sans-serif;--fb:'Chivo',sans-serif;--dayh:#121212;--dayhi:#fff;--dots:radial-gradient(circle,rgba(0,0,0,.13) 1.2px,transparent 1.6px) 0 0/8px 8px}
.v8 .sec-head h2,.v8 .contact h2,.v8 .private h2{font-style:italic}
.v8 .lbl{color:var(--ink);font-weight:700}
.v8 .btn{box-shadow:4px 4px 0 #121212;border-color:#121212}
.v8 .btn:hover{transform:translate(2px,2px);box-shadow:2px 2px 0 #121212}
.v8 .hero .btn{box-shadow:4px 4px 0 rgba(0,0,0,.8)}
.v8 .hero .btn-ghost{border-color:var(--acc)}
.v8 .about-pics figure{border:3px solid #121212;box-shadow:6px 6px 0 var(--acc)}
.v8 .s-about{left:-4vw;bottom:40px;width:min(42vw,560px)}
.v8 .pillars li{border:3px solid #121212;padding:24px;box-shadow:6px 6px 0 #121212;background:#fff}
.v8 .pillars .num{color:#121212;font-style:italic}
.v8 .sched{background:var(--dots),#F1F1EF}
.v8 .tt-wrap{border:3px solid #121212;box-shadow:8px 8px 0 var(--acc);background:#fff}
.v8 .tt thead th{background:#121212;color:#fff}
.v8 .tt tbody th{color:#121212;font-style:italic}
.v8 .tt tbody tr+tr th,.v8 .tt tbody tr+tr td{border-top-color:#DADAD6}
.v8 .sat{background:var(--acc);color:#121212;--mute:#3A2F10;border-left:3px solid #121212}
.v8 .sat .sat-time{color:#121212}
.v8 .day{border:3px solid #121212}
.v8 .day ul{border:0}
.v8 .steps{border-top:3px solid #121212}
.v8 .s-coaches{right:-3vw;top:30px;width:min(42vw,580px)}
.v8 .coach{border:3px solid #121212;box-shadow:8px 8px 0 #121212;background:#fff}
.v8 .coach:hover{box-shadow:8px 8px 0 var(--acc)}
.v8 .coach figure{border-bottom:3px solid #121212}
.v8 .c-body{padding:18px 20px 22px}
.v8 .gcount strong{color:#121212}
.v8 .gallery{background:var(--dots),#F1F1EF}
.v8 .gal li{border:3px solid #121212}
.v8 .private{background:var(--acc);color:#121212;--mute:#3A2F10}
.v8 .private .btn-dark{box-shadow:4px 4px 0 #fff}
.v8 .s-prices{right:-4vw;top:20px;width:min(40vw,540px)}
.v8 .price{border:3px solid #121212;box-shadow:8px 8px 0 #121212}
.v8 .p1{box-shadow:8px 8px 0 var(--acc)}
.v8 .p1 .amt strong{font-style:italic}
.v8 .register{background:var(--dots),#F1F1EF}
.v8 .reg{border:3px solid #121212;box-shadow:8px 8px 0 #121212}
.v8 .chip span,.v8 .f input,.v8 .f select,.v8 .f textarea{border:2px solid #121212}
.v8 .faq-list details{border-color:#121212;border-top-width:2px}
.v8 .s-contact{right:-2vw;top:20px;width:min(36vw,480px)}
.v8 .map{border:3px solid #121212;box-shadow:8px 8px 0 var(--acc);--mbg:#F1F1EF;--mroad:#fff;--mgreen:#DCDFD2;--mwater:#D3DADC;--mlbl:#4F4F4C}
.v8 .pop{border:3px solid #121212}
'''
# ---------------------------------------------------------------- V9 Pilka studija
V9 = LIGHT_COMMON.replace('.lt', '.v9') + r'''
/* grey studio: section titles pinned in a left rail, white panels, grey + mustard slashes */
.v9{--bg:#D9D9D5;--ink:#131313;--mute:#575754;--line:#BDBDB8;--card:#FFFFFF;--field:#fff;--fd:'Barlow Condensed',sans-serif;--fb:'Manrope',sans-serif;--r:4px;--dayh:#131313;--dayhi:#fff}
.v9 .rail{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);gap:clamp(28px,4vw,64px);align-items:start}
.v9 .coaches-sec .wrap,.v9 .gallery .wrap,.v9 .prices .wrap{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);column-gap:clamp(28px,4vw,64px);align-items:start}
.v9 .coaches-sec .sec-head,.v9 .gallery .sec-head,.v9 .prices .sec-head{position:sticky;top:110px;grid-row:span 2}
.v9 .coaches-sec .sec-head h2,.v9 .gallery .sec-head h2,.v9 .prices .sec-head h2{font-size:clamp(36px,3.6vw,56px)}
.v9 .prices-note{grid-column:2}
@media(max-width:960px){.v9 .coaches-sec .wrap,.v9 .gallery .wrap,.v9 .prices .wrap{display:block}.v9 .coaches-sec .sec-head,.v9 .gallery .sec-head,.v9 .prices .sec-head{position:static}}
.v9 .coaches{grid-template-columns:repeat(3,minmax(0,1fr))}
@media(max-width:1100px){.v9 .c-body h3{font-size:28px}}
@media(max-width:600px){.v9 .coaches{grid-template-columns:1fr}}
.v9 .lbl{color:#7A5A06}
.v9 .about-pics figure{box-shadow:0 1px 0 rgba(0,0,0,.08)}
.v9 .s-about{right:-6vw;top:-60px;width:min(48vw,640px)}
.v9 .pillars li{background:var(--card);padding:24px;border-radius:var(--r)}
.v9 .pillars .num{color:#8E8C86}
.v9 .sched{background:#E6E6E2}
.v9 .tt-wrap{background:#fff;border-radius:var(--r)}
.v9 .tt thead th{color:var(--mute);border-bottom:1px solid var(--line)}
.v9 .tt tbody th{color:#131313}
.v9 .sat{background:#131313;color:#fff;--mute:#A8A8A3}
.v9 .coach{background:var(--card);border-radius:var(--r);overflow:hidden}
.v9 .coach figure{border-radius:0}
.v9 .c-body{padding:18px 18px 22px}
.v9 .gcount strong{color:#131313}
.v9 .gal{grid-template-columns:repeat(3,minmax(0,1fr))}
.v9 .gal li{grid-column:auto;grid-row:auto}
.v9 .g1,.v9 .g6{grid-row:span 2}
.v9 .g7{grid-column:span 2}
.v9 .private{background:#131313;color:#F2F2EF}
.v9 .private .lbl{color:var(--acc)}
.v9 .private .btn-dark{background:var(--acc);border-color:var(--acc);color:#111}
.v9 .s-register{right:-5vw;top:30px;width:min(52vw,720px)}
.v9 .price{background:var(--card)}
.v9 .p1{background:#131313;color:#F2F2EF;--mute:#A8A8A3}
.v9 .p1 .amt strong{color:var(--acc)}
.v9 .reg{background:var(--card)}
.v9 .register{background:#E6E6E2}
.v9 .s-contact{right:-4vw;bottom:-40px;width:min(50vw,700px)}
.v9 .map{--mbg:#E9E9E6;--mroad:#fff;--mgreen:#D2D6C8;--mwater:#CBD2D5;--mlbl:#575754}
'''
# ---------------------------------------------------------------- V10 Geltona
V10 = LIGHT_COMMON.replace('.lt', '.v10') + r'''
/* the gym's mustard wall as a full ground: yellow and white bands, black slashes on yellow */
.v10{--bg:#F7F7F5;--ink:#141414;--mute:#585853;--line:#DCDBD6;--card:#fff;--field:#fff;--fd:'Barlow Condensed',sans-serif;--fb:'Work Sans',sans-serif;--dayh:#141414;--dayhi:#fff}
.v10 .yel{background:#D6A21E;color:#141414;--mute:#3A2F10;--line:rgba(0,0,0,.2);--acc:#141414;--acc2:#000;--acc-ink:#F7F7F5;--card:#fff;--dayh:#141414;--dayhi:#D6A21E}
.v10 .blk{background:#141414;color:#F2F1EC;--ink:#F2F1EC;--mute:#A9A8A2;--line:#2C2C2A;--card:#1E1E1C;--field:#141414}
.v10 .lbl{color:var(--ink);font-weight:700}
.v10 .about .sec-head h2,.v10 .register .sec-head h2,.v10 .faq .sec-head h2{font-size:clamp(32px,3.6vw,54px)}
.v10 .sec-head h2{font-size:clamp(48px,6.6vw,104px)}
.v10 .s-about{right:-5vw;top:36%;width:min(50vw,700px)}
.v10 .pillars li{border-left:4px solid var(--acc);padding-left:18px}
.v10 .pillars .num{color:#141414}
.v10 .s-sched{left:-6vw;bottom:-150px;width:min(40vw,540px)}
.v10 .tt-wrap{background:#fff}
.v10 .tt{color:#141414;--mute:#585853;--line:#E5E4DF}
.v10 .tt thead th{background:#141414;color:#D6A21E}
.v10 .sat{background:#141414;color:#fff;--mute:#A9A8A2}
.v10 .sat .sat-time{color:#D6A21E}
.v10 .day{background:#fff}
.v10 .day time{color:#141414}
.v10 .gcount strong{color:#141414}
.v10 .coach figure{border-radius:0 0 40px 0}
.v10 .s-gallery{right:-4vw;top:20px;width:min(42vw,560px)}
.v10 .gal li:nth-child(odd){border-radius:0 0 32px 0}
.v10 .gal li:nth-child(even){border-radius:32px 0 0 0}
.v10 .private .btn-dark{background:#D6A21E;border-color:#D6A21E;color:#141414}
.v10 .s-private{left:-6vw;top:-150px;width:min(36vw,480px)}
.v10 .private .streak path:nth-child(2){fill:#D6A21E}
.v10 .price{background:var(--card);border:1px solid var(--line)}
.v10 .p1{background:#141414;color:#F2F1EC;--mute:#A9A8A2;border-color:#141414}
.v10 .p1 .amt strong{color:#D6A21E}
.v10 .p1 .btn-acc{background:#D6A21E;border-color:#D6A21E;color:#141414}
.v10 .reg{border:2px solid #141414}
.v10 .reg .chip input:checked+span{color:#F7F7F5}
.v10 .s-contact{right:-4vw;top:-20px;width:min(42vw,560px)}
.v10 .contact h2{color:#D6A21E}
.v10 .map{--mbg:#1E1E1C;--mroad:#30302d;--mgreen:#20271d;--mwater:#1b2126}
.v10 .map .m-pin{fill:#D6A21E}
'''

def S(cls, seed, **kw):
    return streak(seed, cls='streak ' + cls, **kw)

LF = GF + 'family=Barlow+Condensed:ital,wght@0,600;0,700;0,800;1,800&'
VARIANTS += [
    dict(id='v6', name='Šviesus betonas', fonts=LF + 'family=Barlow:wght@400;500;600;700&display=swap', css=V6,
         hooks=dict(about_note='<p class="about-note">{SLOGAN}</p>', deco_about=S('s-about', 3), deco_coaches=S('s-coaches', 5),
                    deco_prices=S('s-prices', 11), deco_contact=S('s-contact', 13))),
    dict(id='v7', name='Balta ir juoda', fonts=LF + 'family=Archivo:wght@400;500;600;700&display=swap', css=V7,
         hooks=dict(deco_about=S('s-about', 21), deco_sched=S('s-sched', 22, flip=True), deco_gallery=S('s-gallery', 23),
                    deco_contact=S('s-contact', 24, flip=True))),
    dict(id='v8', name='Komiksas', fonts=LF + 'family=Chivo:wght@400;500;700;800&display=swap', css=V8,
         hooks=dict(deco_about=S('s-about', 31, flip=True), deco_coaches=S('s-coaches', 32, main='#121212', dark='#D6A21E', grey='#9B9B97'),
                    deco_prices=S('s-prices', 33), deco_contact=S('s-contact', 34, main='#121212', dark='#D6A21E'))),
    dict(id='v9', name='Pilka studija', fonts=LF + 'family=Manrope:wght@400;500;600;700;800&display=swap', css=V9,
         hooks=dict(deco_about=S('s-about', 41, main='#9C9A94', dark='#D6A21E', grey='#131313'), deco_register=S('s-register', 42),
                    deco_contact=S('s-contact', 43, main='#B3B1AB', dark='#131313', grey='#D6A21E'))),
    dict(id='v10', name='Geltona', fonts=LF + 'family=Work+Sans:wght@400;500;600;700&display=swap', css=V10,
         hooks=dict(deco_about=S('s-about', 51), deco_sched=S('s-sched', 52, main='#141414', dark='#F7F7F5', grey='#8E8C86'),
                    deco_gallery=S('s-gallery', 53, main='#141414', dark='#F7F7F5', grey='#8E8C86'),
                    deco_private=S('s-private', 54, dark='#F2F1EC'), deco_contact=S('s-contact', 55, dark='#F2F1EC'))),
]
BUILD = ['v1', 'v6', 'v7', 'v8', 'v9', 'v10']
# per-variant section classes (dark/yellow bands) are added by build.py via SECTION_CLS
SECTION_CLS = {
    'v7': {'sched': 'dark', 'gallery': 'dark', 'contact': 'dark'},
    'v10': {'sched': 'yel', 'gallery': 'yel', 'private': 'blk', 'register': 'yel', 'contact': 'blk'},
}
LIGHT = {'v6', 'v7', 'v8', 'v9', 'v10'}

from streaks import chain
VARIANTS[0]['hooks'].update(
    deco_about=S('s-about', 61, main='#D6A21E', dark='#E8B636', grey='#B3850F'),
    deco_coaches=S('s-coaches left', 62, flip=True, main='#D6A21E', dark='#E8B636', grey='#B3850F') + '<img class="chain-img c-move" id="chainEl" src="img/chain-broken-steel.svg" alt="" width="888" height="816" loading="lazy">',
    deco_prices=S('s-prices', 63, main='#D6A21E', dark='#E8B636', grey='#B3850F'),
    deco_faq=S('s-faq left', 65, main='#D6A21E', dark='#E8B636', grey='#B3850F', flip=True))
