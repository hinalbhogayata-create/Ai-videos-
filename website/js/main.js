// ---- Configure your WhatsApp number here (country code, no +) ----
const WHATSAPP_NUMBER = '447741922710';
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

$('#year') && ($('#year').textContent = new Date().getFullYear());

// ---------- Mobile menu ----------
const menuBtn = $('#menuBtn'), navLinks = $('#navLinks');
menuBtn?.addEventListener('click', () => navLinks.classList.toggle('open'));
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
if (sel && params.get('pkg')) sel.value = params.get('pkg');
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
$$('.g-item, .svc, .film, .puja-setups figure, .wed-photo, .dest-photo, .arch-frame, .ex-tile, .meaning-photo-wrap, .jharokha, .h2-float, .lightbox figure')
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


// ---------- Home hero: mosaic of small real puja photos ----------
(function () {
  const stage = $('.scene-stage.mosaic');
  if (!stage) return;
  const tiles = stage.dataset.tiles.split(',').map(n => `images/hero/t-${n}.jpg`);
  const grid = stage.querySelector('.mosaic-grid');
  function build() {
    const w = stage.clientWidth, h = stage.clientHeight;
    const cell = w < 600 ? 92 : 140;
    const cols = Math.ceil((w + 60) / (cell + 10)) + 1, rows = Math.ceil((h + 60) / (cell + 10)) + 1;
    grid.style.setProperty('--cols', cols); grid.style.setProperty('--cell', cell + 'px');
    grid.innerHTML = '';
    const order = [...tiles].sort(() => Math.random() - .5);
    for (let k = 0; k < cols * rows; k++) {
      const c = document.createElement('div'); c.className = 'm-cell';
      const a = document.createElement('i'); a.className = 'on';
      a.style.backgroundImage = `url(${order[k % order.length]})`;
      c.append(a, document.createElement('i'));
      grid.appendChild(c);
    }
  }
  build();
  let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(build, 300); });
  if (reduceMotion) return;
  let n = 0;
  setInterval(() => {
    const cells = grid.children; if (!cells.length) return;
    const c = cells[Math.floor(Math.random() * cells.length)];
    const [a, b] = c.querySelectorAll('i');
    const cur = a.classList.contains('on') ? a : b, nxt = cur === a ? b : a;
    nxt.style.backgroundImage = `url(${tiles[n++ % tiles.length]})`;
    nxt.classList.add('on'); cur.classList.remove('on');
  }, 900);
})();
