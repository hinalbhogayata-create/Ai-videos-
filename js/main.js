// ---- Configure your WhatsApp number here (country code, no +) ----
const WHATSAPP_NUMBER = '447741922710';
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

$('#year') && ($('#year').textContent = new Date().getFullYear());

// ---------- Mobile menu ----------
const menuBtn = $('#menuBtn'), navLinks = $('#navLinks');
const setMenu = open => {
  if (!navLinks || !menuBtn) return;
  navLinks.classList.toggle('open', open);
  document.body.classList.toggle('menu-open', open);
  menuBtn.textContent = open ? '✕' : '☰';
  menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  menuBtn.setAttribute('aria-expanded', open);
};
menuBtn?.addEventListener('click', e => { e.stopPropagation(); setMenu(!navLinks.classList.contains('open')); });
// close when tapping anywhere outside the menu, choosing a link, scrolling, or pressing Esc
const closeOutside = e => { if (navLinks?.classList.contains('open') && !navLinks.contains(e.target) && !menuBtn.contains(e.target)) setMenu(false); };
document.addEventListener('click', closeOutside);
document.addEventListener('touchstart', closeOutside, { passive: true });
navLinks?.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
let menuScrollY = 0;
window.addEventListener('scroll', () => {
  if (!navLinks?.classList.contains('open')) { menuScrollY = scrollY; return; }
  if (Math.abs(scrollY - menuScrollY) > 60) setMenu(false);
}, { passive: true });
document.addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });
$$('#navLinks a').forEach(a => a.addEventListener('click', () => navLinks.classList.remove('open')));

// ---------- Language toggle (English <-> Hindi) ----------
const langBtn = $('#langToggle');
let lang = localStorage.getItem('lang') || 'en';
function applyLang() {
  $$('[data-en]').forEach(el => { el.innerHTML = el.dataset[lang]; });
  document.documentElement.lang = lang === 'en' ? 'en-GB' : 'hi';
  if (langBtn) langBtn.textContent = lang === 'en' ? 'हिंदी' : 'English';
}
langBtn?.addEventListener('click', () => {
  lang = lang === 'en' ? 'hi' : 'en';
  localStorage.setItem('lang', lang);
  applyLang();
});
if (lang !== 'en') applyLang();

// ---------- Ritual filters (Pujas page) ----------
function setFilter(f) {
  $$('.chip').forEach(c => c.classList.toggle('active', c.dataset.filter === f));
  $$('#serviceGrid .card').forEach(card => card.classList.toggle('hide', f !== 'all' && card.dataset.cat !== f));
}
$('#filters')?.addEventListener('click', e => {
  const btn = e.target.closest('.chip');
  if (btn) setFilter(btn.dataset.filter);
});
const params = new URLSearchParams(location.search);
if (params.get('cat') && $('#filters')) setFilter(params.get('cat'));

// ---------- Wedding timeline accordion ----------
$$('#timeline li').forEach(li => li.querySelector('button').addEventListener('click', () => li.classList.toggle('open')));
$('#timeline li')?.classList.add('open');

// ---------- Booking form (Contact page) ----------
const sel = $('#ceremonySelect');
if (sel && params.get('pkg')) { const v = params.get('pkg'); if (![...sel.options].some(o => o.value === v || o.text === v)) sel.add(new Option(v, v), 1); sel.value = v; }
$('#bookForm')?.addEventListener('submit', e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(e.target));
  const msg =
    `🙏 Namaste! I would like to book a ceremony.\n\n` +
    `Name: ${d.name}\nPhone: ${d.phone}\nCeremony: ${d.ceremony}\n` +
    `Date: ${d.date || 'Not decided'}\nLanguage: ${d.language}\n` +
    `Destination/Venue: ${d.city || '-'}\nGuests: ${d.guests || '-'}\nMessage: ${d.message || '-'}`;
  window.open(`https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(msg)}`, '_blank');
});

