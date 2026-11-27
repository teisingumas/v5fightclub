# -*- coding: utf-8 -*-
"""Generates the 5 design variants (LT + EN) as static, SEO-friendly HTML.
Usage: python3 tools/build.py   -> writes variants/*.html
"""
import json, os, sys
from html import escape as e
sys.path.insert(0, os.path.dirname(__file__))
from content import T, DAYS, COACHES, COACH_ORDER, GROUPS, TIMES, FRIDAY
from styles import BASE_CSS, VARIANTS, BUILD, SECTION_CLS, LIGHT

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'variants')
HERE = os.path.dirname(__file__)
V5 = open(os.path.join(HERE, 'logo_v5.txt')).read()
TXT = open(os.path.join(HERE, 'logo_txt.txt')).read()


def logo(cls='logo'):
    return f'<span class="{cls}"><span class="logo-v5">V5</span><span class="logo-fc">Fight<br>Club</span></span>'


def page_name(vid, lang):
    return f'{vid}.html' if lang == 'lt' else f'{vid}-en.html'


def group_when(g, t):
    d = t['days_pl']
    return f"{d[g['days'][0]]} {t['and_']} {d[g['days'][1]].lower()} {g['time']} · {d[4].lower()} {g['fri']} ({t['fri_joint']})"


def group_short(g, t):
    s = t['days_short']
    return f"{s[g['days'][0]]}, {s[g['days'][1]]} {g['time']}"


def cell(g, lang):
    who = ' ir ' if lang == 'lt' else ' & '
    names = who.join(COACHES[c]['name'] for c in g['coaches'])
    return f'<span class="cls">{e(g[lang])}</span><span class="who">{e(names)}</span>'


