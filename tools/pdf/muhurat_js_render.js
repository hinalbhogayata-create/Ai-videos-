    /*npdf-r*/(function () {
      const act = out.querySelector(".res-act"); if (!act) return;
      const b = document.createElement("button"); b.className = "btn sm pdfb"; b.type = "button"; b.textContent = "📄 PDF"; act.prepend(b); if (window.NPDF && NPDF.dual) NPDF.dual(b);
      const pm = document.createElement("p"); pm.className = "pmsg"; out.querySelector(".res-head").after(pm);
      b.addEventListener("click", async () => {
        if (b.disabled || !window.NPDF) return; b.disabled = true;
        const H = NPDF.h, strip = (s) => String(s).replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim(), td = new Date();
        const EN = window.NPDF && NPDF.isEn && NPDF.isEn(), nmT = EN ? T.en : tileName(T), title = EN ? T.en + " Muhurat" : /मुहूर्त/.test(nmT) ? nmT : nmT + " मुहूर्त";
        const blocks = [H.meta([["कार्य", nmT], ["व्यक्ति", names], ["स्थान", loc.name], ["समय-क्षेत्र", z], ["अवधि", strip(plan.txt)], ["गणना तिथि", td.getDate() + "-" + (td.getMonth() + 1) + "-" + td.getFullYear()]]),
          H.sum([[res.length, "पंचांग-शुद्ध दिन"]].concat(nP ? [[good.length, "व्यक्तिगत बल भी अनुकूल"]] : [], [[best.length, "सर्वश्रेष्ठ मुहूर्त"]])),
          H.h2("⭐ सर्वश्रेष्ठ मुहूर्त", "#b8862b")];
        best.forEach((x) => {
          const col = x.out ? "#6a1b9a" : x.r.grade === "uttam" ? "#1f7a45" : "#b26a00";
          blocks.push(`<div class="pi" style="--lc:${col}"><div class="dt"><div class="dn"><b>${x.d}</b><span>${MONTH[x.m - 1]} ${x.y}</span><span>${VAAR[x.r.di.wd]}</span></div><div>` +
            `<div class="nph"><b>${hinduDate(x)}</b><span class="npb">${x.out ? "कुल-परम्परा" : x.pref ? "शास्त्रोक्त दिन" : x.r.grade === "uttam" ? "उत्तम" : "मध्यम"}</span></div>` +
            `<p class="best">⭐ सर्वोत्तम समय: ${bestLine(x)}</p><p>सम्पूर्ण शुभ अवधि: ${x.r.wins.map((w) => tm(w.start, z) + "–" + tmD(w.end, z, x.r.di.rise)).join(", ")}</p>` +
            (x.bal.length ? `<p><small>${x.bal.map((q) => strip(balaText(q.b, q.who))).join(" | ")}</small></p>` : "") + `</div></div></div>`);
        });
        const rowsOf = (list) => list.map((x) => [`<b>${x.d} ${MONTH[x.m - 1]} ${x.y}</b><br><small>${VAAR[x.r.di.wd]}</small>`, `<small>${hinduDate(x)}</small>`, `${tm(x.b.s, z)} – ${tmD(x.b.e, z, x.r.di.rise)}`, x.r.grade === "uttam" ? "उत्तम" : "मध्यम"]);
        if (others.length) { blocks.push(H.h2("अन्य शुभ दिन", "#7a1520")); const r = rowsOf(others); for (let i = 0; i < r.length; i += 8) blocks.push(H.table(["दिनांक", "तिथि · नक्षत्र", "सर्वोत्तम समय", "श्रेणी"], r.slice(i, i + 8))); }
        if (window.__PD) blocks.push(...window.__PD.blocks(T.id, plan.ranges.map((r) => [iso(ymd(r.from)), iso(ymd(r.to))]), res.map((x) => iso([x.y, x.m, x.d])), H));
        blocks.push(H.note("<b>आधार:</b> " + H.esc(SRC[WHO[T.id]] || SRC[T.id] || "मुहूर्त चिन्तामणि") + "। गणना निरयण (लाहिड़ी अयनांश), कार्य-स्थल के सूर्योदय से। सर्वोत्तम समय = ग्रंथोक्त उत्तम लग्न + शुभ / अमृत / लाभ चौघड़िया। अन्तिम निर्णय आचार्य कुल-परम्परा देखकर करें।"));
        const fnm = (nmT + " " + (names || "")).trim().replace(/[^\wऀ-ॿ]+/g, "-").slice(0, 50), ds = td.getFullYear() + String(td.getMonth() + 1).padStart(2, "0") + String(td.getDate()).padStart(2, "0");
        try { await NPDF.make({ title, sub: (EN ? "Auspicious Muhurat Sheet" : "शुभ मुहूर्त पत्रक · Auspicious Muhurat") + (names ? " · " + names : ""), blocks, filename: `Muhurat-${fnm}-${ds}.pdf`, msg: pm }); } catch (e) { /* message shown */ } finally { b.disabled = false; }
      });
    })();/*/npdf-r*/
