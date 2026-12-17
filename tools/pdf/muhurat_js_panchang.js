    /*npdf-p*/(function () {
      const bar = document.createElement("div"); bar.className = "pdfrow"; bar.innerHTML = `<button class="btn sm pdfb" type="button">📄 PDF</button><span class="pmsg"></span>`; box.prepend(bar); if (window.NPDF && NPDF.dual) NPDF.dual(bar.querySelector("button"));
      const b = bar.querySelector("button"), pm = bar.querySelector(".pmsg");
      b.addEventListener("click", async () => {
        if (b.disabled || !window.NPDF) return; b.disabled = true;
        const H = NPDF.h, ch = chogSegs(di);
        const rows = [["वार · Day", `<b>${VAAR[di.wd]}</b>`], ["तिथि · Tithi", seq(P.tithi, (v) => tithiName(v + 1))], ["नक्षत्र · Nakshatra", seq(P.nak, (v) => NAK[v])], ["योग · Yoga", seq(P.yoga, (v) => YOGA[v])], ["करण · Karana", seq(P.karana, karanaName)],
          ["चन्द्र राशि", seq(P.moonSign, (v) => RASHI[v])], ["सूर्य राशि", `<b>${RASHI[sunSign]}</b>`], ["मास", `<b>${MASA[lm.idx]}${lm.adhika ? " (अधिक)" : ""}</b> <small>अमान्त</small> · <b>${MASA[purn]}</b> <small>पूर्णिमान्त · ${krishna ? "कृष्ण" : "शुक्ल"} पक्ष</small>`],
          ["संवत", `<b>विक्रम ${vs}</b> · <small>शक ${vs - 135}</small>`], ["सूर्योदय / सूर्यास्त", `<b>🌅 ${tm(di.rise, z)}</b> · <b>🌇 ${tm(di.set, z)}</b>`],
          ["अभिजित मुहूर्त", di.wd === 3 ? "बुधवार को वर्ज्य" : `<b>${tm(mid - dayLen / 30, z)} – ${tm(mid + dayLen / 30, z)}</b>`], ["राहुकाल", `<b>${tm(di.rahu[0], z)} – ${tm(di.rahu[1], z)}</b>`], ["यमगण्ड · गुलिक", `यम ${seg(yama)} · गुलिक ${seg(gulika)}`]];
        const blocks = [H.meta([["स्थान", loc.name], ["दिनांक", dLabel(y, m, d, di.wd)], ["समय-क्षेत्र", z]]), H.h2("पंचांग", "#7a1520"), H.table(["विषय", "विवरण"], rows)];
        if (warn.length) blocks.push(H.note("⚠️ " + warn.join(" · ")));
        blocks.push(H.h2("चौघड़िया · दिन व रात्रि", "#b8862b"));
        const fl = (c) => CH_GOOD.includes(c.k) ? "✅" : c.k === "chal" ? "➖" : "❌";
        const cc = (c) => c ? [`${fl(c)} <b>${CH_HI[c.k]}</b>`, `${tm(c.s, z)} – ${tmD(c.e, z, di.rise)}`] : ["", ""];
        const dy = ch.filter((c) => !c.night), nt = ch.filter((c) => c.night);
        blocks.push(H.table(["☀️ दिन", "समय", "🌙 रात्रि", "समय"], Array.from({ length: Math.max(dy.length, nt.length) }, (_, i) => cc(dy[i]).concat(cc(nt[i])))));
        blocks.push(H.note("✅ शुभ (अमृत · शुभ · लाभ) · ➖ चल — मध्यम · ❌ अशुभ (उद्वेग · रोग · काल)"));
        if (good.length) { blocks.push(H.h2("आज के शुभ कार्य", "#1f7a45")); blocks.push(H.table(["कार्य", "शुभ समय", "श्रेणी"], good.map((x) => [`${x.T.ic} <b>${H.esc(x.T.hi)}</b>`, x.r.wins.map((w) => tm(w.start, z) + "–" + tm(w.end, z)).join(", "), x.r.grade === "uttam" ? "उत्तम" : "मध्यम"]))); }
        blocks.push(H.note("गणना निरयण (लाहिड़ी अयनांश), स्थान के सूर्योदय से · मुहूर्त चिन्तामणि अनुसार।"));
        try { await NPDF.make({ title: "दैनिक पंचांग", sub: "Panchang · " + dLabel(y, m, d, di.wd) + " · " + loc.name, blocks, filename: `Panchang-${y}${String(m).padStart(2, "0")}${String(d).padStart(2, "0")}.pdf`, msg: pm }); } catch (e) { /* */ } finally { b.disabled = false; }
      });
    })();/*/npdf-p*/
