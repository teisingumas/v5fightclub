/* V5 Admin — salės valdymo programa (vanilla JS, be priklausomybių) */
(() => {
'use strict';

const S = { me: null, csrf: '', summary: null, regFilter: 'all', memFilter: 'all', evType: 'all' };
const $app = document.getElementById('app');
const $sheet = document.getElementById('sheet-root');
const $toast = document.getElementById('toast');

// ---------- Pagalbinės ----------
const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const eur = (v) => (Math.round(Number(v) * 100) / 100).toLocaleString('lt-LT', { maximumFractionDigits: 2 }) + ' €';
const initials = (n) => String(n || '?').trim().split(/\s+/).slice(0, 2).map((p) => p[0] || '').join('').toUpperCase();
const telHref = (p) => 'tel:' + String(p || '').replace(/[^\d+]/g, '');
const pad = (n) => String(n).padStart(2, '0');
const todayStr = () => { const d = new Date(); return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`; };
const MONTHS = ['saus.', 'vas.', 'kov.', 'bal.', 'geg.', 'birž.', 'liep.', 'rugp.', 'rugs.', 'spal.', 'lapkr.', 'gruod.'];
const parseDT = (s) => new Date(String(s).replace(' ', 'T'));
function niceDate(s) { if (!s) return '—'; const d = parseDT(s.length === 10 ? s + 'T00:00' : s); return `${d.getFullYear()} ${MONTHS[d.getMonth()]} ${d.getDate()} d.`; }
function rel(s) {
  const d = parseDT(s), diff = (Date.now() - d) / 1000;
  if (diff < 60) return 'ką tik';
  if (diff < 3600) return `prieš ${Math.floor(diff / 60)} min.`;
  if (diff < 86400 && d.getDate() === new Date().getDate()) return `šiandien ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  if (diff < 172800) return `vakar ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  return `${MONTHS[d.getMonth()]} ${d.getDate()} d.`;
}
function plusMonth(s) {
  const [y, m, d] = s.split('-').map(Number);
  let ny = y, nm = m + 1; if (nm > 12) { nm = 1; ny++; }
  const last = new Date(ny, nm, 0).getDate();
  return `${ny}-${pad(nm)}-${pad(Math.min(d, last))}`;
}
function daysText(m) {
  if (m.status === 'none') return 'Mokėjimų dar nėra';
  if (m.days > 0) return `Galioja iki ${m.valid_until} · liko ${m.days} d.`;
  if (m.days === 0) return `Baigėsi šiandien (${m.valid_until})`;
  return `Baigėsi ${m.valid_until} · prieš ${-m.days} d.`;
}
const memTag = (m) => `<span class="tag t-${m.status}">${esc(m.label)}</span>`;
const regTag = (r) => r.member_id ? '<span class="tag t-member">Narys</span>'
  : r.status === 'new' ? '<span class="tag t-new">Nesusisiekta</span>' : '<span class="tag t-contacted">Susisiekta</span>';

const ICONS = {
  inbox: '<path d="M4 4h16v16H4z"/><path d="M4 13h5l1 3h4l1-3h5"/>',
  users: '<circle cx="9" cy="7.5" r="3.5"/><path d="M2.5 20v-1a6.5 6.5 0 0 1 13 0v1"/><path d="M16 4a3.5 3.5 0 0 1 0 7"/><path d="M21.5 20v-1a6.5 6.5 0 0 0-4-6"/>',
  euro: '<path d="M17.5 6.5a7 7 0 1 0 0 11"/><path d="M4 10h9M4 14h9"/>',
  history: '<path d="M3 12a9 9 0 1 0 2.6-6.4L3 8"/><path d="M3 3v5h5"/><path d="M12 7.5V12l3 2"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-4.2-4.2"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  back: '<path d="m15 18-6-6 6-6"/>',
  phone: '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
  mail: '<path d="M3 5h18v14H3z"/><path d="m3 6 9 7 9-7"/>',
  edit: '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13.5 6.5 4 4"/>',
  user: '<circle cx="12" cy="8" r="4"/><path d="M4 21v-1a8 8 0 0 1 16 0v1"/>',
  check: '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
  close: '<path d="M6 6l12 12M18 6 6 18"/>',
};
const icon = (n) => `<svg class="i" viewBox="0 0 24 24" aria-hidden="true">${ICONS[n]}</svg>`;

// ---------- API ----------
async function api(action, data = {}) {
  let res;
  try {
    res = await fetch('api.php?a=' + action, {
      method: 'POST', credentials: 'same-origin',
      headers: { 'Content-Type': 'application/json', 'X-CSRF': S.csrf },
      body: JSON.stringify(data),
    });
  } catch (e) { throw new Error('Nėra ryšio. Patikrinkite internetą ir bandykite dar kartą.'); }
  let j = {};
  try { j = await res.json(); } catch (e) { /* tuščias */ }
  if (res.status === 401 && action !== 'login') { S.me = null; renderLogin(); throw new Error(j.error || 'Reikia prisijungti'); }
  if (!res.ok || j.ok === false) throw new Error(j.error || 'Klaida ' + res.status);
  return j;
}

let toastT;
function toast(msg, opts = {}) {
  clearTimeout(toastT);
  $toast.className = 'on' + (opts.error ? ' err' : '');
  $toast.innerHTML = `<span>${esc(msg)}</span>` + (opts.undo ? '<button type="button">Atšaukti</button>' : '');
  if (opts.undo) $toast.querySelector('button').onclick = () => { $toast.className = ''; opts.undo(); };
  toastT = setTimeout(() => { $toast.className = ''; }, opts.undo ? 6000 : 3000);
}
const fail = (e) => toast(e.message || String(e), { error: true });

// ---------- Sheet ----------
function sheet(title, bodyHtml, mount) {
  $sheet.innerHTML = `<div class="scrim"><div class="sheet" role="dialog" aria-modal="true" aria-label="${esc(title)}">
    <h3>${esc(title)}<button type="button" class="icon-btn" data-close aria-label="Uždaryti">${icon('close')}</button></h3>${bodyHtml}</div></div>`;
  const scrim = $sheet.firstElementChild;
  const close = () => { $sheet.innerHTML = ''; document.removeEventListener('keydown', onKey); };
  const onKey = (e) => { if (e.key === 'Escape') close(); };
  document.addEventListener('keydown', onKey);
  scrim.addEventListener('click', (e) => { if (e.target === scrim || e.target.closest('[data-close]')) close(); });
  const first = scrim.querySelector('input, select, textarea, button:not([data-close])');
  if (first) setTimeout(() => first.focus(), 50);
  mount && mount(scrim.querySelector('.sheet'), close);
}
function confirmSheet(title, text, okLabel, onOk, danger = true) {
  sheet(title, `<p style="margin:0 0 20px;color:var(--muted)">${esc(text)}</p>
    <div class="grid2"><button class="btn ghost" data-close type="button">Ne</button><button class="btn ${danger ? 'danger' : 'gold'}" data-ok type="button">${esc(okLabel)}</button></div>`,
  (el, close) => { el.querySelector('[data-ok]').onclick = async () => { close(); await onOk(); }; });
}
const formData = (form) => Object.fromEntries(new FormData(form).entries());
async function submitting(form, fn) {
  const btn = form.querySelector('[type=submit]'); const err = form.querySelector('.err');
  if (btn) btn.disabled = true; if (err) err.textContent = '';
  try { await fn(); } catch (e) { if (err) err.textContent = e.message; else fail(e); } finally { if (btn) btn.disabled = false; }
}
const opts = (list, val, empty = 'Nepasirinkta') => `<option value="">${empty}</option>` +
  [...new Set([...(list || []), ...(val && !(list || []).includes(val) ? [val] : [])])].map((g) => `<option ${g === val ? 'selected' : ''}>${esc(g)}</option>`).join('');

// ---------- Prisijungimas ----------
function renderLogin() {
  $sheet.innerHTML = '';
  document.title = 'Prisijungti · V5 Admin';
  $app.innerHTML = `<main class="login">
    <h1 class="mark">V5<span>Fightclub</span></h1>
    <p>Salės valdymas treneriams: registracijos, nariai ir mokėjimai.</p>
    <form id="lf" novalidate>
      <div class="field"><label for="lu">Vartotojas</label><input id="lu" name="user" autocomplete="username" autocapitalize="none" required></div>
      <div class="field"><label for="lp">Slaptažodis</label><input id="lp" name="pass" type="password" autocomplete="current-password" required></div>
      <p class="err" role="alert"></p>
      <button class="btn gold block" type="submit">Prisijungti</button>
    </form>
    <div class="note">Bandomoji versija: vienas bendras prisijungimas. Telefone liksite prisijungę 90 dienų.</div>
  </main>`;
  const f = document.getElementById('lf');
  f.onsubmit = (e) => { e.preventDefault(); submitting(f, async () => {
    const j = await api('login', formData(f)); boot(j);
  }); };
  setTimeout(() => document.getElementById('lu').focus(), 50);
}

function boot(me) {
  S.me = me.user; S.csrf = me.csrf; S.groups = me.groups; S.trainers = me.trainers;
  S.defaultAmount = me.default_amount; S.singleAmount = me.single_amount;
  if (!location.hash || location.hash === '#/') location.hash = '#/registracijos'; else route();
}

// ---------- Karkasas ----------
const TABS = [
  ['registracijos', 'Registracijos', 'inbox'], ['nariai', 'Nariai', 'users'],
  ['mokejimai', 'Mokėjimai', 'euro'], ['istorija', 'Istorija', 'history'],
];
function shell(tab, { title, back, right = '', body, fab = '' }) {
  const n = S.summary || { new_regs: 0, members: { debt: 0, none: 0, expiring: 0 } };
  const badges = { registracijos: n.new_regs, mokejimai: (n.members.debt || 0) + (n.members.none || 0) };
  document.title = `${title} · V5 Admin`;
  $app.innerHTML = `<div class="shell">
    <nav class="nav" aria-label="Pagrindinis meniu">
      <div class="brand">V5<br><span>Admin</span></div>
      ${TABS.map(([k, l, ic]) => `<a href="#/${k}" ${k === tab ? 'aria-current="page"' : ''}>${icon(ic)}<span>${l}</span>${badges[k] ? `<span class="badge" aria-label="${badges[k]} laukia">${badges[k]}</span>` : ''}</a>`).join('')}
    </nav>
    <div class="main">
      <header class="top"><div class="wrap">
        ${back ? `<a class="icon-btn" href="${back}" aria-label="Atgal">${icon('back')}</a>` : ''}
        <h1 class="title ${back ? 'sm' : ''}">${esc(title)}</h1>
        ${right || `<button class="icon-btn" type="button" id="acct" aria-label="Paskyra">${icon('user')}</button>`}
      </div></header>
      <div class="wrap" id="view">${body}</div>
    </div>
    ${fab}
  </div>`;
  const acct = document.getElementById('acct');
  if (acct) acct.onclick = () => sheet('Paskyra', `<p style="margin:0 0 20px;color:var(--muted)">Prisijungęs: <b style="color:var(--text)">${esc(S.me.name)}</b> (${esc(S.me.login)})</p>
    <button class="btn danger block" type="button" data-out>Atsijungti</button>`, (el) => {
    el.querySelector('[data-out]').onclick = async () => { try { await api('logout'); } catch (e) {} S.me = null; S.csrf = ''; renderLogin(); };
  });
  window.scrollTo(0, 0);
  return document.getElementById('view');
}
async function refreshSummary() { try { S.summary = await api('summary'); } catch (e) {} }

// ---------- Maršrutai ----------
async function route() {
  if (!S.me) return;
  const parts = location.hash.replace(/^#\/?/, '').split('/');
  const [tab, id] = parts;
  $sheet.innerHTML = '';
  await refreshSummary();
  try {
    if (tab === 'registracijos' && id) return await viewReg(+id);
    if (tab === 'registracijos') return await viewRegs();
    if (tab === 'nariai' && id === 'naujas') return viewNewMember();
    if (tab === 'nariai' && id) return await viewMember(+id);
    if (tab === 'nariai') return await viewMembers();
    if (tab === 'mokejimai') return await viewPayments();
    if (tab === 'istorija') return await viewHistory();
    location.hash = '#/registracijos';
  } catch (e) { if (S.me) fail(e); }
}
window.addEventListener('hashchange', route);

function debounce(fn, ms = 250) { let t; return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms); }; }
const searchBox = (ph, val = '') => `<label class="search">${icon('search')}<span class="sr">Paieška</span><input type="search" id="q" placeholder="${esc(ph)}" value="${esc(val)}" autocomplete="off"></label>`;

// ---------- Registracijos ----------
async function viewRegs() {
  const v = shell('registracijos', { title: 'Registracijos', body: `${searchBox('Ieškoti: el. paštas, vardas, tel.', S.regQ || '')}
    <div class="chips" role="group" aria-label="Filtras">${[['all', 'Visos'], ['new', 'Nesusisiekta'], ['contacted', 'Susisiekta'], ['member', 'Tapo nariais']]
      .map(([k, l]) => `<button class="chip" type="button" data-f="${k}" aria-pressed="${S.regFilter === k}">${l}${k === 'new' && S.summary?.new_regs ? `<span class="n">${S.summary.new_regs}</span>` : ''}</button>`).join('')}</div>
    <div id="list"><div class="loading">Kraunama…</div></div>` });
  const load = async () => {
    const j = await api('reg_list', { status: S.regFilter, q: S.regQ || '' });
    v.querySelector('#list').innerHTML = j.items.length ? `<div class="list">${j.items.map((r) => `
      <a class="item" href="#/registracijos/${r.id}">
        <div class="av">${esc(initials(r.full_name))}</div>
        <div class="body"><div class="name">${esc(r.full_name)}${r.repeat_count > 0 ? ` <span style="color:var(--gold);font-size:14px">×${r.repeat_count + 1}</span>` : ''}</div>
          <div class="sub">${esc(r.email)}</div><div class="sub">${esc(r.group_name || r.type)}</div></div>
        <div class="side">${regTag(r)}<span class="sub">${esc(rel(r.updated_at))}</span></div>
      </a>`).join('')}</div>`
      : `<div class="empty"><strong>${S.regQ ? 'Nieko nerasta' : 'Registracijų nėra'}</strong>${S.regQ ? 'Pabandykite kitą el. paštą ar vardą.' : 'Kai kas nors užpildys formą svetainėje, registracija atsiras čia.'}</div>`;
  };
  v.querySelectorAll('[data-f]').forEach((b) => b.onclick = () => { S.regFilter = b.dataset.f; v.querySelectorAll('[data-f]').forEach((x) => x.setAttribute('aria-pressed', x === b)); load().catch(fail); });
  v.querySelector('#q').oninput = debounce((e) => { S.regQ = e.target.value; load().catch(fail); });
  await load();
}

async function viewReg(id) {
  const j = await api('reg_get', { id });
  const r = j.item;
  const v = shell('registracijos', { title: 'Registracija', back: '#/registracijos', right: `<button class="icon-btn" type="button" id="ed" aria-label="Redaguoti">${icon('edit')}</button>`,
    body: `<div class="head"><h2>${esc(r.full_name)}</h2><p>${regTag(r)} &nbsp;Gauta ${esc(niceDate(r.created_at))}, ${esc(r.created_at.slice(11, 16))}</p></div>
    <div class="row-actions">
      ${r.phone ? `<a class="btn ghost sm" href="${esc(telHref(r.phone))}">${icon('phone')}Skambinti</a>` : ''}
      <a class="btn ghost sm" href="mailto:${esc(r.email)}">${icon('mail')}Rašyti</a>
    </div>
    <button class="btn ${r.status === 'new' ? '' : 'ghost'} block" type="button" id="st">${r.status === 'new' ? icon('check') + 'Pažymėti „Susisiekta“' : 'Grąžinti į „Nesusisiekta“'}</button>
    <div style="height:8px"></div>
    ${r.member_id ? `<a class="btn gold block" href="#/nariai/${r.member_id}">Atidaryti nario kortelę</a>` : `<button class="btn gold block" type="button" id="cv">Paversti nariu</button>`}
    <h3 class="section-h">Duomenys</h3>
    <dl class="facts">
      ${fact('Tipas', r.type)}${fact('Grupė', r.group_name)}${fact('Treneris', r.trainer)}
      ${fact('El. paštas', r.email)}${fact('Telefonas', r.phone)}${fact('Amžius', r.age)}${fact('Žinutė', r.message)}
      ${r.contacted_at ? fact('Susisiekė', `${r.contacted_by || ''}, ${niceDate(r.contacted_at)}`) : ''}
      ${r.repeat_count > 0 ? fact('Registravosi', `${r.repeat_count + 1} kartus`) : ''}
      ${fact('Pastaba', r.note)}
    </dl>
    <h3 class="section-h">Istorija</h3>
    <div>${evList(j.events)}</div>
    <div style="margin:28px 0"><button class="btn danger block" type="button" id="del">Ištrinti registraciją</button></div>` });
  v.querySelector('#st').onclick = async () => {
    try { await api('reg_status', { id, status: r.status === 'new' ? 'contacted' : 'new' }); toast(r.status === 'new' ? 'Pažymėta: susisiekta' : 'Grąžinta į „Nesusisiekta“'); route(); } catch (e) { fail(e); }
  };
  const cv = v.querySelector('#cv');
  if (cv) cv.onclick = () => confirmSheet('Paversti nariu?', `Bus sukurta nario kortelė ${r.full_name} su šios registracijos duomenimis. Mokėjimą galėsite pažymėti kortelėje.`, 'Sukurti narį', async () => {
    try { const k = await api('reg_convert', { id }); toast('Narys sukurtas'); location.hash = '#/nariai/' + k.member_id; } catch (e) { fail(e); }
  }, false);
  v.querySelector('#del').onclick = () => confirmSheet('Ištrinti registraciją?', `${r.full_name} (${r.email}) registracija bus ištrinta visam laikui. Įrašas istorijoje liks.`, 'Ištrinti', async () => {
    try { await api('reg_delete', { id }); toast('Registracija ištrinta'); location.hash = '#/registracijos'; } catch (e) { fail(e); }
  });
  v.parentElement.parentElement.querySelector('#ed').onclick = () => editReg(r);
}
const fact = (k, val) => val ? `<div><dt>${esc(k)}</dt><dd>${esc(val)}</dd></div>` : '';

function editReg(r) {
  sheet('Redaguoti registraciją', `<form id="f" novalidate>
    <div class="field"><label for="r1">Vardas, pavardė</label><input id="r1" name="full_name" value="${esc(r.full_name)}" required></div>
    <div class="grid2">
      <div class="field"><label for="r2">Telefonas</label><input id="r2" name="phone" type="tel" value="${esc(r.phone)}"></div>
      <div class="field"><label for="r3">Amžius</label><input id="r3" name="age" value="${esc(r.age)}"></div>
    </div>
    <div class="field"><label for="r4">El. paštas</label><input id="r4" name="email" type="email" value="${esc(r.email)}"></div>
    <div class="field"><label for="r5">Tipas</label><select id="r5" name="type">${opts(['Grupinė treniruotė', 'Privati treniruotė', 'Vienkartinis apsilankymas'], r.type)}</select></div>
    <div class="field"><label for="r6">Grupė</label><select id="r6" name="group_name">${opts(S.groups, r.group_name)}</select></div>
    <div class="field"><label for="r7">Treneris</label><select id="r7" name="trainer">${opts(S.trainers, r.trainer)}</select></div>
    <div class="field"><label for="r8">Žinutė</label><textarea id="r8" name="message">${esc(r.message)}</textarea></div>
    <div class="field"><label for="r9">Pastaba (matys tik treneriai)</label><textarea id="r9" name="note">${esc(r.note)}</textarea></div>
    <p class="err" role="alert"></p>
    <button class="btn gold block" type="submit">Išsaugoti</button></form>`, (el, close) => {
    const f = el.querySelector('form');
    f.onsubmit = (e) => { e.preventDefault(); submitting(f, async () => { await api('reg_save', { id: r.id, ...formData(f) }); close(); toast('Pakeitimai išsaugoti'); route(); }); };
  });
}

// ---------- Nariai ----------
async function viewMembers() {
  const c = S.summary?.members || {};
  const fab = `<a class="fab" href="#/nariai/naujas" aria-label="Naujas narys">${icon('plus')}</a>`;
  const v = shell('nariai', { title: 'Nariai', fab, body: `
    <div class="stats" role="group" aria-label="Filtras pagal būseną">
      <button type="button" data-f="active" aria-pressed="${S.memFilter === 'active'}"><b style="color:var(--ok)">${c.active || 0}</b><span>Aktyvūs</span></button>
      <button type="button" data-f="expiring" aria-pressed="${S.memFilter === 'expiring'}"><b style="color:var(--warn)">${c.expiring || 0}</b><span>Baigiasi</span></button>
      <button type="button" data-f="debt" aria-pressed="${S.memFilter === 'debt'}"><b style="color:var(--bad)">${(c.debt || 0) + (c.none || 0)}</b><span>Nesumokėję</span></button>
    </div>
    ${searchBox('Ieškoti nario', S.memQ || '')}
    <div class="chips" role="group" aria-label="Rodyti"><button class="chip" type="button" data-f="all" aria-pressed="${S.memFilter === 'all'}">Visi <span class="n">${c.total || 0}</span></button><button class="chip" type="button" data-f="archived" aria-pressed="${S.memFilter === 'archived'}">Archyvas</button></div>
    <div id="list"><div class="loading">Kraunama…</div></div>` });
  const load = async () => {
    const j = await api('mem_list', { filter: S.memFilter, q: S.memQ || '' });
    v.querySelector('#list').innerHTML = j.items.length ? `<div class="list">${j.items.map((m) => `
      <a class="item" href="#/nariai/${m.id}">
        <div class="av">${esc(initials(m.full_name))}</div>
        <div class="body"><div class="name">${esc(m.full_name)}</div><div class="sub">${esc(m.status === 'none' ? 'Mokėjimų nėra' : (m.status === 'active' || m.status === 'expiring' ? 'Galioja iki ' : 'Baigėsi ') + m.valid_until)}</div><div class="sub">${esc(m.group_name || '')}</div></div>
        <div class="side">${m.archived ? '<span class="tag t-none">Archyve</span>' : memTag(m)}</div>
      </a>`).join('')}</div>`
      : `<div class="empty"><strong>${S.memQ ? 'Nieko nerasta' : 'Narių nėra'}</strong>${S.memQ ? 'Pabandykite kitą vardą ar el. paštą.' : 'Pridėkite narį mygtuku „+“ arba paverskite registraciją nariu.'}</div>`;
  };
  v.querySelectorAll('[data-f]').forEach((b) => b.onclick = () => {
    S.memFilter = S.memFilter === b.dataset.f && b.closest('.stats') ? 'all' : b.dataset.f;
    v.querySelectorAll('[data-f]').forEach((x) => x.setAttribute('aria-pressed', x.dataset.f === S.memFilter)); load().catch(fail);
  });
  v.querySelector('#q').oninput = debounce((e) => { S.memQ = e.target.value; load().catch(fail); });
  await load();
}

function memberForm(m = {}, isNew = false) {
  return `<div class="grid2">
      <div class="field"><label for="m1">Vardas</label><input id="m1" name="first_name" value="${esc(m.first_name)}" required autocomplete="off"></div>
      <div class="field"><label for="m2">Pavardė</label><input id="m2" name="last_name" value="${esc(m.last_name)}" autocomplete="off"></div>
    </div>
    <div class="field"><label for="m3">Telefonas</label><input id="m3" name="phone" type="tel" inputmode="tel" value="${esc(m.phone)}" placeholder="+370"></div>
    <div class="field"><label for="m4">El. paštas</label><input id="m4" name="email" type="email" inputmode="email" autocapitalize="none" value="${esc(m.email)}"></div>
    <div class="field"><label for="m5">Pradėjo sportuoti</label><input id="m5" name="started_at" type="date" value="${esc(m.started_at || (isNew ? todayStr() : ''))}"></div>
    <div class="field"><label for="m6">Grupė</label><select id="m6" name="group_name">${opts(S.groups, m.group_name)}</select></div>
    <div class="field"><label for="m7">Treneris</label><select id="m7" name="trainer">${opts(S.trainers, m.trainer)}</select></div>
    <div class="field"><label for="m8">Pastabos</label><textarea id="m8" name="note">${esc(m.note)}</textarea></div>`;
}

function viewNewMember() {
  const v = shell('nariai', { title: 'Naujas narys', back: '#/nariai', right: '<span style="width:44px"></span>', body: `<form id="f" novalidate style="padding-top:16px">
    ${memberForm({}, true)}
    <label class="switch"><span><b style="display:block">Sumokėjo už pirmą mėnesį</b><span class="hint" id="ph" style="color:var(--muted);font-size:14px"></span></span><input type="checkbox" id="fp" checked></label>
    <div id="fpbox" class="grid2">
      <div class="field"><label for="p1">Mokėjimo data</label><input id="p1" type="date" value="${todayStr()}"></div>
      <div class="field"><label for="p2">Suma, €</label><input id="p2" type="number" inputmode="decimal" min="0" step="0.01" value="${S.defaultAmount}"></div>
    </div>
    <p class="err" role="alert"></p>
    <button class="btn gold block" type="submit">Išsaugoti narį</button></form>` });
  const f = v.querySelector('form'), fp = v.querySelector('#fp'), p1 = v.querySelector('#p1');
  const upd = () => { v.querySelector('#fpbox').style.display = fp.checked ? '' : 'none';
    v.querySelector('#ph').textContent = fp.checked ? (p1.value ? `Narystė galios iki ${plusMonth(p1.value)}` : '') : 'Bus rodomas sąraše „Nesumokėję“'; };
  fp.onchange = upd; p1.oninput = upd; upd();
  f.onsubmit = (e) => { e.preventDefault(); submitting(f, async () => {
    const d = formData(f);
    if (fp.checked) d.first_payment = { paid_at: p1.value, amount: v.querySelector('#p2').value };
    const j = await api('mem_save', d);
    toast('Narys išsaugotas'); location.hash = '#/nariai/' + j.item.id;
  }); };
}

async function viewMember(id) {
  const j = await api('mem_get', { id });
  const m = j.item;
  const v = shell('nariai', { title: 'Narys', back: '#/nariai', right: `<button class="icon-btn" type="button" id="ed" aria-label="Redaguoti narį">${icon('edit')}</button>`, body: `
    <div class="head"><h2>${esc(m.full_name)}</h2><p>${m.started_at ? `Sportuoja nuo ${esc(niceDate(m.started_at))}` : ''}${m.archived ? ' · <b style="color:var(--bad)">Archyve</b>' : ''}</p></div>
    <div class="state s-${m.status}">
      <div><div class="k">${esc(m.status === 'active' ? 'Narystė aktyvi' : m.status === 'expiring' ? 'Baigiasi' : m.status === 'debt' ? 'Nesumokėta' : 'Nesumokėta')}</div><div class="v">${esc(daysText(m))}</div></div>
      <button class="btn gold sm" type="button" id="paid">${icon('check')}Sumokėta</button>
    </div>
    <div class="row-actions">
      ${m.phone ? `<a class="btn ghost sm" href="${esc(telHref(m.phone))}">${icon('phone')}${esc(m.phone)}</a>` : ''}
      ${m.email ? `<a class="btn ghost sm" href="mailto:${esc(m.email)}">${icon('mail')}Rašyti</a>` : ''}
    </div>
    <h3 class="section-h">Mokėjimai <button class="btn ghost sm" type="button" id="addp">${icon('plus')}Pridėti</button></h3>
    <div>${j.payments.length ? j.payments.map((p) => `
      <button class="pay ${+p.voided ? 'void' : ''}" type="button" data-p="${p.id}">
        <div style="flex:1;min-width:0"><div style="font-weight:600">${esc(p.paid_at)}${+p.voided ? ' · anuliuotas' : ''}</div>
          <div class="sub" style="font-size:13px;color:var(--muted)">Galioja iki ${esc(p.valid_until)} · ${esc(p.created_by || '')}${p.note ? ' · ' + esc(p.note) : ''}</div></div>
        <span class="amt">${esc(eur(p.amount))}</span>${icon('edit')}
      </button>`).join('') : '<div class="empty" style="padding:24px 8px">Mokėjimų dar nėra.</div>'}</div>
    <h3 class="section-h">Duomenys</h3>
    <dl class="facts">${fact('Grupė', m.group_name)}${fact('Treneris', m.trainer)}${fact('Telefonas', m.phone)}${fact('El. paštas', m.email)}${fact('Pradėjo', m.started_at)}${fact('Pastabos', m.note)}${fact('Sukurta', niceDate(m.created_at))}</dl>
    ${m.registration_id ? `<p><a href="#/registracijos/${m.registration_id}">Pradinė registracija</a></p>` : ''}
    <h3 class="section-h">Istorija</h3>
    <div>${evList(j.events)}</div>
    <div style="margin:28px 0"><button class="btn ${m.archived ? 'ghost' : 'danger'} block" type="button" id="arch">${m.archived ? 'Grąžinti iš archyvo' : 'Archyvuoti narį'}</button></div>` });
  v.querySelector('#paid').onclick = () => quickPay(m, route);
  v.querySelector('#addp').onclick = () => payForm(m);
  v.querySelectorAll('[data-p]').forEach((b) => b.onclick = () => payForm(m, j.payments.find((p) => p.id == b.dataset.p)));
  v.parentElement.parentElement.querySelector('#ed').onclick = () => sheet('Redaguoti narį', `<form novalidate>${memberForm(m)}<p class="err" role="alert"></p><button class="btn gold block" type="submit">Išsaugoti</button></form>`, (el, close) => {
    const f = el.querySelector('form');
    f.onsubmit = (e) => { e.preventDefault(); submitting(f, async () => { await api('mem_save', { id: m.id, ...formData(f) }); close(); toast('Pakeitimai išsaugoti'); route(); }); };
  });
  v.querySelector('#arch').onclick = () => m.archived
    ? api('mem_archive', { id: m.id, archived: 0 }).then(() => { toast('Narys grąžintas'); route(); }, fail)
    : confirmSheet('Archyvuoti narį?', `${m.full_name} nebebus rodomas sąrašuose ir skolose. Duomenys ir mokėjimai išliks.`, 'Archyvuoti', async () => {
      try { await api('mem_archive', { id: m.id, archived: 1 }); toast('Narys archyvuotas'); route(); } catch (e) { fail(e); }
    });
}

// Vienu paspaudimu: sumokėta šiandien, numatyta suma
async function quickPay(m, after) {
  try {
    const j = await api('pay_add', { member_id: m.id, paid_at: todayStr(), amount: S.defaultAmount });
    const p = j.payments.reduce((a, b) => (+b.id > +a.id ? b : a));
    toast(`${m.full_name}: sumokėta, galioja iki ${p.valid_until}`, { undo: async () => {
      try { await api('pay_void', { id: p.id, voided: 1 }); toast('Mokėjimas atšauktas'); after && after(); } catch (e) { fail(e); }
    } });
    after && after();
  } catch (e) { fail(e); }
}

function payForm(m, p) {
  const isNew = !p;
  sheet(isNew ? 'Naujas mokėjimas' : 'Koreguoti mokėjimą', `<form novalidate>
    <p style="margin:-6px 0 16px;color:var(--muted)">${esc(m.full_name)}</p>
    <div class="grid2">
      <div class="field"><label for="p1">Mokėjimo data</label><input id="p1" name="paid_at" type="date" value="${esc(p ? p.paid_at : todayStr())}" required></div>
      <div class="field"><label for="p2">Suma, €</label><input id="p2" name="amount" type="number" inputmode="decimal" min="0" step="0.01" value="${esc(p ? p.amount : S.defaultAmount)}"></div>
    </div>
    <div class="chips" role="group" aria-label="Greitos sumos"><button class="chip" type="button" data-amt="${S.defaultAmount}">Mėnuo ${S.defaultAmount} €</button><button class="chip" type="button" data-amt="${S.singleAmount}">Vienkartinis ${S.singleAmount} €</button></div>
    <div class="field"><label for="p3">Galioja iki</label><input id="p3" name="valid_until" type="date" value="${esc(p ? p.valid_until : plusMonth(todayStr()))}">
      <span class="hint">Paprastai: mokėjimo data + 1 kalendorinis mėnuo. Galite pakeisti ranka.</span></div>
    <div class="field"><label for="p4">Pastaba</label><input id="p4" name="note" value="${esc(p ? p.note : '')}" placeholder="Pvz. grynais, pavedimu"></div>
    <p class="err" role="alert"></p>
    <button class="btn gold block" type="submit">${isNew ? 'Pažymėti sumokėta' : 'Išsaugoti pakeitimus'}</button>
    ${isNew ? '' : `<div style="height:10px"></div><button class="btn ${+p.voided ? 'ghost' : 'danger'} block" type="button" id="vd">${+p.voided ? 'Atkurti mokėjimą' : 'Anuliuoti mokėjimą'}</button>`}
  </form>`, (el, close) => {
    const f = el.querySelector('form'), p1 = el.querySelector('#p1'), p3 = el.querySelector('#p3');
    let untilTouched = !isNew;
    p3.oninput = () => { untilTouched = true; };
    p1.oninput = () => { if (!untilTouched && p1.value) p3.value = plusMonth(p1.value); };
    el.querySelectorAll('[data-amt]').forEach((b) => b.onclick = () => { el.querySelector('#p2').value = b.dataset.amt; });
    f.onsubmit = (e) => { e.preventDefault(); submitting(f, async () => {
      const d = formData(f);
      if (isNew) await api('pay_add', { member_id: m.id, ...d }); else await api('pay_save', { id: p.id, ...d });
      close(); toast(isNew ? `Sumokėta, galioja iki ${d.valid_until}` : 'Mokėjimas pakoreguotas'); route();
    }); };
    const vd = el.querySelector('#vd');
    if (vd) vd.onclick = async () => { try { await api('pay_void', { id: p.id, voided: +p.voided ? 0 : 1 }); close(); toast(+p.voided ? 'Mokėjimas atkurtas' : 'Mokėjimas anuliuotas'); route(); } catch (e) { fail(e); } };
  });
}

// ---------- Mokėjimai ----------
async function viewPayments() {
  const j = await api('due_list');
  const now = new Date();
  const v = shell('mokejimai', { title: 'Mokėjimai', body: `
    <div class="hero-num"><b>${esc(eur(j.month_total))}</b><span>Surinkta per ${esc(MONTHS[now.getMonth()].replace('.', ''))} mėn.<br>pažymėti mokėjimai</span></div>
    <h3 class="section-h">Laukia mokėjimo <small>${j.items.length}</small></h3>
    ${j.items.length ? `<div class="list">${j.items.map((m) => `
      <div class="item">
        <a href="#/nariai/${m.id}" class="body" style="text-decoration:none;color:inherit;min-height:44px">
          <div class="name">${esc(m.full_name)}</div>
          <div class="sub" style="color:${m.status === 'expiring' ? 'var(--warn)' : 'var(--bad)'}">${esc(daysText(m))}</div>
        </a>
        <button class="btn gold sm" type="button" data-pay="${m.id}">Sumokėta</button>
      </div>`).join('')}</div>`
      : '<div class="empty"><strong>Visi susimokėję</strong>Nėra narių, kurių narystė baigėsi ar greitai baigsis.</div>'}
    <p class="hint" style="color:var(--muted);font-size:14px;margin:12px 4px">„Sumokėta“ pažymi ${esc(S.defaultAmount)} € mokėjimą šiandien. Narystė galios 1 kalendorinį mėnesį. Kitą sumą ar datą įveskite nario kortelėje.</p>
    <h3 class="section-h">Paskutiniai mokėjimai</h3>
    ${j.recent.length ? `<div class="list">${j.recent.map((p) => `
      <a class="item" href="#/nariai/${p.member_id}" style="min-height:60px"><div class="body"><div class="name" style="font-size:16px">${esc(p.member_name)}</div><div class="sub">${esc(p.paid_at)} · iki ${esc(p.valid_until)} · ${esc(p.created_by || '')}</div></div>
        <div class="side"><span style="font-family:var(--cond);font-weight:700;font-size:20px">${esc(eur(p.amount))}</span></div></a>`).join('')}</div>`
      : '<div class="empty">Mokėjimų dar nėra.</div>'}` });
  v.querySelectorAll('[data-pay]').forEach((b) => b.onclick = () => {
    b.disabled = true; quickPay(j.items.find((m) => m.id == b.dataset.pay), route);
  });
}

// ---------- Istorija ----------
function evDetails(e) {
  if (!e.details) return '';
  let d; try { d = JSON.parse(e.details); } catch (x) { return ''; }
  const rows = Object.entries(d).filter(([k, v]) => Array.isArray(v) && v.length === 2);
  if (!rows.length) return '';
  return `<details><summary>Kas pakeista</summary><table>${rows.map(([k, [a, b]]) =>
    `<tr><td>${esc(k)}</td><td><del>${esc(a || '—')}</del> → <ins>${esc(b || '—')}</ins></td></tr>`).join('')}</table></details>`;
}
function evLink(e) {
  if (e.entity === 'member' && e.entity_id) return `#/nariai/${e.entity_id}`;
  if (e.entity === 'registration' && e.entity_id && e.action !== 'registration.deleted') return `#/registracijos/${e.entity_id}`;
  return '';
}
function evList(items, withDays = false) {
  if (!items.length) return '<div class="empty" style="padding:24px 8px">Įvykių nėra.</div>';
  let last = '';
  return items.map((e) => {
    const day = e.at.slice(0, 10);
    const h = withDays && day !== last ? `<div class="day">${esc(day === todayStr() ? 'Šiandien' : niceDate(day))}</div>` : '';
    last = day;
    const link = withDays ? evLink(e) : '';
    return `${h}<div class="ev"><div class="meta"><span>${esc(e.at.slice(withDays ? 11 : 0, 16))}</span><span class="who">${esc(e.actor)}</span></div>
      <div>${link ? `<a href="${link}" style="color:var(--text)">${esc(e.summary)}</a>` : esc(e.summary)}</div>${evDetails(e)}</div>`;
  }).join('');
}

async function viewHistory() {
  const v = shell('istorija', { title: 'Istorija', body: `${searchBox('Ieškoti įvykių', S.evQ || '')}
    <div class="chips" role="group" aria-label="Įvykių tipas">${[['all', 'Visi'], ['registration', 'Registracijos'], ['member', 'Nariai'], ['payment', 'Mokėjimai'], ['auth', 'Prisijungimai']]
      .map(([k, l]) => `<button class="chip" type="button" data-f="${k}" aria-pressed="${S.evType === k}">${l}</button>`).join('')}</div>
    <div id="list"><div class="loading">Kraunama…</div></div><div class="more" id="more"></div>` });
  let items = [];
  const load = async (append = false) => {
    const j = await api('events', { type: S.evType, q: S.evQ || '', before: append && items.length ? items[items.length - 1].id : 0 });
    items = append ? items.concat(j.items) : j.items;
    v.querySelector('#list').innerHTML = evList(items, true);
    v.querySelector('#more').innerHTML = j.items.length === 60 ? '<button class="btn ghost block" type="button">Rodyti senesnius</button>' : '';
    const mb = v.querySelector('#more button'); if (mb) mb.onclick = () => load(true).catch(fail);
  };
  v.querySelectorAll('[data-f]').forEach((b) => b.onclick = () => { S.evType = b.dataset.f; v.querySelectorAll('[data-f]').forEach((x) => x.setAttribute('aria-pressed', x === b)); load().catch(fail); });
  v.querySelector('#q').oninput = debounce((e) => { S.evQ = e.target.value; load().catch(fail); });
  await load();
}

// ---------- Paleidimas ----------
(async () => {
  $app.innerHTML = '<div class="loading">Kraunama…</div>';
  try {
    const r = await fetch('api.php?a=me', { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: '{}' });
    const j = await r.json();
    if (r.ok && j.ok) boot(j); else renderLogin();
  } catch (e) { renderLogin(); }
})();

if ('serviceWorker' in navigator) window.addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
})();