def schedule(t, lang):
    ids = t['ids']
    days = DAYS[lang]
    head = ''.join(f'<th scope="col">{d}</th>' for d in days)
    rows = ''
    for i, tm in enumerate(TIMES):
        tds = ''
        for di in range(4):
            g = next(g for g in GROUPS if g['time'] == tm and di in g['days'])
            tds += f'<td class="has-g"><button type="button" class="tt-btn" popovertarget="reg-pop" data-group="{g["id"]}">{cell(g, lang)}</button></td>'
        fr = FRIDAY.get(tm)
        tds += (f'<td class="fri"><span class="cls">{fr[lang]}</span><span class="who">{t["members"]}</span></td>'
                if fr else '<td class="fri empty" aria-label="—">—</td>')
        if i == 0:
            tds += (f'<td class="sat" rowspan="4"><strong>Open Gym</strong>'
                    f'<span class="sat-time">10:00–13:00</span><span class="who">{t["opengym"]}</span></td>')
        rows += f'<tr><th scope="row"><time>{tm}</time></th>{tds}</tr>'
    table = (f'<div class="tt-wrap"><table class="tt"><caption class="sr">{t["sched_lbl"]} – V5 Fight Club</caption>'
             f'<thead><tr><th scope="col">{t["time"]}</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
    # mobile: by day
    blocks = ''
    for di, d in enumerate(days):
        items = ''
        if di < 4:
            for tm in TIMES:
                g = next(g for g in GROUPS if g['time'] == tm and di in g['days'])
                items += f'<li class="has-g"><button type="button" class="tt-btn" popovertarget="reg-pop" data-group="{g["id"]}"><time>{tm}</time><span class="li-txt">{cell(g, lang)}</span></button></li>'
        elif di == 4:
            for tm, fr in FRIDAY.items():
                items += f'<li class="fri"><time>{tm}</time><div><span class="cls">{fr[lang]}</span><span class="who">{t["members"]}</span></div></li>'
        else:
            items = f'<li class="sat-li"><time>10:00</time><div><span class="cls">Open Gym · 10:00–13:00</span><span class="who">{t["opengym"]}</span></div></li>'
        blocks += f'<div class="day"><h3>{d}</h3><ul>{items}</ul></div>'
    return table + f'<div class="days">{blocks}</div>'


def coach_groups(cid):
    return [g for g in GROUPS if cid in g['coaches']]


def coaches(t, lang):
    ids = t['ids']
    cards, pops = '', ''
    for i, cid in enumerate(COACH_ORDER):
        c = COACHES[cid]; L = c[lang]
        gs = coach_groups(cid)
        img = (f'<img src="img/{c["img"]}" alt="{e(L["alt"])}" width="{c["w"]}" height="{c["h"]}" loading="lazy" '
               f'style="object-position:{c["pos"]}">')
        cards += (f'<li class="coach c{i+1}"><figure>{img}</figure><div class="c-body">'
                  f'<h3>{c["name"]}</h3><p class="role">{e(L["role"])}</p><p class="ach">{e(L["ach"])}</p>'
                  f'<p class="gcount"><strong>{len(gs)}</strong> {t["groups_word"](len(gs)).split(" ",1)[1]}</p>'
                  f'<button type="button" class="c-open" popovertarget="coach-{cid}">{t["open_coach"]}<span aria-hidden="true"> →</span></button>'
                  f'</div></li>')
        glist = ''.join(
            f'<li><div><strong>{e(g[lang])}</strong><span>{group_when(g, t)}</span></div>'
            f'<button type="button" class="btn btn-acc sm" popovertarget="reg-pop" data-group="{g["id"]}">{t["pop_reg"]}</button></li>' for g in gs)
        soc = c['social']
        pops += (f'<div id="coach-{cid}" popover class="pop"><button type="button" class="pop-x" popovertarget="coach-{cid}" '
                 f'popovertargetaction="hide" aria-label="{t["close"]}">×</button><div class="pop-grid">'
                 f'<div class="pop-img"><img src="img/{c["img"]}" alt="" width="{c["w"]}" height="{c["h"]}" loading="lazy" style="object-position:{c["pos"]}"></div>'
                 f'<div class="pop-body"><p class="role">{e(L["role"])}</p><h3>{c["name"]}</h3><p class="ach">{e(L["ach"])}</p>'
                 f'<ul class="pop-contact"><li><a href="tel:{c["phone"]}">{c["phone_h"]}</a></li>'
                 f'<li><a href="{soc[2]}" rel="noopener" target="_blank">{soc[0]} · {e(soc[1])}</a></li></ul>'
                 f'<h4>{t["pop_groups"]}</h4><ul class="pgroups">{glist}</ul>'
                 f'<div class="pop-banner"><div><strong>{t["pop_private"](L["su"])}</strong><span>{t["pop_private_txt"]}</span></div>'
                 f'<button type="button" class="btn btn-dark sm" popovertarget="priv-pop" data-private="{cid}">{t["pop_private_cta"]}</button></div>'
                 f'</div></div></div>')
    return f'<ul class="coaches">{cards}</ul>{pops}'


def gallery(t):
    dims = [(960, 1200), (960, 1200), (1179, 782), (1200, 800), (675, 1200), (800, 1200), (811, 1200)]
    return '<ul class="gal">' + ''.join(
        f'<li class="g{i+1}"><a class="gal-a" href="img/galerija-{i+1}.webp" data-i="{i}"><img src="img/galerija-{i+1}.webp" alt="{e(t["gal_alt"][i])}" width="{w}" height="{h}" loading="lazy"></a></li>'
        for i, (w, h) in enumerate(dims)) + '</ul>'


def form(t, lang):
    gopts = ''.join(f'<option value="{g["id"]}">{e(g[lang])} · {group_short(g, t)}</option>' for g in GROUPS)
    copts = ''.join(f'<option value="{cid}">{COACHES[cid]["name"]}</option>' for cid in COACH_ORDER)
    return f'''<form class="reg" id="reg-form" action="/registracija" method="post">
<fieldset class="f-type"><legend>{t["f_type"]}</legend>
<label class="chip"><input type="radio" name="type" value="group" id="f-type-group" checked><span>{t["f_group_t"]}</span></label>
<label class="chip"><input type="radio" name="type" value="private" id="f-type-private"><span>{t["f_private_t"]}</span></label>
<label class="chip"><input type="radio" name="type" value="single" id="f-type-single"><span>{t["f_single_t"]}</span></label></fieldset>
<div class="f-row"><label class="f g-only" for="f-group"><span>{t["f_group"]}</span><select id="f-group" name="group"><option value="">{t["f_group_ph"]}</option>{gopts}</select></label>
<label class="f p-only" for="f-coach"><span>{t["f_coach"]}</span><select id="f-coach" name="coach"><option value="">{t["f_coach_ph"]}</option>{copts}</select></label></div>
<div class="f-row"><label class="f" for="f-name"><span>{t["f_name"]} *</span><input id="f-name" name="name" required autocomplete="name"></label>
<label class="f" for="f-age"><span>{t["f_age"]}</span><input id="f-age" name="age" inputmode="numeric"></label></div>
<div class="f-row"><label class="f" for="f-email"><span>{t["f_email"]} *</span><input id="f-email" name="email" type="email" required autocomplete="email"></label>
<label class="f" for="f-phone"><span>{t["f_phone"]} *</span><input id="f-phone" name="phone" type="tel" required autocomplete="tel"></label></div>
<label class="f" for="f-msg"><span>{t["f_msg"]}</span><textarea id="f-msg" name="message" rows="3"></textarea></label>
<label class="consent" for="f-consent"><input type="checkbox" id="f-consent" name="consent" required><span>{t["f_consent"]}</span></label>
<button class="btn btn-acc" type="submit">{t["f_submit"]}</button>
<p class="f-note">{t["f_note"]}</p><p class="f-demo" role="status" hidden>{t["f_demo"]}</p></form>'''


def priv_pop(t, lang):
    copts = ''.join(f'<option value="{cid}">{COACHES[cid]["name"]}</option>' for cid in COACH_ORDER)
    return f'''<div id="priv-pop" popover class="pop pop-form"><button type="button" class="pop-x" popovertarget="priv-pop" popovertargetaction="hide" aria-label="{t["close"]}">×</button>
<form class="reg priv-form" action="/privati-treniruote" method="post"><h3>{t["pp_h"]}</h3><p class="pp-lead">{t["pp_lead"]}</p>
<label class="f" for="p-coach"><span>{t["f_coach"]} *</span><select id="p-coach" name="coach" required><option value="">{t["f_coach_ph"]}</option>{copts}</select></label>
<div class="f-row"><label class="f" for="p-name"><span>{t["f_name"]} *</span><input id="p-name" name="name" required autocomplete="name"></label>
<label class="f" for="p-phone"><span>{t["f_phone"]} *</span><input id="p-phone" name="phone" type="tel" required autocomplete="tel"></label></div>
<label class="f" for="p-email"><span>{t["f_email"]} *</span><input id="p-email" name="email" type="email" required autocomplete="email"></label>
<label class="f" for="p-time"><span>{t["pp_time"]}</span><input id="p-time" name="time"></label>
<label class="f" for="p-msg"><span>{t["f_msg"]}</span><textarea id="p-msg" name="message" rows="3"></textarea></label>
<label class="consent" for="p-consent"><input type="checkbox" id="p-consent" name="consent" required><span>{t["f_consent"]}</span></label>
<button class="btn btn-acc" type="submit">{t["pp_submit"]}</button>
<p class="f-note">{t["private_note"]}</p><p class="f-demo" role="status" hidden>{t["f_demo"]}</p></form></div>'''


def reg_pop(t, lang):
    gopts = ''.join(f'<option value="{g["id"]}">{e(g[lang])} · {group_short(g, t)}</option>' for g in GROUPS)
    data = {g['id']: dict(name=g[lang], when=group_when(g, t),
                          c=[dict(n=COACHES[c]['name'], i='img/' + COACHES[c]['img'], p=COACHES[c]['pos']) for c in g['coaches']])
            for g in GROUPS}
    return f'''<div id="reg-pop" popover class="pop reg-pop"><button type="button" class="pop-x" popovertarget="reg-pop" popovertargetaction="hide" aria-label="{t["close"]}">×</button>
<div class="rp-grid"><div class="rp-img" id="rp-img"></div>
<form class="reg rp-form" action="/registracija" method="post"><p class="lbl">{t["reg_lbl"]}</p><h3 id="rp-title">{t["reg_lbl"]}</h3><p class="rp-when" id="rp-when">{t["rp_lead"]}</p>
<label class="f" for="r-group"><span>{t["f_group"]} *</span><select id="r-group" name="group" required><option value="">{t["f_group_ph"]}</option>{gopts}</select></label>
<div class="f-row"><label class="f" for="r-name"><span>{t["f_name"]} *</span><input id="r-name" name="name" required autocomplete="name"></label>
<label class="f" for="r-phone"><span>{t["f_phone"]} *</span><input id="r-phone" name="phone" type="tel" required autocomplete="tel"></label></div>
<div class="f-row"><label class="f" for="r-email"><span>{t["f_email"]} *</span><input id="r-email" name="email" type="email" required autocomplete="email"></label>
<label class="f" for="r-age"><span>{t["f_age"]}</span><input id="r-age" name="age" inputmode="numeric"></label></div>
<label class="consent" for="r-consent"><input type="checkbox" id="r-consent" name="consent" required><span>{t["f_consent"]}</span></label>
<button class="btn btn-acc" type="submit">{t["f_submit"]}</button>
<p class="f-note">{t["f_note"]}</p><p class="f-demo" role="status" hidden>{t["f_demo"]}</p></form></div></div>
<script type="application/json" id="gdata">{json.dumps(data, ensure_ascii=False)}</script>'''


def lightbox(t):
    return (f'<dialog class="lb" id="lb" aria-label="{t["gallery_lbl"]}"><img id="lb-img" alt="">'
            f'<button type="button" class="lb-btn lb-prev" aria-label="{t["lb_prev"]}">‹</button>'
            f'<button type="button" class="lb-btn lb-next" aria-label="{t["lb_next"]}">›</button>'
            f'<button type="button" class="lb-btn lb-x" aria-label="{t["lb_close"]}">×</button></dialog>')


def gmap(t, lang, maps):
    pin = (f'<svg class="gmap-pin" viewBox="0 0 60 78" aria-hidden="true"><path d="M30 76C30 76 3 47 3 29a27 27 0 0 1 54 0c0 18-27 47-27 47z" fill="var(--acc)" stroke="#111" stroke-width="2.5"/>'
           f'<g transform="translate(5.3 6.2) scale(.165)"><path d="{V5}" fill="#111" stroke="#111" stroke-width="5"/></g></svg>')
    q = 'Verki%C5%B3%20g.%205%2C%20Vilnius'
    return (f'<a class="map gmap" href="{maps}" rel="noopener" target="_blank" aria-label="{t["map_open"]}"><iframe tabindex="-1" title="{t["map_title"]}" src="https://maps.google.com/maps?q={q}&amp;z=16&amp;hl={lang}&amp;output=embed" '
            f'loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>'
            f'<span class="gmap-tint" aria-hidden="true"></span>{pin}<span class="gmap-open">{t["map_open"]} ↗</span></a>')


def map_art(t):
    return f'''<div class="map" role="img" aria-label="{t['address']}"><svg viewBox="0 0 600 420" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<rect width="600" height="420" class="m-bg"/>
<path class="m-green" d="M0 0h170l-40 120-130 30zM430 300l170-40v160H380z"/>
<path class="m-water" d="M600 40c-90 40-120 100-210 110S260 230 240 300s-60 120-80 120h-30c30-20 60-60 70-120s70-150 170-170S560 60 600 0z"/>
<g class="m-road"><path d="M-10 250L620 170"/><path d="M120 -10L330 430"/><path d="M-10 360L620 300"/><path d="M430 -10L470 430"/></g>
<g class="m-road m-small"><path d="M0 80L600 40"/><path d="M220 -10L180 430"/><path d="M530 -10L560 430"/><path d="M0 170L330 140"/></g>
<text x="352" y="196" class="m-lbl" transform="rotate(-7 352 196)">Verkių g.</text>
<g transform="translate(300 214)"><circle r="34" class="m-pulse"/><path class="m-pin" d="M0 0c-14-18-22-30-22-42a22 22 0 0 1 44 0c0 12-8 24-22 42z"/><circle cy="-42" r="8" class="m-dot"/></g>
</svg><p class="map-note">{t['map_note']}</p></div>'''


SCRIPT = '''<script>{
const pops=document.querySelectorAll('[popover]');
let G={};try{G=JSON.parse(document.getElementById('gdata').textContent)}catch(_){}
function fillReg(id){const g=G[id];const sel=document.getElementById('r-group');if(sel)sel.value=id||'';
 const ti=document.getElementById('rp-title'),wh=document.getElementById('rp-when'),im=document.getElementById('rp-img');
 if(!g||!im)return;ti.textContent=g.name;wh.textContent=g.when;im.replaceChildren();im.dataset.n=g.c.length;
 g.c.forEach(c=>{const f=document.createElement('figure');const i=new Image();i.src=c.i;i.alt=c.n;i.style.objectPosition=c.p;const fc=document.createElement('figcaption');fc.textContent=c.n;f.append(i,fc);im.append(f)})}
document.addEventListener('click',ev=>{
 const rb=ev.target.closest('[popovertarget="reg-pop"][data-group]');if(rb){fillReg(rb.dataset.group);return}
 const pb=ev.target.closest('[popovertarget="priv-pop"][data-private]');
 if(pb){const s=document.getElementById('p-coach');if(s)s.value=pb.dataset.private;return}
 const a=ev.target.closest('a[href^="#"]');if(!a)return;
 pops.forEach(p=>{try{if(p.matches(':popover-open'))p.hidePopover()}catch(_){}});
 const f=document.getElementById('reg-form');if(!f)return;
 if(a.dataset.group){f.querySelector('#f-type-group').checked=true;f.querySelector('#f-group').value=a.dataset.group}
 if(a.dataset.type==='single'){f.querySelector('#f-type-single').checked=true}
});
const rs=document.getElementById('r-group');if(rs)rs.addEventListener('change',()=>fillReg(rs.value));
document.querySelectorAll('form.reg').forEach(f=>f.addEventListener('submit',ev=>{ev.preventDefault();const d=f.querySelector('.f-demo');if(d)d.hidden=false}));
const st=document.querySelectorAll('.steps');
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.5});st.forEach(x=>io.observe(x))}else st.forEach(x=>x.classList.add('in'));
const lb=document.getElementById('lb'),li=document.getElementById('lb-img'),ga=[...document.querySelectorAll('.gal-a')];let k=0;
function show(n){k=(n+ga.length)%ga.length;li.src=ga[k].getAttribute('href');li.alt=ga[k].querySelector('img').alt}
if(lb&&lb.showModal){ga.forEach((a,n)=>a.addEventListener('click',ev=>{ev.preventDefault();show(n);lb.showModal()}));
 lb.querySelector('.lb-prev').onclick=()=>show(k-1);lb.querySelector('.lb-next').onclick=()=>show(k+1);lb.querySelector('.lb-x').onclick=()=>lb.close();
 lb.addEventListener('click',ev=>{if(ev.target===lb)lb.close()});
 lb.addEventListener('keydown',ev=>{if(ev.key==='ArrowLeft')show(k-1);if(ev.key==='ArrowRight')show(k+1)})}
const ch=document.getElementById('chainEl');
if(ch){const KEY='v5chain',D={x:68,y:-190,w:300,r:-12,c:'steel',f:1};let S=Object.assign({},D);
 try{Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(_){}
 const ap=()=>{ch.style.setProperty('--cx',S.x+'%');ch.style.setProperty('--cy',S.y+'px');ch.style.setProperty('--cw',S.w+'px');ch.style.setProperty('--cr',S.r+'deg');ch.style.setProperty('--cf',S.f);ch.setAttribute('src',ch.getAttribute('src').split('chain-broken-')[0]+'chain-broken-'+S.c+'.svg');try{localStorage.setItem(KEY,JSON.stringify(S))}catch(_){}};
 if(/chain=edit/.test(location.search+location.hash)){document.body.classList.add('chain-edit');ch.loading='eager';
  const P=document.createElement('div');P.style.cssText='position:fixed;right:12px;bottom:12px;z-index:9999;background:#111;color:#F3F2EE;border:1px solid #D6A21E;padding:14px 16px;font:13px/1.4 sans-serif;width:270px;display:grid;gap:8px;box-shadow:0 10px 40px rgba(0,0,0,.6)';
  const row=(lab,key,min,max,st,u)=>{const l=document.createElement('label');l.style.cssText='display:grid;gap:2px';const t=document.createElement('span');const i=document.createElement('input');i.type='range';i.min=min;i.max=max;i.step=st;i.value=S[key];const upd=()=>{t.textContent=lab+': '+S[key]+u};i.oninput=()=>{S[key]=+i.value;upd();ap();out()};upd();l.append(t,i);P.append(l);return ()=>{i.value=S[key];upd()}};
  const h=document.createElement('strong');h.textContent='Grandinės valdymas';h.style.color='#D6A21E';P.append(h);
  const hint=document.createElement('span');hint.textContent='Tempk grandinę pele arba naudok slankiklius.';hint.style.opacity='.7';P.append(hint);
  const rx=row('Horizontaliai','x',0,100,1,'%'),ry=row('Vertikaliai','y',-500,500,5,'px'),rw=row('Dydis','w',80,900,5,'px'),rr=row('Pasukimas','r',-180,180,1,'°');
  const sel=document.createElement('select');[['steel','Pilka'],['gold','Geltona']].forEach(([v,n])=>{const o=document.createElement('option');o.value=v;o.textContent='Spalva: '+n;sel.append(o)});sel.value=S.c;sel.onchange=()=>{S.c=sel.value;ap();out()};P.append(sel);
  const fl=document.createElement('label');const fc=document.createElement('input');fc.type='checkbox';fc.checked=S.f<0;fc.onchange=()=>{S.f=fc.checked?-1:1;ap();out()};fl.append(fc,document.createTextNode(' Apversti'));P.append(fl);
  const o=document.createElement('code');o.style.cssText='background:#1d1d1c;padding:8px;font-size:12px;word-break:break-all;user-select:all';P.append(o);
  const out=()=>{o.textContent='x='+S.x+'% y='+S.y+'px dydis='+S.w+'px pasukimas='+S.r+'° spalva='+S.c+(S.f<0?' apversta':'')};
  const bs=document.createElement('div');bs.style.cssText='display:flex;gap:8px';const b1=document.createElement('button'),b2=document.createElement('button');
  [b1,b2].forEach(b=>b.style.cssText='flex:1;min-height:36px;border:0;font:700 12px sans-serif;cursor:pointer');b1.style.background='#D6A21E';b1.textContent='Kopijuoti';b2.textContent='Atstatyti';
  b1.onclick=()=>{try{navigator.clipboard.writeText(o.textContent);b1.textContent='Nukopijuota'}catch(_){} };b2.onclick=()=>{S=Object.assign({},D);ap();[rx,ry,rw,rr].forEach(f=>f());sel.value=S.c;fc.checked=false;out()};
  bs.append(b1,b2);P.append(bs);document.body.append(P);out();
  let dr=null;ch.addEventListener('pointerdown',e=>{e.preventDefault();ch.setPointerCapture(e.pointerId);dr={sx:e.clientX,sy:e.clientY,x:S.x,y:S.y,W:ch.parentElement.clientWidth}});
  ch.addEventListener('pointermove',e=>{if(!dr)return;S.x=Math.round(dr.x+(e.clientX-dr.sx)/dr.W*100);S.y=Math.round(dr.y+e.clientY-dr.sy);ap();rx();ry();out()});
  ch.addEventListener('pointerup',()=>{dr=null});}
 ap()}
}</script>'''


def jsonld(t, lang):
    org = {"@context": "https://schema.org", "@type": "SportsActivityLocation", "name": "V5 Fight Club",
           "description": t['desc'], "image": "img/hero.webp", "telephone": "+37064625975",
           "address": {"@type": "PostalAddress", "streetAddress": "Verkių g. 5", "addressLocality": "Vilnius", "addressCountry": "LT"},
           "sport": ["Muay Thai", "Kickboxing"], "priceRange": "15–100 €",
           "openingHoursSpecification": [
               {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:30", "closes": "20:30"},
               {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "13:00"}],
           "employee": [{"@type": "Person", "name": COACHES[c]['name'], "jobTitle": COACHES[c][lang]['role']} for c in COACH_ORDER]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t['faq']]}
    return ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (org, faq))


