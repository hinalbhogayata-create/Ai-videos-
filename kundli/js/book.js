/*
 * book.js — कुंडली "पुस्तक": निश्चित A4 पृष्ठ (794×1123 px) स्वयं बनाकर
 *   • स्क्रीन पर पुस्तक की तरह पन्ने पलटने वाला दर्शक (flip-book)
 *   • असली PDF फ़ाइल (हर पृष्ठ ठीक वैसा ही जैसा दर्शक में) — किसी भी ब्राउज़र/फ़ोन में खिसकता नहीं
 *   PDF खोलने पर पुस्तक-जैसा दो-पृष्ठ (spread) दृश्य: मुखपृष्ठ अकेला, फिर आमने-सामने पन्ने।
 * बाहरी पुस्तकालय (MIT): jsPDF, html2canvas — केवल PDF बनाते समय लोड होते हैं।
 */
(function () {
  "use strict";
  const PW = 794, PH = 1123;           // A4 @ 96dpi
  const PAD_X = 58, HEAD = 64, FOOT = 58; // पृष्ठ के भीतर हाशिया
  const BODY_H = PH - HEAD - FOOT - 18;
  const tt = (hi, en) => (window.I18N && window.I18N.lang === "en" ? en : hi);
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const DEVA = (n) => tt(String(n).replace(/\d/g, (d) => "०१२३४५६७८९"[d]), String(n));

  let stage = null;
  function getStage() {
    if (!stage) {
      stage = document.createElement("div");
      stage.className = "bk-stage";
      stage.setAttribute("aria-hidden", "true");
      document.body.appendChild(stage);
    }
    stage.innerHTML = "";
    return stage;
  }

  // ---------- सामग्री तैयार करना ----------
  function cleanClone(el) {
    const c = el.cloneNode(true);
    c.querySelectorAll(".no-print, .rtabs, .tb-btns, button.jump, script").forEach((x) => x.remove());
    c.querySelectorAll("details").forEach((d) => {
      const div = document.createElement("div");
      div.className = "bk-det " + d.className;
      for (const ch of [...d.childNodes]) {
        if (ch.nodeType === 1 && ch.tagName === "SUMMARY") { const s = document.createElement("div"); s.className = "bk-sum"; s.innerHTML = ch.innerHTML; div.appendChild(s); }
        else div.appendChild(ch);
      }
      d.replaceWith(div);
    });
    c.querySelectorAll("button").forEach((b) => { const s = document.createElement("div"); s.className = b.className + " bk-btn"; s.innerHTML = b.innerHTML; b.replaceWith(s); });
    c.querySelectorAll("[hidden]").forEach((x) => x.removeAttribute("hidden"));
    c.querySelectorAll(".rise-in, .fade, .in").forEach((x) => x.classList.remove("rise-in", "fade", "in"));
    c.querySelectorAll("[style*=animation]").forEach((x) => { x.style.animationDelay = ""; });
    return c;
  }

  function chaptersFor(rep, mode) {
    const brief = mode === "brief";
    const skip = brief ? ["yoga", "gochar", "granth"] : [];
    const out = [];
    for (const pn of rep.querySelectorAll(".rpanel")) {
      const k = pn.dataset.panel;
      if (skip.includes(k)) continue;
      const h = pn.querySelector(".chapter-h .ch-t");
      const title = h ? h.textContent.trim() : k;
      let secs = [...pn.querySelectorAll(":scope > section")];
      if (brief) {
        secs = secs.filter((s) => !s.classList.contains("brief-hide"));
        if (k === "phala") secs = secs.slice(0, 2);
      }
      const blocks = secs.map((s) => {
        const c = cleanClone(s);
        if (brief) c.querySelectorAll(".bk-det.absent, .bk-det.cancelled").forEach((x) => x.remove());
        return c;
      });
      out.push({ k, title, blocks });
    }
    return out;
  }

  // ---------- पृष्ठ बनाना ----------
  function newPage(st, info, opt = {}) {
    const p = document.createElement("div");
    // मुखपृष्ठ — पहले जैसा (हस्तलिखित शैली); बाकी सब पृष्ठ रंगीन, हर अध्याय का अपना रंग
    const cover = /\bbk-cover\b/.test(opt.cls || "");
    p.className = "bk-page " + (cover ? "hand" : "clr") + (opt.cls ? " " + opt.cls : "");
    if (!cover) p.dataset.ck = opt.ck || "sum";
    const corners = /\bplain\b/.test(opt.cls || "") ? ["tl", "tr", "bl", "br"].map((k) => `<img class="bk-corner ${k}" src="img/corner-${k}.svg" alt="">`).join("") : "";
    p.innerHTML = opt.raw ? opt.raw : `<div class="bk-frame">${corners}<div class="bk-head"><span class="bk-hl"><img src="img/favicon.png" alt="">${tt("नियति ज्योतिष कार्यालय", "Niyati Jyotish Karyalaya")}</span><span>${esc(info.name)} — ${esc(info.title || tt("जन्म कुंडली", "Janma Kundli"))}</span></div><div class="bk-body"></div><div class="bk-foot"><span class="bk-chap"></span><span class="bk-no"></span><span>NIYATI JYOTISH KARYALAYA</span></div></div>`;
    // पुराना हाथ-बना कागज़ (केवल मुखपृष्ठ)
    if (cover) {
      const paper = document.createElement("img");
      paper.className = "bk-paper"; paper.src = "img/paper.jpg"; paper.alt = "";
      p.insertBefore(paper, p.firstChild);
    }
    st.appendChild(p);
    return p;
  }
  // हाथ की लिखावट जैसा: हर पंक्ति/अनुच्छेद हल्का-सा तिरछा व खिसका (लेआउट पर असर नहीं)
  function handJitter(pages) {
    let seed = 11;
    const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647 - 0.5; };
    for (const pg of pages.filter((x) => x.classList.contains("hand"))) for (const el of pg.querySelectorAll(".bk-body p, .bk-body li, .bk-body h2, .bk-body h3, .bk-body h4, .bk-body .bk-sum, .bk-body .pram, .bk-body td > b, .bk-body .note")) {
      if (el.closest("svg, .chartbox, .dial")) continue;
      el.style.transform = `rotate(${(rnd() * 0.5).toFixed(2)}deg) translateX(${(rnd() * 2.4).toFixed(1)}px)`;
      el.style.transformOrigin = "left center";
    }
  }
  async function handFonts() {
    if (!document.fonts || !document.fonts.load) return;
    try { await Promise.all(["400 16px Kalam", "700 16px Kalam", "300 16px Kalam"].map((f) => document.fonts.load(f, "कुंडली Kundli"))); await document.fonts.load("16px Farsan", "કુંડળી"); } catch (e) { /* फ़ॉन्ट न मिले तो सामान्य */ }
  }
  const bodyOf = (p) => p.querySelector(".bk-body");
  const overflows = (body) => body.scrollHeight > body.clientHeight + 1;

  // ---- पृष्ठों में बहाव: हर पृष्ठ पर "आवरण-श्रृंखला" (card > details > table…) दोबारा बनती है ----
  const isHead = (n) => n && n.nodeType === 1 && (/^H[1-4]$/.test(n.tagName) || n.classList.contains("bk-sum") || n.classList.contains("dials-h") || n.classList.contains("bk-chh"));
  function target(ctx) {
    if (ctx.livePage !== ctx.page) { ctx.live = []; ctx.livePage = ctx.page; }
    while (ctx.live.length > ctx.chain.length) ctx.live.pop();
    for (let i = ctx.live.length; i < ctx.chain.length; i++) {
      const c = ctx.chain[i];
      let el = c.tpl.cloneNode(false), inner = el;
      if (c.started) el.classList.add("bk-cont");
      if (c.thead) el.appendChild(c.thead.cloneNode(true));
      (i ? ctx.live[i - 1].inner : bodyOf(ctx.page)).appendChild(el);
      c.started = true;
      ctx.live.push({ el, inner });
    }
    return ctx.live.length ? ctx.live[ctx.live.length - 1].inner : bodyOf(ctx.page);
  }
  function flow(el, ctx, depth = 0) {
    // नया विषय (शीर्षक वाला खण्ड) पृष्ठ के निचले हिस्से में आरम्भ न हो
    if (depth === 0 && ctx.placed && el.nodeType === 1 && el.querySelector && el.querySelector(":scope > h2, :scope > h3")) {
      const b = bodyOf(ctx.page), last = b.lastElementChild;
      if (last) { const used = last.getBoundingClientRect().bottom - b.getBoundingClientRect().top; if (used > b.clientHeight * 0.8) ctx.next(); }
    }
    let t = target(ctx);
    t.appendChild(el);
    if (!overflows(bodyOf(ctx.page))) { ctx.placed = true; return; }
    // एक विषय एक ही पृष्ठ पर: यदि पूरा खण्ड नए पृष्ठ में समा सकता है, तो उसे बीच से न तोड़ें — अगले पृष्ठ पर ले जाएँ
    const bodyH = bodyOf(ctx.page).clientHeight;
    const elH = el.nodeType === 1 ? el.getBoundingClientRect().height : 0;
    const keepWhole = ctx.placed && el.nodeType === 1 && depth <= 4 && elH > 0 && elH <= bodyH * 0.45 && !(el.tagName === "TABLE" && elH > bodyH * 0.5);
    t.removeChild(el);
    const rows = el.tagName === "TABLE" && el.tBodies[0] ? [...el.tBodies[0].rows] : null;
    const kids = [...el.childNodes].filter((k) => k.nodeType === 1 || (k.nodeType === 3 && k.textContent.trim()));
    const container = /^(DIV|SECTION|UL|OL|TABLE|ARTICLE)$/.test(el.tagName) && !el.classList.contains("dial") && !el.classList.contains("chartbox") && !el.classList.contains("sc") && !el.classList.contains("area") && !el.classList.contains("bk-chh");
    const canSplit = !keepWhole && container && depth < 9 && (rows ? rows.length > 1 : kids.length >= 2 || (kids.length === 1 && kids[0].nodeType === 1));
    if (canSplit) {
      if (rows) {
        ctx.chain.push({ tpl: el.cloneNode(false), thead: el.tHead });
        // rowspan वाली पंक्तियाँ एक समूह (tbody) में — वे अलग पृष्ठों पर न बँटें
        let i = 0;
        while (i < rows.length) {
          let span = 1;
          for (let j = i; j < i + span && j < rows.length; j++) for (const c of rows[j].cells) span = Math.max(span, j - i + (c.rowSpan || 1));
          const g = document.createElement("tbody");
          for (let j = i; j < Math.min(rows.length, i + span); j++) g.appendChild(rows[j]);
          flow(g, ctx, depth + 1);
          i += span;
        }
      } else {
        ctx.chain.push({ tpl: el.cloneNode(false) });
        for (const k of kids) {
          if (k.nodeType === 3) { target(ctx).appendChild(k); continue; }
          flow(k, ctx, depth + 1);
        }
      }
      ctx.chain.pop();
      return;
    }
    // अखंड तत्व: नया पृष्ठ (शीर्षक को साथ ले जाएँ)
    if (ctx.placed) {
      // पृष्ठ के अन्त में अकेला रह गया शीर्षक साथ ले जाएँ — भीतर के खाली आवरणों (जैसे केवल thead वाली तालिका) के ऊपर भी देखें
      const meaningful = (e) => [...e.children].some((c) => c.tagName !== "THEAD");
      let carry = null, level = -1;
      if (isHead(t.lastElementChild)) { carry = t.lastElementChild; level = ctx.live.length; }
      else {
        for (let k = ctx.live.length - 1; k >= 0; k--) {
          const sh = ctx.live[k].el;
          if (meaningful(sh)) break;
          const pv = sh.previousElementSibling;
          if (isHead(pv)) { carry = pv; level = k; break; }
        }
      }
      if (carry) carry.remove();
      ctx.next();
      t = target(ctx);
      if (carry) {
        if (level >= ctx.live.length) t.appendChild(carry);
        else { const sh = ctx.live[level].el; sh.parentNode.insertBefore(carry, sh); }
      }
    }
    t.appendChild(el);
    ctx.placed = true;
  }
  function cleanupEmpty(page) {
    if (!page) return;
    let again = true;
    while (again) { again = false; for (const n of page.querySelectorAll(".bk-body *")) { if (!n.children.length && !n.textContent.trim() && !/^(IMG|SVG|BR|HR|TD|TH|I|CIRCLE|LINE|PATH|TEXT|IMAGE|G|RECT|POLYGON|POLYLINE|ELLIPSE|DEFS|STYLE|USE)$/i.test(n.tagName) && n.closest("svg") == null && (n.classList.contains("bk-cont") || n.tagName === "TBODY" || n.tagName === "TABLE")) { n.remove(); again = true; } }
      for (const tb of page.querySelectorAll(".bk-body table")) if (!tb.querySelector("tbody tr")) { tb.remove(); again = true; }
      for (const n of page.querySelectorAll(".bk-body .scroll, .bk-body section, .bk-body .bk-det")) if (!n.textContent.trim() && !n.querySelector("img,svg")) { n.remove(); again = true; }
    }
  }

  function build(rep, mode, info) {
    const st = getStage();
    st.classList.toggle("en", window.I18N && window.I18N.lang === "en");
    const pages = [];
    // मुखपृष्ठ
    const coverSrc = rep.querySelector(".book-cover .bc-frame");
    const cover = newPage(st, info, { cls: "bk-cover", raw: `<div class="bc-frame">${coverSrc ? coverSrc.innerHTML : ""}</div>` });
    pages.push(cover);
    // अनुक्रमणिका (पृष्ठ संख्या बाद में भरेंगे)
    const toc = newPage(st, info, { cls: "bk-tocpage plain", ck: "toc" });
    pages.push(toc);
    const chapters = chaptersFor(rep, mode);
    const tocRows = [];
    const ctx = {
      page: null, chain: [], live: [], livePage: null, placed: false,
      chapTitle: "", ck: "sum",
      next() { cleanupEmpty(this.page); this.page = newPage(st, info, { cls: "plain", ck: this.ck }); this.page.querySelector(".bk-chap").textContent = this.chapTitle; pages.push(this.page); this.placed = false; },
    };
    chapters.forEach((ch, ci) => {
      ctx.chapTitle = ch.title; ctx.ck = ch.k;
      const needNew = true; // हर अध्याय नए पृष्ठ से (पुस्तक-परम्परा)
      if (needNew) ctx.next();
      const h = document.createElement("div");
      h.className = "bk-chh";
      h.innerHTML = `<span>${tt("अध्याय", "Chapter")} ${DEVA(ci + 1)}</span><b>${esc(ch.title)}</b>`;
      bodyOf(ctx.page).appendChild(h);
      ctx.placed = true;
      tocRows.push({ n: ci + 1, title: ch.title, pageEl: ctx.page });
      ctx.page.querySelector(".bk-chap").textContent = ch.title;
      for (const b of ch.blocks) flow(b, ctx);
    });
    // अन्तिम अध्याय: संक्षिप्त फलादेश (पूरी कुंडली का निचोड़)
    const fin = rep.querySelector(".saral-src > .sb-ch[data-last]");
    if (fin) {
      const n = chapters.length + 1;
      ctx.chapTitle = fin.dataset.t; ctx.ck = "toc";
      ctx.next();
      ctx.page.classList.add("saral");
      const h = document.createElement("div");
      h.className = "bk-chh";
      h.innerHTML = `<span>${tt("अध्याय", "Chapter")} ${DEVA(n)}</span><b>${esc(fin.dataset.t)}</b>`;
      bodyOf(ctx.page).appendChild(h);
      ctx.placed = true;
      tocRows.push({ n, title: fin.dataset.t, pageEl: ctx.page });
      for (const k of [...cleanClone(fin).children]) flow(k, ctx);
    }
    // अन्तिम: आधार व अस्वीकरण
    const basis = rep.querySelector(".basis");
    const tail = document.createElement("div");
    tail.className = "bk-tail";
    tail.innerHTML = `${basis ? basis.innerHTML : ""}<p class="note">${tt("⚠️ यह ज्योतिष-परम्परा पर आधारित फलादेश है। महत्वपूर्ण निर्णयों में आचार्य श्री से व्यक्तिगत परामर्श अवश्य लें।", "⚠️ These predictions are based on the Jyotisha tradition. For important decisions please consult Acharya Shri personally.")}</p>
      <div class="bk-tlogo"><img src="img/logo-round.webp" alt=""><img src="img/logo-wide.webp" alt=""></div>
      <div class="bk-sign"><div>${tt("आचार्य श्री हिनलभाई भोगायता", "Acharya Shri Hinalbhai Bhogayata")}<small>M.A., B.Ed.</small></div><div>${tt("शास्त्री रविभाई राजगुरु", "Shastri Ravibhai Rajguru")}<small>${tt("ज्योतिषाचार्य · वास्तुशास्त्र निष्णात", "Jyotishacharya · Vastu Shastra Nishnat")}</small></div></div>
      <p class="bk-contact">www.niyatiweddings.co.uk/kundli · WhatsApp 07459088180</p>${window.NPDF ? NPDF.sbar(window.I18N && window.I18N.lang === "en") : ""}`;
    flow(tail, ctx);
    cleanupEmpty(ctx.page);
    // खाली पृष्ठ हटाएँ (मुखपृष्ठ व अनुक्रमणिका को छोड़कर)
    for (let i = pages.length - 1; i >= 2; i--) {
      const b = bodyOf(pages[i]);
      if (b && !b.textContent.replace(/\s+/g, "").length && !b.querySelector("img, svg, canvas")) { pages[i].remove(); pages.splice(i, 1); }
    }
    tocRows.forEach((r) => { r.page = pages.indexOf(r.pageEl) + 1; });
    // अनुक्रमणिका भरें
    bodyOf(toc).innerHTML = `<div class="bk-toc"><h2>${tt("अनुक्रमणिका", "Contents")}</h2><div class="bk-orn"></div>
      ${tocRows.map((r) => `<div class="bk-tr"><span class="n">${tt("अध्याय", "Chapter")} ${DEVA(r.n)}</span><span class="t">${esc(r.title)}</span><span class="dots"></span><span class="p">${DEVA(r.page)}</span></div>`).join("")}
      <p class="note">${tt("यह फलादेश बृहत् पाराशर होरा शास्त्र, बृहज्जातक, फलदीपिका, सारावली, जातक पारिजात एवं भृगु सूत्र के सिद्धान्तों पर आधारित है।", "Based on the principles of Brihat Parashara Hora Shastra, Brihat Jataka, Phaladeepika, Saravali, Jataka Parijata and Bhrigu Sutra.")}</p></div>`;
    toc.querySelector(".bk-chap").textContent = tt("अनुक्रमणिका", "Contents");
    // पृष्ठ संख्या
    pages.forEach((p, i) => { const n = p.querySelector(".bk-no"); if (n) n.textContent = `— ${DEVA(i + 1)} —`; });
    return pages;
  }

  // ---------- दर्शक (flip-book) ----------
  // ---------- सामान्य PDF (पुस्तक नहीं): सीधे सफ़ेद पृष्ठ, कुंडली स्क्रीन जैसी क्रम से ----------
  function buildPlain(rep, mode, info) {
    const st = getStage();
    st.classList.toggle("en", window.I18N && window.I18N.lang === "en");
    const pages = [];
    const mk = () => { const p = newPage(st, info, { cls: "plain" }); pages.push(p); return p; };
    const ctx = {
      page: null, chain: [], live: [], livePage: null, placed: false, chapTitle: "",
      next() { cleanupEmpty(this.page); this.page = mk(); this.placed = false; },
    };
    ctx.next();
    // पहला भाग: नाम व जन्म-विवरण
    const pc = rep.querySelector(".person-card");
    if (pc) { const c = cleanClone(pc); c.classList.add("pl-person"); flow(c, ctx); }
    for (const ch of chaptersFor(rep, mode)) {
      const h = document.createElement("h2");
      h.className = "pl-chh";
      h.textContent = ch.title;
      flow(h, ctx);
      for (const b of ch.blocks) flow(b, ctx);
    }
    const tail = document.createElement("div");
    tail.className = "bk-tail";
    tail.innerHTML = `<p class="note">${tt("⚠️ यह ज्योतिष-परम्परा पर आधारित फलादेश है। महत्वपूर्ण निर्णयों में आचार्य श्री से व्यक्तिगत परामर्श अवश्य लें।", "⚠️ These predictions are based on the Jyotisha tradition. For important decisions please consult Acharya Shri personally.")}</p>
      <p class="bk-contact">${tt("आचार्य श्री हिनलभाई भोगायता (M.A., B.Ed.) · शास्त्री रविभाई राजगुरु (ज्योतिषाचार्य, वास्तुशास्त्र निष्णात)", "Acharya Shri Hinalbhai Bhogayata (M.A., B.Ed.) · Shastri Ravibhai Rajguru (Jyotishacharya, Vastu Shastra Nishnat)")}<br>www.niyatiweddings.co.uk/kundli · WhatsApp 07459088180</p>${window.NPDF ? NPDF.sbar(window.I18N && window.I18N.lang === "en") : ""}`;
    flow(tail, ctx);
    cleanupEmpty(ctx.page);
    const n = pages.length;
    pages.forEach((p, i) => { const e = p.querySelector(".bk-no"); if (e) e.textContent = tt(`पृष्ठ ${DEVA(i + 1)} / ${DEVA(n)}`, `Page ${i + 1} / ${n}`); });
    return pages;
  }

  let viewer = null, cur = 0, pagesRef = [], infoRef = null, modeRef = "brief";
  function spreadMode() { return window.innerWidth >= 1000; }
  function openViewer(pages, info, mode) {
    pagesRef = pages; infoRef = info; modeRef = mode; cur = 0; pdfCache = null;
    if (viewer) viewer.remove();
    viewer = document.createElement("div");
    viewer.className = "bk-viewer no-print";
    viewer.innerHTML = `<div class="bkv-bar">
        <img class="bkv-logo" src="img/logo-round.webp" alt=""><b>📖 ${tt("कुंडली पुस्तक", "Kundli book")} — ${esc(info.name)}</b>
        <span class="bkv-pg"></span>
        <span class="bkv-acts">
          <button type="button" class="primary bkv-dl">⬇️ ${tt("PDF डाउनलोड", "Download PDF")}</button>
          <button type="button" class="ghost bkv-x">✕ ${tt("बंद करें", "Close")}</button>
        </span></div>
      <div class="bkv-desk"><button type="button" class="bkv-nav prev" aria-label="Previous">‹</button><div class="bkv-book"></div><button type="button" class="bkv-nav next" aria-label="Next">›</button></div>
      <div class="bkv-thumbs"></div>
      <div class="bkv-msg" hidden></div>`;
    document.body.appendChild(viewer);
    document.documentElement.classList.add("bk-open");
    viewer.querySelector(".bkv-x").onclick = closeViewer;
    viewer.querySelector(".prev").onclick = () => turn(-1);
    viewer.querySelector(".next").onclick = () => turn(1);
    viewer.querySelector(".bkv-dl").onclick = () => downloadPdf();
    // अंगूठा-चित्र (पृष्ठ सूची)
    const th = viewer.querySelector(".bkv-thumbs");
    th.innerHTML = pages.map((_, i) => `<button type="button" data-i="${i}">${DEVA(i + 1)}</button>`).join("");
    th.onclick = (e) => { const b = e.target.closest("[data-i]"); if (b) go(+b.dataset.i); };
    // स्वाइप
    let x0 = null;
    const book = viewer.querySelector(".bkv-book");
    book.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; }, { passive: true });
    book.addEventListener("touchend", (e) => { if (x0 == null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) turn(dx < 0 ? 1 : -1); x0 = null; });
    book.addEventListener("click", (e) => { const r = book.getBoundingClientRect(); turn(e.clientX - r.left > r.width / 2 ? 1 : -1); });
    window.addEventListener("keydown", keyNav);
    window.addEventListener("resize", renderSpread);
    renderSpread();
  }
  function keyNav(e) { if (!viewer) return; if (e.key === "ArrowRight") turn(1); else if (e.key === "ArrowLeft") turn(-1); else if (e.key === "Escape") closeViewer(); }
  function closeViewer() { if (viewer) viewer.remove(); viewer = null; document.documentElement.classList.remove("bk-open"); window.removeEventListener("keydown", keyNav); window.removeEventListener("resize", renderSpread); }
  function spreadOf(i) { // पुस्तक: मुखपृष्ठ अकेला दाईं ओर, फिर (2,3), (4,5) …
    if (!spreadMode()) return [i];
    if (i === 0) return [null, 0];
    const l = i % 2 === 1 ? i : i - 1;
    return [l, l + 1 < pagesRef.length ? l + 1 : null];
  }
  function go(i) { cur = Math.max(0, Math.min(pagesRef.length - 1, i)); renderSpread(); }
  function turn(d) {
    if (!viewer) return;
    const step = spreadMode() ? (cur === 0 && d > 0 ? 1 : 2) : 1;
    let n = cur + d * step;
    if (spreadMode() && d < 0 && cur <= 2) n = 0;
    if (n < 0 || n >= pagesRef.length) return;
    const book = viewer.querySelector(".bkv-book");
    book.classList.remove("turn-next", "turn-prev"); void book.offsetWidth;
    book.classList.add(d > 0 ? "turn-next" : "turn-prev");
    setTimeout(() => { cur = n; renderSpread(); }, 230);
  }
  function renderSpread() {
    if (!viewer) return;
    const book = viewer.querySelector(".bkv-book");
    const sp = spreadOf(cur);
    const availW = viewer.clientWidth - (spreadMode() ? 140 : 24), availH = viewer.clientHeight - 150;
    const scale = Math.min(availH / PH, availW / (PW * sp.length));
    book.innerHTML = sp.map((i, k) => `<div class="bkv-slot ${sp.length === 2 ? (k === 0 ? "left" : "right") : "single"}" style="width:${PW * scale}px;height:${PH * scale}px">${i == null ? "" : `<div class="bkv-scale" style="transform:scale(${scale})"></div>`}</div>`).join("");
    const slots = book.querySelectorAll(".bkv-slot");
    sp.forEach((i, k) => { if (i != null) slots[k].querySelector(".bkv-scale").appendChild(pagesRef[i].cloneNode(true)); });
    const shown = sp.filter((x) => x != null).map((x) => DEVA(x + 1)).join("–");
    viewer.querySelector(".bkv-pg").textContent = `${tt("पृष्ठ", "Page")} ${shown} / ${DEVA(pagesRef.length)}`;
    viewer.querySelectorAll(".bkv-thumbs button").forEach((b) => b.classList.toggle("on", sp.includes(+b.dataset.i)));
    book.classList.remove("turn-next", "turn-prev");
  }

  // ---------- PDF ----------
  function loadScript(src) {
    return new Promise((res, rej) => {
      if (document.querySelector(`script[data-src="${src}"]`)) return res();
      const s = document.createElement("script"); s.src = src; s.dataset.src = src; s.onload = res; s.onerror = () => rej(new Error("load " + src)); document.head.appendChild(s);
    });
  }
  const dataUrlCache = {};
  async function toDataUrl(url) {
    if (dataUrlCache[url]) return dataUrlCache[url];
    const img = new Image(); img.crossOrigin = "anonymous"; img.src = url;
    await img.decode().catch(() => {});
    const c = document.createElement("canvas"); c.width = img.naturalWidth || 1; c.height = img.naturalHeight || 1;
    c.getContext("2d").drawImage(img, 0, 0);
    let d = "";
    try { d = c.toDataURL("image/png"); } catch (e) { d = url; }
    return (dataUrlCache[url] = d);
  }
  // चित्र-रूप SVG बाहरी फ़ॉन्ट नहीं पढ़ सकता — हस्तलिपि फ़ॉन्ट (Kalam, OFL) भीतर ही जोड़ें
  let fontCssP = null;
  function handFontCss() {
    if (!fontCssP) fontCssP = (async () => {
      const get = async (u) => { const b = await (await fetch(u)).blob(); return await new Promise((r) => { const f = new FileReader(); f.onload = () => r(f.result); f.readAsDataURL(b); }); };
      try {
        const [d4, l4, d7, l7] = await Promise.all(["kalam-400-deva", "kalam-400-latin", "kalam-700-deva", "kalam-700-latin"].map((n) => get(`fonts/${n}.woff2`)));
        const DR = "U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF", LR = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD";
        const face = (w, d, r) => `@font-face{font-family:'Kalam';font-weight:${w};unicode-range:${r};src:url(${d}) format('woff2')}`;
        return face(400, d4, DR) + face(400, l4, LR) + face(700, d7, DR) + face(700, l7, LR);
      } catch (e) { return ""; }
    })();
    return fontCssP;
  }
  // SVG (कुंडली चक्र, डायल) को PNG चित्र में बदलें ताकि PDF में सही आए
  async function rasterSvgs(page) {
    for (const svg of [...page.querySelectorAll("svg")]) {
      const clone = svg.cloneNode(true);
      for (const im of clone.querySelectorAll("image")) { const h = im.getAttribute("href") || im.getAttribute("xlink:href"); if (h && !h.startsWith("data:")) im.setAttribute("href", await toDataUrl(new URL(h, location.href).href)); }
      const r = svg.getBoundingClientRect();
      const w = Math.max(1, Math.round(svg.clientWidth || r.width)), h = Math.max(1, Math.round(svg.clientHeight || r.height));
      clone.setAttribute("width", w); clone.setAttribute("height", h);
      clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
      // SVG के भीतर पाठ के लिए फ़ॉन्ट शैली
      const st = document.createElementNS("http://www.w3.org/2000/svg", "style");
      st.textContent = svg.closest(".bk-page.hand") ? (clone.querySelector("text") ? await handFontCss() : "") + "text{font-family:'Kalam','Farsan','Mukta','Noto Sans Devanagari',cursive !important}text{font-weight:700 !important}" : "text{font-family:'Mukta','Noto Sans Devanagari','Kohinoor Devanagari',sans-serif}";
      clone.insertBefore(st, clone.firstChild);
      // हाथ से खींची रेखाएँ: हल्की लहर (feTurbulence) व स्याही-रंग
      const hand = svg.closest(".bk-page.hand");
      if (hand) {
        const NS = "http://www.w3.org/2000/svg";
        const defs = document.createElementNS(NS, "defs");
        defs.innerHTML = `<filter id="bkRough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2.6"/></filter>`;
        const g = document.createElementNS(NS, "g");
        g.setAttribute("filter", "url(#bkRough)");
        for (const ch of [...clone.childNodes]) if (ch !== st) g.appendChild(ch);
        clone.appendChild(defs); clone.appendChild(g);
        // चक्र के अतिरिक्त (डायल आदि) — रंगीन के स्थान पर लाल/काली स्याही
        // चक्र: छपी हुई क्रीम पृष्ठभूमि हटाएँ — सीधे कागज़ पर बना
        if (svg.classList.contains("kchart")) for (const n of g.querySelectorAll("[fill]")) { const v = (n.getAttribute("fill") || "").toLowerCase(); if (/^#f[0-9a-f]f[0-9a-f]{3}$|^#fff/.test(v) || v === "white") n.setAttribute("fill", "none"); }
        if (!svg.classList.contains("kchart")) for (const n of g.querySelectorAll("[stroke],[fill]")) {
          for (const a of ["stroke", "fill"]) {
            const v = (n.getAttribute(a) || "").toLowerCase();
            if (!v || v === "none" || v.startsWith("url")) continue;
            const m = v.match(/^#([0-9a-f]{3}|[0-9a-f]{6})$/);
            if (!m) continue;
            const h = m[1].length === 3 ? m[1].replace(/./g, "$&$&") : m[1];
            const rr = parseInt(h.slice(0, 2), 16), gg = parseInt(h.slice(2, 4), 16), bb = parseInt(h.slice(4, 6), 16), L = (rr + gg + bb) / 3;
            n.setAttribute(a, L > 238 ? "none" : L > 175 ? "#dcc4a2" : n.tagName === "text" ? (L < 90 ? "#24180f" : "#a3201a") : L < 70 ? "#24180f" : "#a3201a");
          }
        }
      }
      clone.querySelectorAll("*").forEach((n) => { n.style && (n.style.animation = "none"); });
      const xml = new XMLSerializer().serializeToString(clone);
      const img = new Image();
      img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(xml);
      await img.decode().catch(() => {});
      // भीतर जुड़े फ़ॉन्ट को चित्र में तैयार होने का समय
      if (hand && clone.querySelector("text")) await new Promise((r) => setTimeout(r, 90));
      const c = document.createElement("canvas"); const k = 2;
      c.width = w * k; c.height = h * k;
      const g = c.getContext("2d"); g.scale(k, k);
      try { g.drawImage(img, 0, 0, w, h); } catch (e) { continue; }
      const out = new Image(); out.src = c.toDataURL("image/png"); out.width = w; out.height = h; out.className = "bk-svgimg";
      out.style.cssText = `width:${w}px;height:${h}px;display:block;margin:0 auto;max-width:100%`;
      svg.replaceWith(out);
    }
  }
  // फ़ाइल-नाम = जिस नाम से कुंडली बनी, जैसे “राहुल शर्मा - जन्म कुंडली.pdf”
  function pdfName() {
    const nm = String((infoRef && infoRef.name) || "").replace(/[\\/:*?"<>|#%{}~&]+/g, " ").replace(/\s+/g, " ").trim() || tt("जातक", "Jatak");
    // फ़ाइल-नाम = जातक का नाम (सम्पूर्ण पुस्तक में “सम्पूर्ण” जुड़ता है)
    if (infoRef && infoRef.suffix) return `${nm.slice(0, 80)} ${infoRef.suffix}.pdf`;
    return `${nm.slice(0, 80)}${modeRef === "brief" ? "" : tt(" सम्पूर्ण", " Complete")}.pdf`;
  }
  // गोल प्रगति-चक्र (PDF बनते समय)
  function ring(pct, sub) {
    const C = 2 * Math.PI * 52, off = C * (1 - Math.max(0, Math.min(100, pct)) / 100);
    return `<div class="pdf-ring"><svg viewBox="0 0 120 120" width="132" height="132"><circle cx="60" cy="60" r="52" fill="#fffaf0" stroke="#efdcb6" stroke-width="10"/><circle cx="60" cy="60" r="52" fill="none" stroke="#8a1f10" stroke-width="10" stroke-linecap="round" stroke-dasharray="${C.toFixed(1)}" stroke-dashoffset="${off.toFixed(1)}" transform="rotate(-90 60 60)"/><text x="60" y="58" text-anchor="middle" font-size="26" font-weight="700" fill="#7a1f0c">${DEVA(pct)}%</text><text x="60" y="80" text-anchor="middle" font-size="11" fill="#8a6a4a">PDF</text></svg>
      <div class="pdf-ring-t"><b>${tt("कुंडली PDF तैयार हो रही है…", "Preparing the Kundli PDF…")}</b><small>${sub || ""}</small></div></div>`;
  }
  let pdfCache = null; // { key, blob, fname }
  let saveHandle = null, savedWhere = ""; // कंप्यूटर पर “सहेजें” खिड़की से चुनी गई फ़ाइल
  async function writeOut(blob, fname) {
    if (saveHandle) {
      try { const w = await saveHandle.createWritable(); await w.write(blob); await w.close(); savedWhere = "picker"; return; } catch (e) { /* फिर सामान्य डाउनलोड */ }
    }
    saveBlob(blob, fname); savedWhere = "downloads";
  }
  function saveBlob(blob, fname) {
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url; a.download = fname; a.rel = "noopener"; a.style.display = "none";
    if (!(/iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1))) { document.body.appendChild(a); a.click(); a.remove(); } /*ios-nb*/
    setTimeout(() => URL.revokeObjectURL(url), 60000);
  }
  function canShareFile(file) { try { return !!(navigator.canShare && navigator.canShare({ files: [file] })); } catch (e) { return false; } }
  function readyMsg(show) {
    const { blob, fname } = pdfCache;
    const file = new File([blob], fname, { type: "application/pdf" });
    const share = canShareFile(file);
    const mob = /Android|iPhone|iPad|iPod/i.test(navigator.userAgent), ios = /iPhone|iPad|iPod/i.test(navigator.userAgent);
    const where = savedWhere === "picker" ? tt("आपके चुने हुए फ़ोल्डर में सहेजी गई।", "Saved in the folder you chose.")
      : ios ? tt("iPhone पर: “फ़ाइलें (Files)” ऐप → “डाउनलोड्स (Downloads)” में मिलेगी। तुरन्त देखने/सहेजने हेतु नीचे का बटन दबाएँ।", "On iPhone: Files app → Downloads. To view/save right away, use the button below.")
      : mob ? tt("फ़ोन के “Downloads / डाउनलोड” फ़ोल्डर में सहेजी गई (ऊपर सूचना-पट्टी में भी दिखेगी)।", "Saved in the phone's Downloads folder (also shown in the notification bar).")
      : tt("कंप्यूटर के “Downloads / डाउनलोड” फ़ोल्डर में सहेजी गई।", "Saved in the computer's Downloads folder.");
    show(`<div class="pdf-ok"><b>✓ ${tt("PDF तैयार व सहेजी गई", "PDF ready and saved")}</b><div class="pdf-file">📄 ${esc(fname)} <small>(${(blob.size / 1048576).toFixed(1)} MB)</small></div><p>${where}</p></div>
      <div class="bkv-msg-acts"><button type="button" class="primary bkv-open">${tt("PDF खोलें", "Open PDF")}</button>${share ? ` <button type="button" class="primary bkv-share">${tt("फ़ाइल सहेजें / भेजें", "Save / send file")}</button>` : ""} <button type="button" class="ghost bkv-again">${tt("फिर से डाउनलोड", "Download again")}</button> <button type="button" class="ghost bkv-okx">✕ ${tt("बंद करें", "Close")}</button></div>`);
    const box = viewer && viewer.querySelector(".bkv-msg");
    if (!box) return;
    box.querySelector(".bkv-again").onclick = () => saveBlob(blob, fname);
    box.querySelector(".bkv-open").onclick = () => { const u = URL.createObjectURL(blob); const w = window.open(u, "_blank"); if (!w) location.href = u; setTimeout(() => URL.revokeObjectURL(u), 120000); };
    box.querySelector(".bkv-okx").onclick = () => { box.hidden = true; };
    const sb = box.querySelector(".bkv-share");
    if (sb) sb.onclick = () => navigator.share({ files: [file], title: fname }).catch(() => {});
    /*wa-k*/ if (window.NPDF && NPDF.wa) NPDF.wa(blob, fname, box.querySelector(".bkv-msg-acts") || box, tt("h", "e") === "e"); /*/wa-k*/
  }
  async function downloadPdf() {
    const msg = viewer && viewer.querySelector(".bkv-msg");
    const show = (t) => { if (msg) { msg.hidden = false; msg.innerHTML = t; } };
    const btn = viewer && viewer.querySelector(".bkv-dl");
    const fname = pdfName(), key = `${fname}|${pagesRef.length}|${window.I18N ? window.I18N.lang : ""}`;
    if (pdfCache && pdfCache.key === key) { saveBlob(pdfCache.blob, pdfCache.fname); readyMsg(show); return; }
    if (btn) btn.disabled = true;
    const host = document.createElement("div");
    try {
      show(ring(2, tt("तैयारी…", "starting…")));
      await loadScript("js/vendor/html2canvas.min.js");
      await loadScript("js/vendor/jspdf.umd.min.js");
      if (document.fonts && document.fonts.ready) await document.fonts.ready;
      const { jsPDF } = window.jspdf;
      const pdf = new jsPDF({ unit: "mm", format: "a4", orientation: "portrait", compress: true });
      pdf.setProperties({ title: fname.replace(/\.pdf$/, ""), subject: "Janma Kundli", author: "Niyati Jyotish Karyalaya", creator: "Niyati Jyotish Karyalaya" });
      pdf.setDisplayMode("fullwidth", "continuous");
      host.className = "bk-stage bk-render";
      document.body.appendChild(host);
      // फ़ोन पर स्मृति कम — थोड़ा कम रिज़ॉल्यूशन (पाठ फिर भी स्पष्ट)
      const small = Math.min(screen.width, screen.height) < 700;
      const scale = small ? 1.8 : modeRef === "brief" ? 2.3 : 2.0; // उच्च गुणवत्ता (≈ 180–220 dpi) — छपाई में स्पष्ट, फ़ाइल भी हल्की
      const n = pagesRef.length;
      for (let i = 0; i < n; i++) {
        show(ring(Math.round(((i + 1) / n) * 100), `${tt("पृष्ठ", "page")} ${DEVA(i + 1)} / ${DEVA(n)}`));
        host.innerHTML = "";
        const pg = pagesRef[i].cloneNode(true);
        host.appendChild(pg);
        await rasterSvgs(pg);
        let canvas = await window.html2canvas(pg, { scale, backgroundColor: "#ffffff", useCORS: true, logging: false, width: PW, height: PH, windowWidth: PW });
        const img = canvas.toDataURL("image/jpeg", 0.8);
        canvas.width = canvas.height = 0; canvas = null; // स्मृति मुक्त करें
        if (i) pdf.addPage("a4", "portrait");
        pdf.addImage(img, "JPEG", 0, 0, 210, 297, undefined, "FAST");
        await new Promise((r) => setTimeout(r, 0)); // स्क्रीन अटके नहीं
      }
      const blob = pdf.output("blob");
      pdfCache = { key, blob, fname };
      await writeOut(blob, fname);
      readyMsg(show);
    } catch (e) {
      console.error(e);
      show(`⚠️ ${tt("PDF नहीं बन सकी — कृपया पृष्ठ ताज़ा करके फिर प्रयास करें। फ़ोन पर समस्या हो तो “संक्षिप्त पुस्तक” चुनें।", "Could not create the PDF — please refresh and try again. On a phone, try the “Short book”.")}`);
    } finally { host.remove(); if (btn) btn.disabled = false; }
  }

  // सीधे डाउनलोड: पुस्तक-दर्शक के बिना, एक छोटी प्रगति-खिड़की में
  // "मुख्य बातें" सरल PDF: मुखपृष्ठ + सरल अध्याय (बड़े अक्षर), हर अध्याय नए पृष्ठ से, अपने रंग में
  function buildSaral(rep, info) {
    const st = getStage();
    st.classList.toggle("en", window.I18N && window.I18N.lang === "en");
    const pages = [];
    const coverSrc = rep.querySelector(".book-cover .bc-frame");
    pages.push(newPage(st, info, { cls: "bk-cover", raw: `<div class="bc-frame">${coverSrc ? coverSrc.innerHTML : ""}</div>` }));
    const ctx = {
      page: null, chain: [], live: [], livePage: null, placed: false, chapTitle: "", ck: "sum",
      next() { cleanupEmpty(this.page); this.page = newPage(st, info, { cls: "plain saral", ck: this.ck }); this.page.querySelector(".bk-chap").textContent = this.chapTitle; pages.push(this.page); this.placed = false; },
    };
    [...rep.querySelectorAll(".saral-src > .sb-ch")].forEach((sec, ci) => {
      ctx.chapTitle = sec.dataset.t; ctx.ck = sec.dataset.ck;
      ctx.next();
      const h = document.createElement("div");
      h.className = "bk-chh";
      h.innerHTML = `<span>${tt("भाग", "Part")} ${DEVA(ci + 1)}</span><b>${esc(sec.dataset.t)}</b>`;
      bodyOf(ctx.page).appendChild(h);
      ctx.placed = true;
      for (const k of [...cleanClone(sec).children]) flow(k, ctx);
    });
    const tail = document.createElement("div");
    tail.className = "bk-tail";
    tail.innerHTML = `<p>${tt("यह कुंडली की मुख्य बातें हैं। पूरा विस्तार “सम्पूर्ण PDF” में है। महत्वपूर्ण निर्णयों में आचार्य श्री से व्यक्तिगत परामर्श अवश्य लें।", "These are the key points of the kundli. Full detail is in the “Complete PDF”. For important decisions please consult Acharya Shri personally.")}</p>
      <p class="bk-contact">${tt("आचार्य श्री हिनलभाई भोगायता (M.A., B.Ed.) · शास्त्री रविभाई राजगुरु (ज्योतिषाचार्य, वास्तुशास्त्र निष्णात)", "Acharya Shri Hinalbhai Bhogayata (M.A., B.Ed.) · Shastri Ravibhai Rajguru (Jyotishacharya, Vastu Shastra Nishnat)")}<br>www.niyatiweddings.co.uk/kundli · WhatsApp 07459088180</p>${window.NPDF ? NPDF.sbar(window.I18N && window.I18N.lang === "en") : ""}`;
    flow(tail, ctx);
    cleanupEmpty(ctx.page);
    for (let i = pages.length - 1; i >= 1; i--) { const b = bodyOf(pages[i]); if (b && !b.textContent.replace(/\s+/g, "").length && !b.querySelector("img, svg, canvas")) { pages[i].remove(); pages.splice(i, 1); } }
    pages.forEach((p, i) => { const n = p.querySelector(".bk-no"); if (n) n.textContent = `— ${DEVA(i + 1)} —`; });
    return pages;
  }

  // किसी भी रिपोर्ट-पात्र (जैसे भूतकाल) की सादी PDF: नाम-पत्र + सभी खण्ड क्रम से
  function buildSection(rep, info) {
    const st = getStage();
    st.classList.toggle("en", window.I18N && window.I18N.lang === "en");
    const pages = [];
    const ctx = {
      page: null, chain: [], live: [], livePage: null, placed: false, chapTitle: info.title || "",
      next() { cleanupEmpty(this.page); this.page = newPage(st, info, { cls: "plain", ck: "bhut" }); this.page.querySelector(".bk-chap").textContent = this.chapTitle; pages.push(this.page); this.placed = false; },
    };
    ctx.next();
    for (const s of rep.children) {
      if (s.classList.contains("no-print") || s.classList.contains("no-pdf")) continue;
      const c = cleanClone(s);
      if (s.classList.contains("person-card")) c.classList.add("pl-person");
      flow(c, ctx);
    }
    const tail = document.createElement("div");
    tail.className = "bk-tail";
    tail.innerHTML = `<p class="note">${tt("⚠️ यह ज्योतिष-परम्परा पर आधारित फलादेश है। महत्वपूर्ण निर्णयों में आचार्य श्री से व्यक्तिगत परामर्श अवश्य लें।", "⚠️ These predictions are based on the Jyotisha tradition. For important decisions please consult Acharya Shri personally.")}</p>
      <p class="bk-contact">${tt("आचार्य श्री हिनलभाई भोगायता (M.A., B.Ed.) · शास्त्री रविभाई राजगुरु (ज्योतिषाचार्य, वास्तुशास्त्र निष्णात)", "Acharya Shri Hinalbhai Bhogayata (M.A., B.Ed.) · Shastri Ravibhai Rajguru (Jyotishacharya, Vastu Shastra Nishnat)")}<br>www.niyatiweddings.co.uk/kundli · WhatsApp 07459088180</p>${window.NPDF ? NPDF.sbar(window.I18N && window.I18N.lang === "en") : ""}`;
    flow(tail, ctx);
    cleanupEmpty(ctx.page);
    for (let i = pages.length - 1; i >= 1; i--) { const b = bodyOf(pages[i]); if (b && !b.textContent.replace(/\s+/g, "").length && !b.querySelector("img, svg, canvas")) { pages[i].remove(); pages.splice(i, 1); } }
    const n = pages.length;
    pages.forEach((p, i) => { const e = p.querySelector(".bk-no"); if (e) e.textContent = tt(`पृष्ठ ${DEVA(i + 1)} / ${DEVA(n)}`, `Page ${i + 1} / ${n}`); });
    return pages;
  }

  async function downloadDirect(mode, opt = {}) {
    const rep = opt.rep || document.getElementById("report");
    if (!rep || rep.hidden) return;
    // कंप्यूटर (Chrome/Edge): पहले ही “सहेजें” खिड़की — फ़ाइल-नाम जातक का नाम, स्थान आप चुनें
    const mkInfo = () => ({ name: ((rep.querySelector(".person h2") || {}).textContent || "").trim(), title: opt.title, suffix: opt.suffix });
    infoRef = mkInfo(); modeRef = mode;
    saveHandle = null; savedWhere = "";
    const mobile = /Android|iPhone|iPad|iPod/i.test(navigator.userAgent);
    if (window.showSaveFilePicker && !mobile) {
      try { saveHandle = await window.showSaveFilePicker({ suggestedName: pdfName(), types: [{ description: "PDF", accept: { "application/pdf": [".pdf"] } }] }); }
      catch (e) { if (e && e.name === "AbortError") return; saveHandle = null; }
    }
    let box = document.getElementById("pdfBox");
    if (box) box.remove();
    box = document.createElement("div");
    box.id = "pdfBox"; box.className = "pdf-box no-print";
    box.innerHTML = `<div class="pdf-card"><div class="bkv-msg"></div></div>`;
    document.body.appendChild(box);
    const msg = box.querySelector(".bkv-msg");
    const show = (t) => { msg.hidden = false; msg.innerHTML = t; };
    const close = () => box.remove();
    box.addEventListener("click", (e) => { if (e.target === box && !busy) close(); });
    let busy = true;
    show(ring(1, tt("तैयारी…", "starting…")));
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    infoRef = mkInfo(); modeRef = mode; pdfCache = null;
    await handFonts();
    pagesRef = opt.rep ? buildSection(rep, infoRef) : mode === "brief" && rep.querySelector(".saral-src") ? buildSaral(rep, infoRef) : build(rep, mode, infoRef);
    handJitter(pagesRef);
    if (window.Paramparik) pagesRef.forEach((pg) => window.Paramparik.apply(pg));
    viewer = box;
    await downloadPdf();
    busy = false;
    const m2 = box.querySelector(".bkv-msg");
    if (m2 && !m2.querySelector(".bkv-okx")) m2.insertAdjacentHTML("beforeend", `<div class="bkv-msg-acts"><button type="button" class="ghost bkv-okx">✕ ${tt("बंद करें", "Close")}</button></div>`);
    const x = box.querySelector(".bkv-okx");
    if (x) x.onclick = close;
    viewer = null;
  }

  // ---------- सार्वजनिक ----------
  async function open(mode) {
    const rep = document.getElementById("report");
    if (!rep || rep.hidden) return;
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    const name = (rep.querySelector(".person h2") || {}).textContent || "";
    const info = { name };
    await handFonts();
    const pages = build(rep, mode, info);
    handJitter(pages);
    openViewer(pages, info, mode);
  }
  window.KundliBook = { open, build, buildPlain, buildSection, downloadPdf, download: downloadDirect };
})();