// ---------- Gallery lightbox ----------
const lb = $('#lightbox');
if (lb) {
  $$('.g-item img').forEach(img => img.addEventListener('click', () => {
    lb.querySelector('img').src = img.src;
    lb.querySelector('img').alt = img.alt;
    lb.querySelector('p').textContent = img.alt;
    lb.classList.add('open');
  }));
  lb.addEventListener('click', () => lb.classList.remove('open'));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') lb.classList.remove('open'); });
}

// =====================================================================
// Animations
// =====================================================================
// Scroll reveal: each group of elements gets an animation style and a staggered delay
const groups = [
  ['.section-head, .wb-title', 'up'],
  ['.card, .svc, .region, .step, .vow, .pkg, .wf, .pillars div, .journey li, details, .trust-bar div, .ac-card, .film, .puja-setups figure', 'up'],
  ['.sanskara-grid div, .ac-strip img, .socials a', 'zoom'],
  ['.ex-tile', 'rise'],
  ['.g-item, .rath-photos figure', 'wipe'],
  ['.meaning-word, .dest-photo, .acharya-photo, .book-info, .rath-text', 'left'],
  ['.dest-split > div:last-child, .meaning-grid > div:last-child, .book-form, .rath-photos', 'right'],
  ['.review-box, .cta-inner, .wedding-intro > div', 'fade'],
];
const io = 'IntersectionObserver' in window ? new IntersectionObserver(entries => {
  entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('show'); io.unobserve(en.target); } });
}, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }) : null;

if (!reduceMotion && io) {
  groups.forEach(([selector, anim]) => {
    $$(selector).forEach(el => {
      if (el.classList.contains('reveal')) return;
      el.classList.add('reveal');
      el.dataset.anim = anim;
      // stagger siblings of the same kind
      const sibs = [...el.parentElement.children].filter(c => c.classList.contains('reveal'));
      el.style.setProperty('--delay', `${(sibs.indexOf(el) % 6) * 90}ms`);
      io.observe(el);
    });
  });
}

// Header shrink + scroll progress bar + parallax
const header = $('.header'), progress = $('#progress');
const parallax = $$('[data-parallax]');
let ticking = false;
function onScroll() {
  const y = window.scrollY;
  header?.classList.toggle('scrolled', y > 40);
  if (progress) {
    const h = document.documentElement.scrollHeight - innerHeight;
    progress.style.transform = `scaleX(${h > 0 ? y / h : 0})`;
  }
  if (!reduceMotion) parallax.forEach(el => { el.style.transform = `translate3d(0, ${y * parseFloat(el.dataset.parallax)}px, 0) scale(1.15)`; });
  ticking = false;
}
addEventListener('scroll', () => { if (!ticking) { requestAnimationFrame(onScroll); ticking = true; } }, { passive: true });
onScroll();

// Page entrance
requestAnimationFrame(() => document.body.classList.add('loaded'));


// ---------- Brand watermark on every ritual photo & video ----------
const BRAND_SRC = 'images/niyati-brand.webp';
$$('.g-item, .svc, .film, .puja-setups figure, .wed-photo, .dest-photo, .arch-frame, .ex-tile, .meaning-photo-wrap, .jharokha, .h2-float, .lightbox figure, .ob-circle, .nc-photo, .ac-strip')
  .forEach(el => {
    if ([...el.children].some(c => c.classList.contains('brand-mark'))) return;
    const m = document.createElement('img');
    m.src = BRAND_SRC; m.alt = ''; m.className = 'brand-mark'; m.setAttribute('aria-hidden', 'true');
    el.appendChild(m);
  });

// Banner logo: centred above the page title (does not cover text)
$$('.page-hero .ph-inner').forEach(inner => {
  const m = document.createElement('img');
  m.src = BRAND_SRC; m.alt = 'Niyati'; m.className = 'ph-brand';
  inner.prepend(m);
});

