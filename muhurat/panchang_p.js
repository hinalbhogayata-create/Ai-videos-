/* 📖 छपे पंचांग की तारीखें — मुहूर्त पोर्टल में (गृहप्रवेश, भूमिपूजन / खात, देव प्रतिष्ठा)
   • नियति की अपनी गणना वैसी ही चलती है; पंचांग की तारीख केवल अपनी तारीख पर (चुनी अवधि के भीतर) दिखती है।
   • देव प्रतिष्ठा: नियति गणना नहीं — केवल पंचांग में छपी तारीखें (आने वाली)।
   डेटा: panchang_dates.js (window.PANCHANG_DATES) */
(function () {
  "use strict";
  const D = window.PANCHANG_DATES; if (!D) return;
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const MON = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितम्बर", "अक्टूबर", "नवम्बर", "दिसम्बर"];
  const VAAR = ["रविवार", "सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार"];
  const pad = (n) => String(n).padStart(2, "0");
  const todayIso = () => { const t = new Date(); return `${t.getFullYear()}-${pad(t.getMonth() + 1)}-${pad(t.getDate())}`; };
  const parts = (d) => { const [y, m, dd] = d.split("-").map(Number); return { y, m, d: dd, w: VAAR[new Date(Date.UTC(y, m - 1, dd)).getUTCDay()] }; };
  const dLong = (d) => { const p = parts(d); return `${p.d} ${MON[p.m - 1]} ${p.y}, ${p.w}`; };
  const SRC = D.src;

  const css = document.createElement("style");
  css.textContent = `.pd-note{margin:0 0 8px;padding:7px 10px;border-radius:10px;background:#fff6dc;border:1px solid #ecd28f;font-size:14px;line-height:1.45;color:#3a2414}
  .pd-sec{margin:14px 0;border:1.5px solid #ecd28f;border-radius:14px;background:#fffdf6;padding:4px 12px 10px}.pd-sec>summary{cursor:pointer;padding:9px 0;font-weight:700;color:#7a1520;font-size:16px}
  .pd-t{width:100%;border-collapse:collapse;font-size:14px}.pd-t th{background:#7a1520;color:#fff;text-align:left;padding:6px 8px;font-weight:600}.pd-t td{border-bottom:1px solid #ead9b9;padding:6px 8px;vertical-align:top}.pd-t tr:nth-child(even) td{background:#fdf8ee}
  .pd-ok{display:inline-block;padding:1px 8px;border-radius:10px;background:#1f7a45;color:#fff;font-size:12px;white-space:nowrap}.pd-no{display:inline-block;padding:1px 8px;border-radius:10px;background:#eee3cf;color:#6a4a32;font-size:12px;white-space:nowrap}
  .pd-gap{margin:8px 0 0;padding-left:18px;font-size:13px;color:#6a4a32}.pd-src{font-size:12.5px;color:#8a6a4a;margin:6px 0 0}
  .pd-chips{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 12px}.pd-chips button{all:unset;cursor:pointer;padding:7px 14px;border-radius:999px;border:1.5px solid #d9ad3c;background:#fff;color:#7a1520;font-weight:600;font-size:14px;touch-action:manipulation}.pd-chips button.on{background:#7a1520;color:#fff;border-color:#7a1520}
  .pd-m{margin:14px 0 6px;color:#7a1520;font-size:17px}`;
  document.head.appendChild(css);

  const noteHtml = (r) => `<p class="pd-note">📖 <b>${esc(SRC)} में भी छपा:</b> वि.सं. ${r.vs} · ${esc(r.m)} ${esc(r.t)} · ${esc(r.nk)} · <b>${esc(r.w)}</b> <small>(गुजरात समय)</small>${r.g ? ` · <b>${esc(r.g)}</b>` : ""}${r.x ? `<br><small>ℹ️ ${esc(r.x)}</small>` : ""}</p>`;
  const rowCells = (r, set, withG) => [`<b>${dLong(r.d)}</b>`, `वि.सं. ${r.vs} · ${esc(r.m)} ${esc(r.t)}<br><small>${esc(r.nk)} नक्षत्र${withG && r.g ? " · " + esc(r.g) : ""}</small>${r.x ? `<br><small>ℹ️ ${esc(r.x)}</small>` : ""}`, esc(r.w)].concat(set ? [set.has(r.d) ? `<span class="pd-ok">✅ नियति गणना में भी</span>` : `<span class="pd-no">केवल पंचांग में</span>`] : []);
  const tableHtml = (rows, set, withG) => `<table class="pd-t"><thead><tr><th>दिनांक</th><th>पंचांग विवरण</th><th>समय (गुजरात)</th>${set ? "<th>नियति</th>" : ""}</tr></thead><tbody>${rows.map((r) => `<tr>${rowCells(r, set, withG).map((c) => `<td>${c}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
  const inRange = (id, ranges) => { const t = D.types[id]; return t ? t.rows.filter((r) => ranges.some(([a, b]) => r.d >= a && r.d <= b)) : []; };
  const span = (t) => `${dLong(t.rows[0].d).split(",")[0]} से ${dLong(t.rows[t.rows.length - 1].d).split(",")[0]}`;

  // मुहूर्त परिणाम के बाद: कार्ड पर टिप्पणी + इस अवधि की पंचांग तारीखें
  function after(T, out, resIsos, bestIsos, ranges) {
    const t = T && D.types[T.id]; if (!t || !out) return;
    const cards = out.querySelectorAll(".mcs .mc");
    (bestIsos || []).forEach((d, i) => { const r = t.rows.find((x) => x.d === d), c = cards[i] && cards[i].querySelector(".mc-body"); if (r && c) c.insertAdjacentHTML("afterbegin", noteHtml(r)); });
    const rs = inRange(T.id, ranges), set = new Set(resIsos || []);
    const body = rs.length ? tableHtml(rs, set, false) : `<p class="pd-src">इस अवधि में ${esc(SRC)} की कोई ${esc(t.hi)} तारीख नहीं। पंचांग में ${span(t)} तक की तारीखें हैं — "तारीख़ से तारीख़ तक" से वह अवधि चुनें।</p>`;
    const html = `<details class="pd-sec"><summary>📖 ${esc(SRC)} — ${esc(t.hi)} की तारीखें इस अवधि में (${rs.length})</summary>${body}
      <ul class="pd-gap">${t.gaps.map((g) => `<li>${esc(g)}</li>`).join("")}</ul>
      <p class="pd-src">समय गुजरात (भारत) के सूर्योदय अनुसार। "✅ नियति गणना में भी" = वही दिन नियति की गणना में भी शुभ आया। नियति की गणना ऊपर वैसी ही है।</p></details>`;
    const card = out.querySelector(".card") || out, anchor = card.querySelector("details.padd") || card.querySelector("p.note");
    if (anchor) anchor.insertAdjacentHTML("beforebegin", html); else card.insertAdjacentHTML("beforeend", html);
  }
  // PDF के लिए
  function blocks(id, ranges, resIsos, H) {
    const t = D.types[id]; if (!t) return [];
    const rs = inRange(id, ranges); if (!rs.length) return [];
    const set = new Set(resIsos || []), out = [H.h2("📖 " + SRC + " — " + t.hi, "#7a1520")];
    for (let i = 0; i < rs.length; i += 8) out.push(H.table(["दिनांक", "पंचांग विवरण", "समय (गुजरात)", "नियति"], rs.slice(i, i + 8).map((r) => rowCells(r, set, false))));
    out.push(H.note(t.gaps.map(esc).join(" · ")));
    return out;
  }
  window.__PD = { after, blocks };

  // ---------- 🛕 देव प्रतिष्ठा (पंचांग अनुसार) ----------
  const P = D.types.pratishtha, grid = $("typeGrid");
  if (!P || !grid) return;
  const tiles = grid.querySelectorAll(".tiles"), host = tiles[tiles.length - 1];
  if (!host || grid.querySelector('[data-pd="pratishtha"]')) return;
  host.insertAdjacentHTML("beforeend", `<button type="button" class="tile" data-pd="pratishtha"><span class="ti">🛕</span><b>देव प्रतिष्ठा</b><small>Deva Pratishtha · पंचांग अनुसार</small></button>`);
  const GS = ["सभी", ...[...new Set(P.rows.map((r) => r.g))]];
  let gSel = "सभी", showOld = false;
  function list() {
    const t0 = todayIso();
    return P.rows.filter((r) => (showOld || r.d >= t0) && (gSel === "सभी" || r.g === gSel));
  }
  function groupsHtml(rows) {
    let h = "", key = "";
    for (const r of rows) {
      const k = `वि.सं. ${r.vs} · ${r.m} मास · ${r.g}`;
      if (k !== key) { if (key) h += "</tbody></table>"; key = k; h += `<h3 class="pd-m">${esc(k)}</h3><table class="pd-t"><thead><tr><th>दिनांक</th><th>तिथि · नक्षत्र</th><th>समय (गुजरात)</th></tr></thead><tbody>`; }
      h += `<tr><td><b>${dLong(r.d)}</b></td><td>${esc(r.t)}<br><small>${esc(r.nk)} नक्षत्र</small>${r.x ? `<br><small>ℹ️ ${esc(r.x)}</small>` : ""}</td><td>${esc(r.w)}</td></tr>`;
    }
    return h ? h + "</tbody></table>" : `<p class="pd-src">कोई आने वाली तारीख नहीं।</p>`;
  }
  function draw() {
    const rows = list(), box = $("mOut");
    box.innerHTML = `<section class="card"><h2><span class="step">🛕</span> देव प्रतिष्ठा — पंचांग अनुसार <small>Deva Pratishtha dates from the printed panchang</small></h2>
      <p>${esc(SRC)} (पृ. 140–141) में छपी <b>मूर्ति / देव प्रतिष्ठा</b> की तारीखें। किस देवता के लिए — नीचे चुनें।</p>
      <div class="pd-chips">${GS.map((g) => `<button type="button" data-g="${esc(g)}" class="${g === gSel ? "on" : ""}">${esc(g)}</button>`).join("")}</div>
      <label class="check"><input type="checkbox" id="pdOld"${showOld ? " checked" : ""}> बीती तारीखें भी दिखाएँ</label>
      <div class="pdfrow res-act"><button type="button" class="btn sm pdfb" id="pdPdf">📄 PDF</button></div><p class="pmsg" id="pdPm"></p>
      <p><b>${rows.length}</b> तारीखें</p>${groupsHtml(rows)}
      <ul class="pd-gap">${P.gaps.map((g) => `<li>${esc(g)}</li>`).join("")}</ul>
      <p class="pd-src">समय गुजरात (भारत) के सूर्योदय अनुसार। प्रतिष्ठा के दिन यजमान का चन्द्र-बल व स्थान अनुसार लग्न आचार्य अलग से देखें।</p></section>`;
    box.querySelectorAll(".pd-chips button").forEach((b) => b.addEventListener("click", () => { gSel = b.dataset.g; draw(); }));
    $("pdOld").addEventListener("change", (e) => { showOld = e.target.checked; draw(); });
    $("pdPdf").addEventListener("click", async () => {
      const b = $("pdPdf"); if (!window.NPDF || b.disabled) return; b.disabled = true;
      const H = NPDF.h, bl = [H.note(esc(SRC) + " — पंचांग में छपी देव प्रतिष्ठा की तारीखें" + (gSel !== "सभी" ? " (" + esc(gSel) + ")" : "") + "। समय गुजरात (भारत) के अनुसार।")];
      const w = document.createElement("div"); w.innerHTML = groupsHtml(rows); const ch = [...w.children];
      for (let i = 0; i < ch.length; i += 2) bl.push("<div>" + ch[i].outerHTML.replace('class="pd-m"', 'style="margin:10px 0 4px;color:#7a1520;font-size:18px"').replace(/class="pd-t"/, 'class="tb"') + (ch[i + 1] ? ch[i + 1].outerHTML.replace('class="pd-t"', 'class="tb"') : "") + "</div>");
      bl.push(H.note(P.gaps.map(esc).join(" · ")));
      try { await NPDF.make({ title: "देव प्रतिष्ठा मुहूर्त", sub: "पंचांग अनुसार · वि.सं. 2083–2084", blocks: bl, filename: "Pratishtha-Muhurat-Panchang.pdf", msg: $("pdPm") }); } catch (e) { /* shown */ } finally { b.disabled = false; }
    });
    if (window.NPDF && NPDF.dual) NPDF.dual($("pdPdf"));
  }
  grid.querySelector('[data-pd="pratishtha"]').addEventListener("click", (e) => {
    grid.querySelectorAll(".tile").forEach((b) => b.classList.toggle("sel", b === e.currentTarget));
    ["s2", "s3"].forEach((id) => { if ($(id)) $(id).hidden = true; });
    draw(); $("mOut").scrollIntoView({ behavior: "smooth", block: "start" });
  });
})();
