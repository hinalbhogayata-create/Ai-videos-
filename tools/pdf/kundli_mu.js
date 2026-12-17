    /*npdf-k*/(function () {
      if (!sel.type || !M.byId[sel.type] || !M.byId[sel.type].calc || !last) return;
      const T = M.byId[sel.type], EN = !!(window.I18N && window.I18N.lang === "en");
      const PL = EN ? last.placeName.replace(/\s*\([^)]*[ऀ-ॿ][^)]*\)/g, "").trim() : last.placeName;
      const tFull = (t) => (t === 30 ? tt("अमावस्या", "Amavasya") : (t <= 15 ? tt("शुक्ल ", "Shukla ") : tt("कृष्ण ", "Krishna ")) + L2(TITHI[(t - 1) % 15]));
      const strip = (s) => String(s).replace(/<sup>\+1<\/sup>/g, " (+1)").replace(/<[^>]+>/g, "");
      const iso = (dt) => dt.toISOString().slice(0, 10), dOf = (v) => { const [y, m, d] = v.split("-").map(Number); return new Date(Date.UTC(y, m - 1, d)); };
      const dLbl = (dt) => dt.getUTCDate() + " " + L2(GM[dt.getUTCMonth()]) + " " + dt.getUTCFullYear();
      if (!document.getElementById("npdfKcss")) { const st = document.createElement("style"); st.id = "npdfKcss"; st.textContent = ".mu-range{border:1.5px solid #d9ad3c;background:linear-gradient(110deg,#fff8e7,#fdeec8)}.mu-rg{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0}.mu-rg label{display:flex;flex-direction:column;gap:4px;font-weight:600}.mu-rg input{font:inherit;padding:8px 10px;border-radius:10px;border:1px solid #d9c49a;background:#fff}.mu-qk{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:2px 0 10px;font-size:13px}.mu-qk button{all:unset;cursor:pointer;padding:5px 12px;border-radius:999px;background:#7a1520;color:#fff;font-weight:600;font-size:13px;touch-action:manipulation}.mu-rbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}.mu-range .mu-date .w{display:block}"; document.head.appendChild(st); }

      async function mkPdf(list, label, pm, btn) {
        if (btn.disabled || !window.NPDF) return; btn.disabled = true;
        const H = NPDF.h, td = new Date(), nu = list.filter((r) => r.grade === "uttam").length;
        const blocks = [H.meta([[tt("कार्य", "Work"), tt(T.hi, T.en)], [tt("अवधि", "Period"), label], [tt("स्थान", "Place"), PL], [tt("गणना तिथि", "Prepared on"), td.getDate() + "-" + (td.getMonth() + 1) + "-" + td.getFullYear()]]),
          H.sum([[list.length, tt("शुभ दिन", "Auspicious days")]].concat(nu ? [[nu, tt("उत्तम", "Best")]] : [])), H.h2(tt("⭐ शुभ मुहूर्त", "⭐ Auspicious muhurtas"), "#b8862b")];
        for (const r of list) {
          const di = r.di, w0 = r.wins[0], ms = M.lunarMonth(di.rise), pu = w0.t > 15 ? (ms.idx + 1) % 12 : ms.idx, col = r.grade === "uttam" ? "#1f7a45" : "#b26a00";
          blocks.push(`<div class="pi" style="--lc:${col}"><div class="dt"><div class="dn"><b>${di.d}</b><span>${EN ? GM[di.m - 1][1].slice(0, 3) : GM[di.m - 1][0]} ${di.y}</span><span>${L2(VAAR[di.wd])}</span></div><div>` +
            `<div class="nph"><b>${tFull(w0.t)} · ${J.NAKSHATRA[w0.nk]} ${tt("नक्षत्र", "nakshatra")}</b><span class="npb">${r.grade === "uttam" ? tt("उत्तम", "Best") : tt("मध्यम", "Medium")}</span></div>` +
            `<p>📅 <b>${L2(MASA[ms.idx])}${ms.adhika ? tt(" (अधिक)", " (adhika)") : ""} ${tt("मास (अमान्त)", "(amanta)")} / ${L2(MASA[pu])} ${tt("मास (पूर्णिमान्त)", "(purnimanta)")}</b></p>` +
            `<p class="best">⭐ ${tt("शुभ समय", "Auspicious time")}: ${r.wins.map((w) => strip(fmtT(w.start, di)) + " – " + strip(fmtT(w.end, di))).join(", ")}</p></div></div></div>`);
        }
        blocks.push(H.note(tt("<b>आधार:</b> मुहूर्त चिन्तामणि आदि ग्रंथ। समय स्थान के स्थानीय समय में (+1 = अगले दिन)। अन्तिम निर्णय आचार्य कुल-परम्परा देखकर करें।", "<b>Basis:</b> Muhurta Chintamani and other texts. Times are local (+1 = next day). Final decision by the Acharya.")));
        const title = tt(T.hi, T.en) + (/मुहूर्त|uhurt/.test(tt(T.hi, T.en)) ? "" : tt(" मुहूर्त", " Muhurta"));
        try { await NPDF.make({ title, sub: tt("शुभ मुहूर्त पत्रक", "Auspicious Muhurta") + " · " + label + " · " + PL, blocks, en: EN, filename: `Muhurat-${T.en.replace(/[^\w]+/g, "-")}-${label.replace(/[^\wऀ-ॿ]+/g, "-")}.pdf`.replace(/-+/g, "-"), msg: pm }); } catch (e) { /* message shown */ } finally { btn.disabled = false; }
      }

      // 1) PDF of the month list
      const cp = $("muCopy"), ml = (last.data[T.id] || {})[sel.month] || [];
      if (cp && ml.length) {
        const b = document.createElement("button"); b.type = "button"; b.className = cp.className; b.textContent = "📄 PDF"; b.style.marginLeft = "6px"; cp.after(b); if (window.NPDF && NPDF.dual && !(window.I18N && window.I18N.lang === "en")) NPDF.dual(b);
        const pm = document.createElement("p"); pm.className = "note"; b.parentNode.after(pm);
        b.addEventListener("click", () => mkPdf(ml, L2(GM[sel.month - 1]) + " " + last.year, pm, b));
      }

      // 2) from date – to date
      const anchor = $("muList"); if (!anchor) return;
      const KR = window.__muRange || (window.__muRange = (() => { const t0 = new Date(); const f = new Date(Date.UTC(t0.getFullYear(), t0.getMonth(), t0.getDate())); return { f: iso(f), t: iso(new Date(f.getTime() + 60 * 864e5)) }; })());
      const box = document.createElement("section"); box.className = "card mu-range"; box.id = "muRange";
      box.innerHTML = `<h2>📅 ${tt("तारीख़ से तारीख़ तक मुहूर्त", "Muhurta between two dates")} — ${T.ic} ${tt(T.hi, T.en)}</h2>
        <div class="mu-rg"><label>${tt("कब से", "From")}<input type="date" id="kF" value="${KR.f}"></label><label>${tt("कब तक", "To")}<input type="date" id="kT" value="${KR.t}"></label></div>
        <div class="mu-qk"><span>${tt("झट से चुनें:", "Quick:")}</span>${[1, 2, 3, 6].map((n) => `<button type="button" data-mo="${n}">${n} ${tt("मास", n > 1 ? "months" : "month")}</button>`).join("")}</div>
        <button type="button" class="primary" id="kGo">🪔 ${tt("इन तारीख़ों के मुहूर्त देखें", "Show muhurtas for these dates")}</button><div id="kOut"></div>`;
      anchor.parentNode.insertBefore(box, anchor);
      box.querySelectorAll(".mu-qk button").forEach((b) => b.addEventListener("click", () => { const f = $("kF").value ? dOf($("kF").value) : new Date(); if (!$("kF").value) $("kF").value = iso(f); const d = new Date(f.getTime()); d.setUTCMonth(d.getUTCMonth() + +b.dataset.mo); $("kT").value = iso(d); }));
      const extra = window.__muRangeCache || (window.__muRangeCache = {});
      $("kGo").addEventListener("click", async () => {
        const out = $("kOut"); if (!$("kF").value || !$("kT").value) return;
        let f = dOf($("kF").value), t = dOf($("kT").value); if (t < f) { const x = f; f = t; t = x; }
        if (t - f > 400 * 864e5) t = new Date(f.getTime() + 400 * 864e5);
        KR.f = iso(f); KR.t = iso(t);
        out.innerHTML = `<p class="note">⏳ ${tt("गणना हो रही है…", "Calculating…")}</p>`;
        const need = {}; for (let d = new Date(f.getTime()); d <= t; d.setUTCMonth(d.getUTCMonth() + 1, 1)) (need[d.getUTCFullYear()] = need[d.getUTCFullYear()] || new Set()).add(d.getUTCMonth() + 1);
        need[t.getUTCFullYear()] = (need[t.getUTCFullYear()] || new Set()).add(t.getUTCMonth() + 1);
        const list = [];
        for (const y of Object.keys(need).map(Number).sort()) {
          for (const m of [...need[y]].sort((a, b) => a - b)) {
            let days;
            if (y === last.year) days = (last.data[T.id] || {})[m] || [];
            else {
              const key = `${y}|${m}|${last.loc.lat}|${last.loc.lon}|${last.loc.zone}|${M.tradition}`;
              if (!extra[key]) extra[key] = await M.scanYear(y, last.loc, null, [m]);
              days = (extra[key][T.id] || {})[m] || [];
            }
            for (const r of days) { const dt = Date.UTC(r.di.y, r.di.m - 1, r.di.d); if (dt >= f.getTime() && dt <= t.getTime()) list.push(r); }
          }
        }
        const p1 = person("m_n1", "m_r1", "m_nk1"), p2 = T.id === "vivah" ? person("m_n2", "m_r2") : null, label = dLbl(f) + " – " + dLbl(t);
        out.innerHTML = `<div class="mu-rbar"><b>${tt(`${list.length} शुभ दिन`, `${list.length} auspicious day(s)`)}</b> <span class="note">${label}</span>${list.length ? ` <button type="button" class="primary" id="kPdf">📄 PDF</button>` : ""}</div><p class="note" id="kMsg"></p>` +
          (list.length ? `<div class="mu-days">${list.map((r) => dayCard(T, r, p1, p2).replace('<span class="w">', `<span class="w">${tt(GMS[r.di.m - 1][0], GMS[r.di.m - 1][1])}</span><span class="w">`)).join("")}</div>` : `<p>${tt("इन तारीख़ों के बीच ग्रंथोक्त नियमों से कोई शुद्ध मुहूर्त नहीं मिला।", "No pure muhurta between these dates by the rules of the texts.")}</p>`);
        const kp = $("kPdf"); if (kp) kp.addEventListener("click", () => mkPdf(list, label, $("kMsg"), kp)); if (kp) if (window.NPDF && NPDF.dual && !(window.I18N && window.I18N.lang === "en")) NPDF.dual(kp);
      });
    })();/*/npdf-k*/