// ---------- Back-to-top button ----------
const toTop = document.createElement('button');
toTop.className = 'to-top';
toTop.setAttribute('aria-label', 'Back to top');
toTop.innerHTML = '<svg viewBox="0 0 36 36" aria-hidden="true"><circle class="tt-track" cx="18" cy="18" r="16"/><circle class="tt-ring" cx="18" cy="18" r="16"/></svg><span>↑</span>';
document.body.appendChild(toTop);
const ring = toTop.querySelector('.tt-ring');
const C = 2 * Math.PI * 16;
ring.style.strokeDasharray = C;
function updateTop() {
  const h = document.documentElement.scrollHeight - innerHeight;
  const p = h > 0 ? scrollY / h : 0;
  toTop.classList.toggle('show', scrollY > 500);
  ring.style.strokeDashoffset = C * (1 - p);
}
addEventListener('scroll', updateTop, { passive: true });
updateTop();
toTop.addEventListener('click', () => scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' }));


// ---------- Home hero: rotate faint ritual scenes ----------
(function () {
  const list = $$('.scene-stage .scene'), cap = $('.scene-cap');
  if (list.length < 2) return;
  let i = 0;
  setInterval(() => {
    list[i].classList.remove('on');
    i = (i + 1) % list.length;
    list[i].classList.add('on');
    if (cap) { cap.classList.add('fade'); setTimeout(() => { cap.textContent = list[i].dataset.cap; cap.classList.remove('fade'); }, 800); }
  }, reduceMotion ? 9000 : 6500);
})();




// ---------- Home hero: round puja photo frame (auto-changing) ----------
(function () {
  const imgs = $$('.rp-frame img'), cap = $('.rp-cap');
  if (imgs.length < 2) return;
  let i = 0;
  setInterval(() => {
    imgs[i].classList.remove('on');
    i = (i + 1) % imgs.length;
    imgs[i].classList.add('on');
    if (cap) { cap.classList.add('fade'); setTimeout(() => { cap.textContent = imgs[i].dataset.cap; cap.classList.remove('fade'); }, 450); }
  }, 3500);
})();


// ---------- 3D tilt with light spot (mouse devices only) ----------
if (!reduceMotion && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
  $$('.svc, .card, .ex-tile, .ac-card, .region, .pkg, .step').forEach(el => {
    el.classList.add('tilt');
    el.addEventListener('mousemove', e => {
      const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      el.style.setProperty('--ry', `${(x - .5) * 8}deg`); el.style.setProperty('--rx', `${(.5 - y) * 8}deg`);
      el.style.setProperty('--mx', `${x * 100}%`); el.style.setProperty('--my', `${y * 100}%`);
      el.classList.add('tilting');
    });
    el.addEventListener('mouseleave', () => el.classList.remove('tilting'));
  });
}


// ---------- Gallery category filter (?g=ganesh opens a category directly) ----------
(function () {
  const bar = $('#galFilters'); if (!bar) return;
  const items = $$('#galleryGrid .g-item');
  function show(g) {
    $$('#galFilters .chip').forEach(c => c.classList.toggle('active', c.dataset.g === g));
    items.forEach(it => { it.style.display = (g === 'all' || it.dataset.cat === g) ? '' : 'none'; });
  }
  bar.addEventListener('click', e => { const c = e.target.closest('.chip'); if (c) show(c.dataset.g); });
  const g = new URLSearchParams(location.search).get('g'); if (g) show(g);
})();


// ---------- Puja explorer (Pujas page) — names only, request via WhatsApp ----------
(function () {
  const grid = $('#pexGrid'), CATS = window.PUJA_CATS;
  if (!grid || !CATS) return;
  const sheet = $('#sheet'), body = $('#sheetBody'), title = $('#sheetTitle'), back = $('#sheetBack');
  const esc = (t) => String(t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const slug = (t) => t.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

  grid.innerHTML = CATS.map((c) => `<button class="pex-tile" data-c="${c.id}">
      <span class="cnt">${c.items.length}</span><span class="big-ic">${c.ic}</span>
      <span class="in-t"><b>${c.hi}</b><small>${c.en}</small></span></button>`).join('');
  const tiles = $$('.pex-tile', grid);
  const tio = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { tiles.forEach((t, i) => setTimeout(() => t.classList.add('in'), i * 110)); tio.disconnect(); }
  }), { threshold: 0.15 });
  tio.observe(grid);

  // shared request form (used in the sheet and on the page)
  const opts = (sel) => CATS.map((c) => `<optgroup label="${c.ic} ${c.hi} · ${c.en}">${c.items.map((it) =>
    `<option value="${esc(it.en)} (${esc(it.hi)})"${sel === it ? ' selected' : ''}>${it.hi} · ${it.en}</option>`).join('')}</optgroup>`).join('');
  const formHtml = (sel) => `
    <label>पूजा · Puja<select name="puja" required><option value="">— चुनें · Select —</option>${opts(sel)}</select></label>
    <div class="row"><label>नाम · Name<input name="name" required /></label><label>फ़ोन · Phone<input name="phone" type="tel" required /></label></div>
    <div class="row"><label>तिथि · Date<input name="date" type="date" /></label><label>शहर / स्थान · City<input name="city" /></label></div>
    <label>संदेश · Message <small>(वैकल्पिक)</small><textarea name="msg" rows="2"></textarea></label>
    <button class="btn btn-wa" type="submit">💬 WhatsApp पर अनुरोध भेजें · Send request</button>`;
  function wire(form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const d = Object.fromEntries(new FormData(form));
      const text = `🙏 Namaste! Puja request:\n\nPuja: ${d.puja}\nName: ${d.name}\nPhone: ${d.phone}\nDate: ${d.date || 'Not decided'}\nCity: ${d.city || '-'}` + (d.msg ? `\nMessage: ${d.msg}` : '');
      window.open(`https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(text)}`, '_blank');
    });
  }
  const page = $('#reqForm');
  if (page) { page.innerHTML = formHtml(null); wire(page); }

  let curCat = null;
  function open() { sheet.hidden = false; document.body.classList.add('sheet-open'); }
  function close() { sheet.hidden = true; document.body.classList.remove('sheet-open'); if (location.hash.startsWith('#p=')) history.replaceState(null, '', location.pathname + location.search); }
  function showCat(c, push) {
    curCat = c; open(); back.hidden = true;
    title.innerHTML = `${c.ic} ${c.hi} <small style="font-family:var(--f-serif);color:#f3e3d0">· ${c.en}</small>`;
    body.innerHTML = `<div class="plist view-anim">${c.items.map((it, i) =>
      `<button class="pitem" data-i="${i}" style="animation-delay:${i * 40}ms"><span><b>${it.hi}</b><span>${it.en}</span></span><span class="go">›</span></button>`).join('')}</div>`;
    $$('.pitem', body).forEach((b) => b.addEventListener('click', () => showItem(c, c.items[+b.dataset.i], true)));
    if (push) history.replaceState(null, '', `#p=${c.id}`);
  }
  function showItem(c, it, push) {
    open(); back.hidden = false; curCat = c;
    title.textContent = `${c.ic} ${it.hi}`;
    const extra = it.link ? `<a class="btn btn-outline-dark pd-link" href="${it.link}">${it.link.startsWith('kundli') ? '🪐 Open Kundli' : '💍 Wedding details'}</a>` : '';
    body.innerHTML = `<div class="view-anim">
      <h4 class="pd-name">${it.hi}</h4><p class="pd-en">${it.en}</p>
      <p class="pd-desc">${esc(it.d)}</p>${it.t && it.t !== '—' ? `<span class="pd-dur">⏱ ${esc(it.t)}</span>` : ''}${extra}
      <form class="book-form req-form sheet-form">${formHtml(it)}</form></div>`;
    wire($('.sheet-form', body));
    body.scrollTop = 0;
    if (push) history.replaceState(null, '', `#p=${c.id}/${slug(it.en)}`);
  }
  tiles.forEach((t) => t.addEventListener('click', () => showCat(CATS.find((c) => c.id === t.dataset.c), true)));
  back.addEventListener('click', () => curCat && showCat(curCat, true));
  $$('[data-close]', sheet).forEach((b) => b.addEventListener('click', close));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !sheet.hidden) close(); });

  const CATMAP = { puja: 'deva', home: 'home', shanti: 'havan', life: 'sanskar' };
  const h = location.hash.match(/^#p=([a-z]+)(?:\/([a-z0-9-]+))?/);
  const qc = new URLSearchParams(location.search).get('cat');
  const startCat = h ? h[1] : (qc && CATMAP[qc]);
  if (startCat) {
    const c = CATS.find((x) => x.id === startCat);
    if (c) { const it = h && h[2] && c.items.find((x) => slug(x.en) === h[2]); setTimeout(() => (it ? showItem(c, it) : showCat(c)), 350); }
  }
})();

