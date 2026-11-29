/* bhut-ui.js — भूतकाल विचार: जन्म-विवरण से "अब तक क्या-क्या हुआ होगा" (हिन्दी / English) */
(function () {
  "use strict";
  const J = window.Jyotish, A = window.Astro;
  const $ = (id) => document.getElementById(id);
  const tt = (hi, en) => (window.I18N && window.I18N.lang === "en" ? en : hi);
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  if (!$("uForm") || !window.Jeevan) return;
  const place = window.PlaceSearch.bindPlace("u_");
  let last = null;
  function render(d) {
    const r = J.analyze(d), nowJd = A.dateToJd(new Date());
    const born = `${String(d.day).padStart(2, "0")}-${String(d.month).padStart(2, "0")}-${d.year}, ${String(d.hour).padStart(2, "0")}:${String(d.minute).padStart(2, "0")}`;
    $("bhutReport").innerHTML = `<section class="card person-card"><div class="person"><div class="pk">${tt("भूतकाल विचार", "Past events")}</div><h2>${esc(d.name)}</h2>
      <p>${d.gender === "F" ? tt("स्त्री", "Female") : tt("पुरुष", "Male")} · ${tt("जन्म", "Born")}: ${born} · ${esc(d.place || "")} · ${tt("लग्न", "Lagna")} ${J.RASHI[r.lagnaSign]} · ${tt("राशि", "Moon sign")} ${J.RASHI[r.moonSign]} · ${tt("नक्षत्र", "Nakshatra")} ${r.moonNk.name}</p></div></section>` + window.Jeevan.pastHtml(r, nowJd);
    $("bhutReport").insertAdjacentHTML("beforeend", `<div class="bhut-dl no-print"><button type="button" class="primary pdf-dl" id="bhutPdf">${window.Icon ? window.Icon("download") : ""} ${tt("भूतकाल PDF डाउनलोड", "Download past-events PDF")}</button></div>`);
    $("bhutPdf").onclick = () => window.KundliBook && window.KundliBook.download("brief", { rep: $("bhutReport"), title: tt("भूतकाल विचार", "Past events"), suffix: tt("भूतकाल", "Past") });
    $("bhutReport").hidden = false;
    $("bhutReport").scrollIntoView({ behavior: "smooth", block: "start" });
  }
  $("uForm").addEventListener("submit", (e) => {
    e.preventDefault();
    if (!place.ensure()) { const el = $("u_placeInfo"); el.innerHTML = tt("⚠️ जन्म स्थान चुनें।", "⚠️ Choose the place of birth."); el.hidden = false; return; }
    const [y, m, dd] = $("u_dob").value.split("-").map(Number), [hh, mm] = $("u_tob").value.split(":").map(Number);
    const d = { name: $("u_name").value.trim() || tt("जातक", "Native"), gender: $("u_gender").value, year: y, month: m, day: dd, hour: hh, minute: mm, lat: parseFloat($("u_lat").value), lon: parseFloat($("u_lon").value), tzOffsetMin: Math.round(parseFloat($("u_tz").value) * 60), place: $("u_place").value.trim() };
    if ([d.lat, d.lon, d.tzOffsetMin, y, hh].some(isNaN)) { const el = $("u_placeInfo"); el.innerHTML = tt("⚠️ तिथि, समय व स्थान भरें।", "⚠️ Fill in date, time and place."); el.hidden = false; return; }
    last = d; render(d);
  });
  if (window.I18N) window.I18N.onChange(() => { if (last) render(last); });
})();