def sec_head(lbl, h, cls='', tag='h2'):
    return f'<div class="sec-head {cls}"><p class="lbl">{lbl}</p><{tag}>{h}</{tag}></div>'


def render(v, lang):
    t = T[lang]; ids = t['ids']; vid = v['id']; hk = v.get('hooks', {})
    other = page_name(vid, t['other'])
    navl = ''.join(f'<li><a href="#{ids[k]}">{lbl}</a></li>' for k, lbl in t['nav'])
    lang_sw = (f'<div class="lang" aria-label="Language"><a href="{page_name(vid,"lt")}" hreflang="lt" lang="lt"{" aria-current=\"page\"" if lang=="lt" else ""}>LT</a>'
               f'<a href="{page_name(vid,"en")}" hreflang="en" lang="en"{" aria-current=\"page\"" if lang=="en" else ""}>EN</a></div>')
    pillars = ''.join(f'<li><span class="num">0{i+1}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(t['pillars']))
    steps = ''.join(f'<li><span class="num">0{i+1}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(t['steps']))
    prices = ''.join(
        f'<li class="price p{i+1}"><h3>{n}</h3><p class="amt"><strong>{a}</strong>{f"<span>{u}</span>" if u else ""}</p><p>{d}</p>' +
        (f'<a class="btn {"btn-acc" if i==0 else "btn-line"}" href="#{ids["reg"]}"{" data-type=\"single\"" if i==1 else ""}>{t["price_cta"][i]}</a></li>' if i < 2 else f'<button type="button" class="btn btn-line" popovertarget="priv-pop" data-private="">{t["price_cta"][i]}</button></li>')
        for i, (n, a, u, d) in enumerate(t['prices']))
    faq = ''.join(f'<details><summary><span>{q}</span><i aria-hidden="true"></i></summary><p>{a}</p></details>' for q, a in t['faq'])
    sale = [(f'img/sale-{i}.webp', t['sale_alt'][i-1]) for i in range(1, 5)]
    sdims = {1: (1200, 1200), 2: (900, 1200), 3: (800, 1200), 4: (960, 1200)}
    pics = ''.join(f'<figure class="ap{i}"><img src="{s}" alt="{e(a)}" width="{sdims[i][0]}" height="{sdims[i][1]}" loading="lazy"></figure>'
                   for i, (s, a) in enumerate(sale, 1))
    phones = ''.join(f'<li><span>{COACHES[c]["name"]}</span> <a href="tel:{COACHES[c]["phone"]}">{COACHES[c]["phone_h"]}</a></li>' for c in COACH_ORDER)
    socials = ''.join(f'<li><a href="{COACHES[c]["social"][2]}" rel="noopener" target="_blank">{COACHES[c]["social"][0]} · {e(COACHES[c]["social"][1])}</a></li>' for c in COACH_ORDER)
    marquee = ''.join(f'<span>{m}</span>' for m in t['marquee'])
    stats = ''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a, b in t['stats'])
    SC = lambda k: (' ' + SECTION_CLS.get(vid, {}).get(k, '')).rstrip()
    H = lambda k: hk.get(k, '').replace('{SLOGAN}', t['slogan']).replace('{MARQUEE}', marquee).replace('{STATS}', stats)
    maps = 'https://www.google.com/maps/dir/?api=1&amp;destination=Verki%C5%B3+g.+5%2C+Vilnius'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="claude:viewport-fit-sides" content="cover">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="alternate" hreflang="lt" href="{page_name(vid,'lt')}"><link rel="alternate" hreflang="en" href="{page_name(vid,'en')}"><link rel="alternate" hreflang="x-default" href="{page_name(vid,'lt')}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}"><meta property="og:image" content="img/hero.webp"><meta property="og:locale" content="{'lt_LT' if lang=='lt' else 'en_GB'}">
<script>document.documentElement.classList.add('js')</script>
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="preload" as="image" href="img/hero.webp" fetchpriority="high">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{v['fonts'] if 'Manrope' in v['fonts'] else v['fonts'].replace('&display=swap', '&family=Manrope:wght@700&display=swap')}">
<style>{BASE_CSS}{v['css']}</style>
{jsonld(t, lang)}
</head>
<body class="{vid}{' lt' if vid in LIGHT else ''}">
<a class="skip" href="#{ids['about']}">{t['skip']}</a>
<header class="nav"><div class="topbar"><a href="#{ids['reg']}">{t['bar_txt']} <strong>{t['bar_cta']}</strong><svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M8.5 3.5 13 8l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></a></div><div class="nav-in">
<a class="brand" href="#top">{logo()}</a>
<nav aria-label="{t['footer_nav']}"><ul class="links">{navl}</ul></nav>
<div class="nav-r">{lang_sw}<a class="btn btn-acc sm nav-cta" href="#{ids['reg']}">{t['nav_cta']}</a>
<details class="menu"><summary aria-label="{t['menu']}"><span></span><span></span><span></span></summary><div class="menu-panel"><ul>{navl}</ul><a class="btn btn-acc" href="#{ids['reg']}">{t['cta1']}</a></div></details></div>
</div></header>
<main>
<section class="hero" id="top">
<img class="hero-img" src="img/hero.webp" alt="{e(t['hero_alt'])}" width="942" height="1670" fetchpriority="high">
{H('hero_deco')}
<div class="hero-in wrap"><p class="kicker">{t['kicker']}</p><h1><span>V5 FIGHT</span> <span>CLUB</span></h1>
<div class="hero-row"><p class="lead">{t['lead']}</p>
<div class="ctas"><a class="btn btn-acc" href="#{ids['reg']}">{t['cta1']}</a><a class="btn btn-ghost" href="#{ids['sched']}">{t['cta2']}</a></div></div>
</div>
</section>
{H('after_hero')}
<section class="sec about{SC("about")}" id="{ids['about']}">{H('deco_about')}<div class="wrap">
<div class="about-grid"><div class="about-text">{sec_head(t['about_lbl'], t['about_h'])}{''.join(f'<p>{p}</p>' for p in t['about_p'])}{H('about_note')}</div>
<div class="about-pics">{pics}</div></div>
<ol class="pillars">{pillars}</ol></div></section>
{H('before_sched')}
<section class="sec sched{SC("sched")}" id="{ids['sched']}">{H('deco_sched')}<div class="wrap">
<div class="sched-head">{sec_head(t['sched_lbl'], t['sched_h'])}<p class="sched-info"><strong>{t['sched_addr']}</strong><br>{t['sched_info']}</p></div>
{schedule(t, lang)}
<p class="sched-note">{t['sched_note']}</p>
<ol class="steps">{steps}</ol></div></section>
{H('before_coaches')}
<section class="sec coaches-sec{SC("coaches")}" id="{ids['coaches']}">{H('deco_coaches')}<div class="wrap">
{sec_head(t['coaches_lbl'], t['coaches_h'])}
{coaches(t, lang)}</div></section>
<section class="sec gallery{SC("gallery")}" id="{ids['gallery']}">{H('deco_gallery')}<div class="wrap">
{sec_head(t['gallery_lbl'], t['gallery_h'])}
{gallery(t)}</div></section>
<section class="sec private{SC("private")}" id="{ids['private']}">{H('deco_private')}<div class="wrap private-in">
<div class="private-text"><p class="lbl">{t['private_lbl']}</p><h2>{t['private_h']}</h2><p class="private-sub">{t['private_sub']}</p></div>
<div class="private-side"><ol class="ticks nums">{''.join(f'<li>{x}</li>' for x in t['private_li'])}</ol>
<button type="button" class="btn btn-dark" popovertarget="priv-pop" data-private="">{t['private_cta']}</button>
<p class="private-note">{t['private_note']}</p></div></div></section>
<section class="sec prices{SC("prices")}" id="{ids['prices']}">{H('deco_prices')}<div class="wrap">
{sec_head(t['prices_lbl'], t['prices_h'])}
<ul class="price-list">{prices}</ul>
<p class="prices-note">{t['prices_note']}</p></div></section>
<section class="sec register{SC("register")}" id="{ids['reg']}">{H('deco_register')}<div class="wrap reg-in">
<div class="reg-text">{sec_head(t['reg_lbl'], t['reg_h'])}<ol class="steps mini">{steps}</ol></div>
{form(t, lang)}</div></section>
<section class="sec faq{SC("faq")}" id="{ids['faq']}">{H('deco_faq')}<div class="wrap faq-in">
{sec_head(t['faq_lbl'], t['faq_h'])}
<div class="faq-list">{faq}</div></div></section>
<section class="sec contact{SC("contact")}" id="{ids['contact']}">{H('deco_contact')}<div class="wrap contact-in">
<div class="contact-text"><div><h2>{t['contact_lbl']}</h2>
<address><a href="{maps}" rel="noopener" target="_blank">{t['address']}</a></address>
<a class="btn btn-acc" href="{maps}" rel="noopener" target="_blank">{t['directions']}</a></div>
<p class="call">{t['call']}<br><a href="tel:+37064625975">+370 646 25975</a> · {t['call_who']}</p></div>
{gmap(t, lang, maps)}</div></section>
</main>
{H('before_footer')}
<footer class="foot"><div class="wrap foot-in">
<div class="foot-brand">{logo()}<p>{t['footer_tag']}<br>{t['address']}</p>{lang_sw}</div>
<nav aria-label="{t['footer_nav']}"><h2>{t['footer_nav']}</h2><ul>{navl}</ul></nav>
<div><h2>{t['footer_coaches']}</h2><ul class="foot-phones">{phones}</ul></div>
<div><h2>{t['social_h']}</h2><ul>{socials}</ul></div>
</div><div class="wrap foot-bottom"><p>© 2026 V5 Fight Club. {t['rights']}</p><a href="{other}" hreflang="{t['other']}">{'English version' if lang=='lt' else 'Lietuviška versija'}</a></div></footer>
{priv_pop(t, lang)}
{reg_pop(t, lang)}
{lightbox(t)}
{SCRIPT}
</body>
</html>'''


SITE = 'https://v5.21pixels.lt'
PROD_VARIANT = 'v1'
# Temporary address: keep it out of search engines. Set to False on the final domain.
NOINDEX = True


def prod(html, vid, lang):
    """Turn a variant page into the live page: / (LT) and /en/ (EN), root-relative assets, absolute SEO URLs."""
    h = html.replace(f'href="{vid}.html"', 'href="/"').replace(f'href="{vid}-en.html"', 'href="/en/"')
    for a in ('src="img/', 'href="img/', 'url(img/'):
        h = h.replace(a, a.replace('img/', '/img/'))
    h = h.replace('content="img/', f'content="{SITE}/img/').replace('"image": "img/', f'"image": "{SITE}/img/')
    for code, path in (('lt', '/'), ('en', '/en/'), ('x-default', '/')):
        h = h.replace(f'<link rel="alternate" hreflang="{code}" href="{path}">', f'<link rel="alternate" hreflang="{code}" href="{SITE}{path}">')
    canon = SITE + ('/' if lang == 'lt' else '/en/')
    h = h.replace('<meta name="description"', f'<link rel="canonical" href="{canon}">\n<meta property="og:url" content="{canon}">\n<meta name="description"', 1)
    if NOINDEX:
        h = h.replace('<meta name="description"', '<meta name="robots" content="noindex, nofollow">\n<meta name="description"', 1)
    return h


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for v in [v for v in VARIANTS if v['id'] in BUILD]:
        for lang in ('lt', 'en'):
            with open(os.path.join(OUT, page_name(v['id'], lang)), 'w') as f:
                f.write(render(v, lang))
    v = next(v for v in VARIANTS if v['id'] == PROD_VARIANT)
    os.makedirs(os.path.join(ROOT, 'en'), exist_ok=True)
    open(os.path.join(ROOT, 'index.html'), 'w').write(prod(render(v, 'lt'), v['id'], 'lt'))
    open(os.path.join(ROOT, 'en', 'index.html'), 'w').write(prod(render(v, 'en'), v['id'], 'en'))
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n' if NOINDEX else f'User-agent: *\nAllow: /\nDisallow: /variants/\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n')
    alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{SITE}{u}"/>' for c, u in (('lt', '/'), ('en', '/en/')))
    urls = ''.join(f'<url><loc>{SITE}{u}</loc>{alt}<changefreq>weekly</changefreq></url>' for u in ('/', '/en/'))
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + '</urlset>\n')
    print('ok', BUILD, '+ live:', PROD_VARIANT)