// ---------- Autoplay fallback (iOS Low Power Mode blocks autoplay) ----------
(function () {
  const vids = $$('video[autoplay]');
  if (!vids.length) return;
  const tryPlay = () => vids.forEach(v => { v.muted = true; v.setAttribute('playsinline', ''); const p = v.play(); if (p && p.catch) p.catch(() => {}); });
  tryPlay();
  ['touchstart', 'scroll', 'click'].forEach(ev => addEventListener(ev, tryPlay, { once: true, passive: true }));
})();

// ---------- Weddings page: sticky section tabs ----------
(() => {
  const nav = document.getElementById('stabs'); if (!nav) return;
  const hdr = document.querySelector('.header');
  const links = [...nav.querySelectorAll('a[href^="#"]')];
  const secs = links.map(a => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  const place = () => {
    const h = hdr ? hdr.offsetHeight : 0;
    if (nav.style.top !== h + 'px') nav.style.top = h + 'px';
    const pad = (Math.max(h, 66) + nav.offsetHeight + 8) + 'px';
    if (document.documentElement.style.scrollPaddingTop !== pad) document.documentElement.style.scrollPaddingTop = pad;
  };
  place(); addEventListener('resize', place);
  if (hdr) new MutationObserver(place).observe(hdr, { attributes: true, attributeFilter: ['class'] });
  const mark = () => {
    const y = (hdr ? hdr.offsetHeight : 0) + nav.offsetHeight + 40;
    let cur = secs[0];
    secs.forEach(s => { if (s.getBoundingClientRect().top <= y) cur = s; });
    links.forEach(a => {
      const on = a.getAttribute('href') === '#' + cur.id;
      if (on && !a.classList.contains('on')) nav.scrollTo({ left: a.offsetLeft - (nav.clientWidth - a.offsetWidth) / 2, behavior: 'smooth' });
      a.classList.toggle('on', on);
    });
  };
  mark(); addEventListener('scroll', mark, { passive: true });
})();

// ---------- Home: today's panchang + upcoming muhurats (calculated in the browser, loaded on demand) ----------
(() => {
  const box = document.getElementById('panchang'); if (!box) return;
  const load = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
  const run = async () => {
    try { await load('namkaran/lib/astro.js'); await load('namkaran/lib/muhurta.js'); } catch (e) { box.hidden = true; return; }
    const A = window.Astro, M = window.Muhurta, NK = 360 / 27, loc = { lat: 51.5074, lon: -0.1278, zone: 'Europe/London' };
    const NAK = ['Ashwini','Bharani','Krittika','Rohini','Mrigashira','Ardra','Punarvasu','Pushya','Ashlesha','Magha','Purva Phalguni','Uttara Phalguni','Hasta','Chitra','Swati','Vishakha','Anuradha','Jyeshtha','Mula','Purva Ashadha','Uttara Ashadha','Shravana','Dhanishta','Shatabhisha','Purva Bhadrapada','Uttara Bhadrapada','Revati'];
    const TI = ['Pratipada','Dwitiya','Tritiya','Chaturthi','Panchami','Shashthi','Saptami','Ashtami','Navami','Dashami','Ekadashi','Dwadashi','Trayodashi','Chaturdashi','Purnima'];
    const MASA = ['Chaitra','Vaishakha','Jyeshtha','Ashadha','Shravana','Bhadrapada','Ashwin','Kartik','Margashirsha','Pausha','Magha','Phalguna'];
    const MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'], WD = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
    const tm = jd => new Date((jd - 2440587.5) * 864e5).toLocaleTimeString('en-GB', { timeZone: loc.zone, hour: '2-digit', minute: '2-digit' });
    const now = new Date(), [y, m, d] = now.toLocaleDateString('en-CA', { timeZone: loc.zone }).split('-').map(Number);
    const di = M.dayInfo(y, m, d, loc, 30);
    const s = A.siderealPositionsAt(now.getTime() / 864e5 + 2440587.5);
    const e = ((s.Moon - s.Sun) % 360 + 360) % 360, t = Math.floor(e / 12);
    const lm = M.lunarMonth(di.rise), purn = t >= 15 ? (lm.idx + 1) % 12 : lm.idx;
    document.getElementById('psDate').textContent = now.toLocaleDateString('en-GB', { timeZone: loc.zone, weekday: 'long', day: 'numeric', month: 'long' }) + ' · London';
    document.getElementById('psCells').innerHTML = [
      ['Tithi', t === 29 ? 'Amavasya' : (t < 15 ? 'Shukla ' : 'Krishna ') + TI[t % 15]],
      ['Nakshatra', NAK[Math.floor(s.Moon / NK)]],
      ['Hindu month', MASA[purn] + (lm.adhika ? ' (Adhik)' : '')],
      ['Sunrise · Sunset', tm(di.rise) + ' · ' + tm(di.set)],
      ['Rahu Kaal', tm(di.rahu[0]) + ' – ' + tm(di.rahu[1])],
    ].map(([k, v]) => `<div><small>${k}</small><b>${v}</b></div>`).join('');
    const types = [['grihapravesh', '🏠', 'Griha Pravesh'], ['vivah', '💍', 'Vivah · Wedding'], ['vyapar', '🏪', 'New business']];
    const found = Object.fromEntries(types.map(([id]) => [id, []]));
    for (let k = 0; k < 240; k++) {
      const dt = new Date(Date.UTC(y, m - 1, d + k)), Y = dt.getUTCFullYear(), Mo = dt.getUTCMonth() + 1, D = dt.getUTCDate();
      const info = M.dayInfo(Y, Mo, D, loc, 10);
      for (const [id] of types) if (found[id].length < 3) { const r = M.evalDay(M.byId[id], info); if (r) found[id].push({ Y, Mo, D, wd: info.wd, w: r.wins[0] }); }
      if (types.every(([id]) => found[id].length >= 3)) break;
      if (k % 4 === 3) await new Promise(r => setTimeout(r, 0));
    }
    document.getElementById('muGrid').innerHTML = types.map(([id, ic, name]) => `<div class="mu-c"><h4><span>${ic}</span>${name}</h4><ul>${found[id].map(x =>
      `<li><span class="dt"><b>${x.D}</b><small>${MON[x.Mo - 1]}</small></span><span>${WD[x.wd]}, ${x.D} ${MON[x.Mo - 1]} ${x.Y}<small>${tm(x.w.start)} – ${tm(x.w.end)}${tm(x.w.end) < tm(x.w.start) ? ' (night)' : ''} · ${NAK[x.w.nk]}</small></span></li>`).join('') || '<li>Please ask an Acharya</li>'}</ul></div>`).join('');
  };
  const io = new IntersectionObserver(es => { if (es.some(x => x.isIntersecting)) { io.disconnect(); run(); } }, { rootMargin: '600px' });
  io.observe(box);
})();

// ---------- Small spinning rangoli flowers in the light sections ----------
(() => {
  const sel = '#services, #destination, #how, #request, #sanskaras, #acharyas, #community, .theme-contact #reviews, #faq, .panchang-sec';
  document.querySelectorAll(sel).forEach((s, i) => {
    ['rg-a', 'rg-b', i % 2 ? '' : 'rg-c'].filter(Boolean).forEach(c => {
      const im = document.createElement('img'); im.src = 'images/rangoli-soft.svg'; im.alt = ''; im.className = 'rg ' + c;
      im.setAttribute('aria-hidden', 'true'); im.loading = 'lazy'; s.prepend(im);
    });
  });
})();
