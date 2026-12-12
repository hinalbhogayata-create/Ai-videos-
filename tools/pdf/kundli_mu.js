    /*npdf-k*/(function () {
      const cp = $("muCopy"); if (!cp || !window.NPDF || !sel.type) return;
      const T = M.byId[sel.type], m = sel.month, list = (last.data[T.id] || {})[m] || []; if (!list.length) return;
      const b = document.createElement("button"); b.type = "button"; b.className = cp.className; b.textContent = "📄 PDF"; b.style.marginLeft = "6px"; cp.after(b);
      const pm = document.createElement("p"); pm.className = "note"; b.parentNode.after(pm);
      const tFull = (t) => (t === 30 ? tt("अमावस्या", "Amavasya") : (t <= 15 ? tt("शुक्ल ", "Shukla ") : tt("कृष्ण ", "Krishna ")) + L2(TITHI[(t - 1) % 15]));
      const strip = (s) => String(s).replace(/<sup>\+1<\/sup>/g, " (+1)").replace(/<[^>]+>/g, "");
      b.addEventListener("click", async () => {
        if (b.disabled) return; b.disabled = true;
        const H = NPDF.h, td = new Date(), nu = list.filter((r) => r.grade === "uttam").length;
        const blocks = [H.meta([[tt("कार्य", "Work"), tt(T.hi, T.en)], [tt("मास", "Month"), L2(GM[m - 1]) + " " + last.year], [tt("स्थान", "Place"), last.placeName], [tt("गणना तिथि", "Prepared on"), td.getDate() + "-" + (td.getMonth() + 1) + "-" + td.getFullYear()]]),
          H.sum([[list.length, tt("शुभ दिन", "Auspicious days")]].concat(nu ? [[nu, tt("उत्तम", "Best")]] : [])), H.h2(tt("⭐ शुभ मुहूर्त", "⭐ Auspicious muhurtas"), "#b8862b")];
        for (const r of list) {
          const di = r.di, w0 = r.wins[0], ms = M.lunarMonth(di.rise), pu = w0.t > 15 ? (ms.idx + 1) % 12 : ms.idx, col = r.grade === "uttam" ? "#1f7a45" : "#b26a00";
          blocks.push(`<div class="pi" style="--lc:${col}"><div class="dt"><div class="dn"><b>${di.d}</b><span>${L2(GM[m - 1])} ${last.year}</span><span>${L2(VAAR[di.wd])}</span></div><div>` +
            `<div class="nph"><b>${tFull(w0.t)} · ${J.NAKSHATRA[w0.nk]} ${tt("नक्षत्र", "nakshatra")}</b><span class="npb">${r.grade === "uttam" ? tt("उत्तम", "Best") : tt("मध्यम", "Medium")}</span></div>` +
            `<p>📅 <b>${L2(MASA[ms.idx])}${ms.adhika ? tt(" (अधिक)", " (adhika)") : ""} ${tt("मास (अमान्त)", "(amanta)")} / ${L2(MASA[pu])} ${tt("मास (पूर्णिमान्त)", "(purnimanta)")}</b></p>` +
            `<p class="best">⭐ ${tt("शुभ समय", "Auspicious time")}: ${r.wins.map((w) => strip(fmtT(w.start, di)) + " – " + strip(fmtT(w.end, di))).join(", ")}</p></div></div></div>`);
        }
        blocks.push(H.note(tt("<b>आधार:</b> मुहूर्त चिन्तामणि आदि ग्रंथ। समय स्थान के स्थानीय समय में (+1 = अगले दिन)। अन्तिम निर्णय आचार्य कुल-परम्परा देखकर करें।", "<b>Basis:</b> Muhurta Chintamani and other texts. Times are local (+1 = next day). Final decision by the Acharya.")));
        const title = tt(T.hi, T.en) + (/मुहूर्त|uhurt/.test(tt(T.hi, T.en)) ? "" : tt(" मुहूर्त", " Muhurta"));
        try { await NPDF.make({ title, sub: tt("शुभ मुहूर्त पत्रक", "Auspicious Muhurta") + " · " + L2(GM[m - 1]) + " " + last.year + " · " + last.placeName, blocks, filename: `Muhurat-${T.en.replace(/[^\w]+/g, "-")}-${last.year}-${String(m).padStart(2, "0")}.pdf`, msg: pm }); } catch (e) { /* message shown */ } finally { b.disabled = false; }
      });
    })();/*/npdf-k*/
