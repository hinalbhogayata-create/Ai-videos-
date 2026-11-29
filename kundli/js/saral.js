/*
 * saral.js — "मुख्य बातें" सरल PDF: बड़े अक्षर, सरल शब्द, केवल मुख्य बातें।
 * app.js से सहायक मिलते हैं; यहाँ से छिपा HTML (.saral-src) बनता है जिसे book.js PDF में बदलता है।
 */
(function (root) {
  "use strict";
  const J = root.Jyotish;
  const L = (hi, en) => (root.I18N && root.I18N.lang === "en" ? en : hi);
  const G = (p) => J.GRAHA[p];
  const ORDN = (h) => L(`${h}वें`, J.ORD(h));

  // बारह भाव — सरल नाम व [अच्छा, मध्यम, कमज़ोर] फल
  const BH = () => [
    [L("शरीर, स्वभाव और स्वास्थ्य", "Body, nature and health"), L("शरीर स्वस्थ और मन में आत्मविश्वास रहेगा। लोग आपकी बात मानेंगे।", "Good health and self-confidence. People will value your word."), L("स्वास्थ्य सामान्य रहेगा। नियमित दिनचर्या और योग रखें।", "Average health. Keep a regular routine and yoga."), L("स्वास्थ्य पर ध्यान दें। थकान या बार-बार छोटी बीमारी हो सकती है।", "Look after health. Tiredness or frequent minor illness is possible.")],
    [L("धन, परिवार और वाणी", "Money, family and speech"), L("धन जमा होगा, परिवार का साथ मिलेगा, वाणी मीठी और प्रभावी।", "Money will be saved, family will support you, speech is sweet and effective."), L("धन आएगा पर खर्च भी होगा। बचत की आदत डालें।", "Money comes and goes. Build a habit of saving."), L("धन रुकने में कठिनाई। परिवार में बोल-चाल सोच-समझकर करें।", "Money is hard to hold. Speak thoughtfully within the family.")],
    [L("साहस, भाई-बहन और प्रयास", "Courage, siblings and effort"), L("साहस भरपूर, भाई-बहनों का सहयोग, अपने प्रयास से सफलता।", "Plenty of courage, support of siblings, success through your own effort."), L("मेहनत से काम बनेंगे; भाई-बहनों से सम्बन्ध सामान्य।", "Work gets done with effort; normal relations with siblings."), L("आलस्य से बचें; भाई-बहनों से मतभेद सम्भव।", "Avoid laziness; differences with siblings are possible.")],
    [L("माता, घर, वाहन और सुख", "Mother, home, vehicle and comfort"), L("माता का सुख, अपना घर और वाहन का योग, मन शान्त।", "Mother's love, own house and vehicle are indicated, a peaceful mind."), L("घर-वाहन का सुख समय के साथ मिलेगा।", "Home and vehicle comforts come with time."), L("घर या माता से जुड़ी चिन्ता; मन को शान्त रखने के उपाय करें।", "Worries about home or mother; do practices to calm the mind.")],
    [L("संतान, बुद्धि और पढ़ाई", "Children, intellect and studies"), L("तेज़ बुद्धि, पढ़ाई में सफलता, संतान से सुख।", "Sharp mind, success in studies, happiness from children."), L("पढ़ाई और संतान के विषय में सामान्य फल; मेहनत से अच्छा परिणाम।", "Average results in studies and children; effort brings good results."), L("पढ़ाई में रुकावट या संतान-सुख में देरी; गुरुवार का व्रत लाभकारी।", "Obstacles in studies or delay in children; Thursday fast helps.")],
    [L("रोग, शत्रु, कर्ज़ और नौकरी", "Illness, rivals, debt and service"), L("शत्रु और रोग आप पर हावी नहीं होंगे; नौकरी और प्रतियोगिता में जीत।", "Rivals and illness will not overpower you; success in jobs and competitions."), L("कभी-कभी विरोध या छोटी बीमारी; सावधानी से सब ठीक।", "Occasional opposition or minor illness; care keeps it fine."), L("कर्ज़ और विवाद से बचें; स्वास्थ्य की नियमित जाँच कराएँ।", "Avoid debt and disputes; get regular health check-ups.")],
    [L("विवाह, जीवनसाथी और साझेदारी", "Marriage, spouse and partnership"), L("जीवनसाथी अच्छा और सहयोगी; साझेदारी में लाभ।", "A good, supportive spouse; gains in partnership."), L("दाम्पत्य सामान्य; आपसी बातचीत से सुख बढ़ेगा।", "Ordinary married life; talking openly increases happiness."), L("विवाह में देरी या मतभेद सम्भव; धैर्य रखें, कुंडली मिलान ध्यान से करें।", "Delay or differences in marriage possible; be patient, match kundlis carefully.")],
    [L("आयु, अचानक घटनाएँ और गुप्त बातें", "Longevity, sudden events and hidden matters"), L("आयु अच्छी; अचानक लाभ या विरासत का योग।", "Good longevity; chances of sudden gain or inheritance."), L("जीवन में कुछ उतार-चढ़ाव; सावधानी से सब सम्भलेगा।", "Some ups and downs; care handles them."), L("अचानक बाधाओं से सावधान; वाहन धीरे चलाएँ, महामृत्युंजय जप लाभकारी।", "Beware of sudden obstacles; drive carefully, the Mahamrityunjaya mantra helps.")],
    [L("भाग्य, धर्म, पिता और गुरु", "Luck, religion, father and teachers"), L("भाग्य साथ देगा; पिता और गुरुजनों का आशीर्वाद।", "Luck will support you; blessings of father and teachers."), L("मेहनत के बाद भाग्य साथ देगा।", "Luck supports you after effort."), L("भाग्य देर से जागेगा; बड़ों का सम्मान और धर्म-कार्य करें।", "Luck awakens late; respect elders and do good deeds.")],
    [L("काम-धंधा, पद और मान-सम्मान", "Work, position and respect"), L("काम में उन्नति, अच्छा पद और समाज में सम्मान।", "Progress at work, a good position and respect in society."), L("काम में धीरे-धीरे उन्नति; लगन से स्थिरता।", "Gradual progress at work; dedication brings stability."), L("काम में बदलाव या संघर्ष; धैर्य और निरन्तर मेहनत से सफलता।", "Changes or struggle at work; patience and steady effort bring success.")],
    [L("आय, लाभ, मित्र और इच्छापूर्ति", "Income, gains, friends and wishes"), L("आय के कई साधन, मित्रों से लाभ, इच्छाएँ पूरी।", "Many sources of income, help from friends, wishes fulfilled."), L("आय ठीक-ठाक; इच्छाएँ समय से पूरी होंगी।", "Decent income; wishes come true in time."), L("आय में उतार-चढ़ाव; मित्रों पर आँख मूँदकर भरोसा न करें।", "Income fluctuates; don't trust friends blindly.")],
    [L("खर्च, विदेश, नींद और मोक्ष", "Expenses, foreign lands, sleep and spirituality"), L("खर्च अच्छे कामों में; विदेश यात्रा का लाभ; मन आध्यात्मिक।", "Spending on good causes; benefit from foreign travel; a spiritual mind."), L("खर्च सामान्य; बजट बनाकर चलें।", "Normal expenses; keep a budget."), L("खर्च अधिक, नींद कम; फिजूलखर्ची से बचें, ध्यान करें।", "High expenses, poor sleep; avoid waste, meditate.")],
  ];
  const sents = (t) => String(t || "").replace(/<[^>]+>/g, "").split(/[।.]\s*/).map((x) => x.trim()).filter(Boolean);
  const TECH = /का स्वामी|स्थित हैं|स्थित है|नीच|उच्च|मित्र राशि|शत्रु राशि|सम राशि|स्वराशि|मूलत्रिकोण|कारक|lord|is in the|are in the|occupy|debilitated|exalted|own sign|friendly|enemy sign|neutral sign|significator/i;
  const simple = (t, n) => { const a = sents(t).filter((s) => !TECH.test(s) && !/स्वामी|ruler|^lord/i.test(s) && s.length > 14).slice(0, n); return a.length ? a.join(L("। ", ". ")) + L("।", ".") : ""; };

  function html(r, h) {
    const FF = h.FF, tz = r.input.tzOffsetMin, P = r.planets, av = r.avakhada, cur = h.cur, nowJd = h.nowJd;
    const badge = (t) => `<span class="sb-badge" style="background:${t.color}">${t.label}</span>`;
    const out = [];
    // 1. एक नज़र में
    const sade = r.transit.sadeSati || r.transit.dhaiya;
    const tiles = [[L("लग्न", "Ascendant"), av.lagna], [L("राशि", "Moon sign"), av.rashi], [L("नक्षत्र", "Nakshatra"), av.nakshatra], [L("नाम अक्षर", "Name letter"), av.namAkshar],
      [L("चल रही दशा", "Current dasha"), cur ? `${G(cur.md.lord)} / ${G(cur.ad.lord)}` : "—"], [L("साढ़ेसाती/ढैय्या", "Sade Sati/Dhaiya"), sade ? L("चल रही है", "running") : L("नहीं", "no")]];
    out.push({ ck: "sum", t: L("आपकी कुंडली — एक नज़र में", "Your kundli at a glance"), body: `<div class="sb-tiles">${tiles.map(([a, b]) => `<div class="sb-tile"><small>${a}</small><b>${b}</b></div>`).join("")}</div><div class="sb-chart">${h.chart}</div>` });
    // 2. स्वभाव
    out.push({ ck: "vishesh", t: L("आपका स्वभाव", "Your nature"), body: `<div class="sb-card"><h3>${L("लग्न से", "From the ascendant")} (${av.lagna})</h3><p>${simple(String(FF.LAGNA[r.lagnaSign]).replace(/^[^:]*:\s*/, ""), 4)}</p></div><div class="sb-card"><h3>${L("मन — चन्द्र राशि से", "Mind — from the Moon sign")} (${av.rashi})</h3><p>${simple(String(FF.RASHI[r.moonSign]).replace(/^[^:]*:\s*/, ""), 3)}</p></div>` });
    // 3. बारह भाव
    const B = BH();
    const cards = r.houses.map((hs) => {
      const s = h.houseScore(r, hs.h), t = h.tier(s), k = s >= 52 ? 1 : s >= 40 ? 2 : 3;
      const rem = FF.REMEDY && FF.REMEDY[hs.lord];
      return `<div class="sb-bh" style="--bc:${t.color}"><div class="sb-no">${hs.h}</div><div class="sb-bt"><h3>${B[hs.h - 1][0]} ${badge(t)}</h3><p>${B[hs.h - 1][k]}</p>
        <p class="sb-small">${hs.occupants.length ? L(`इस भाव में ग्रह: <b>${hs.occupants.map(G).join(", ")}</b> · `, `Planets here: <b>${hs.occupants.map(G).join(", ")}</b> · `) : ""}${L(`स्वामी: <b>${G(hs.lord)}</b> (${ORDN(P[hs.lord].house)} भाव में)`, `Lord: <b>${G(hs.lord)}</b> (in the ${ORDN(P[hs.lord].house)} house)`)}</p>
        ${k === 3 && rem ? `<p class="sb-upay">${L("सरल उपाय", "Simple remedy")}: ${rem.vrat}</p>` : ""}</div></div>`;
    }).join("");
    out.push({ ck: "phala", t: L("बारह भाव — जीवन के बारह क्षेत्र", "The twelve houses — twelve areas of life"), body: `<p class="sb-lead">${L("हर भाव जीवन का एक क्षेत्र है। रंग से पहचानें:", "Each house is one area of life. Read by colour:")} ${badge(h.tier(70))} ${badge(h.tier(55))} ${badge(h.tier(45))} ${badge(h.tier(20))}</p>${cards}` });
    // 4. मुख्य क्षेत्र
    out.push({ ck: "saar", t: L("जीवन के मुख्य विषय", "Main matters of life"), body: h.areas.map((a) => { const t = h.tier(a.s); return `<div class="sb-card sb-area" style="--bc:${t.color}"><h3>${a.t} ${badge(t)}</h3><p>${simple(a.txt, 2) || (a.s >= 52 ? L("इस विषय में अच्छे फल मिलेंगे।", "Good results in this matter.") : a.s >= 40 ? L("इस विषय में सामान्य फल; मेहनत से सुधार।", "Average results; effort improves them.") : L("इस विषय में सावधानी और उपाय आवश्यक।", "Care and remedies are needed here."))}</p></div>`; }).join("") });
    // 5. दशा
    let dz = "";
    if (cur) {
      const pr = h.periodRating(r, cur.md.lord, cur.ad.lord);
      dz += `<div class="sb-card sb-now"><h3>${L("अभी का समय", "The present period")} ${badge({ label: pr.label, color: ["", "#b3261e", "#b8860b", "#2f7d4a", "#1f6b33"][pr.r] })}</h3><p>${L(`<b>${G(cur.md.lord)}</b> की महादशा में <b>${G(cur.ad.lord)}</b> की अन्तर्दशा — ${h.fmtDate(cur.ad.end, tz)} तक।`, `<b>${G(cur.ad.lord)}</b> antardasha in the <b>${G(cur.md.lord)}</b> mahadasha — until ${h.fmtDate(cur.ad.end, tz)}.`)}</p><p>${h.RATING_TEXT()[pr.r]}</p></div>`;
    }
    const rows = r.dasha.list.filter((md) => md.end > nowJd).slice(0, 5).map((md) => { const q = h.periodRating(r, md.lord, md.lord); const c = ["", "#b3261e", "#b8860b", "#2f7d4a", "#1f6b33"][q.r]; return `<tr${md.start <= nowJd ? ' class="now"' : ""}><td><b>${G(md.lord)}</b></td><td>${h.fmtDate(Math.max(md.start, nowJd), tz)} – ${h.fmtDate(md.end, tz)}</td><td>${L("आयु", "age")} ${Math.max(0, Math.floor((md.start - r.chart.jd) / J.YEAR_DAYS))}–${Math.floor((md.end - r.chart.jd) / J.YEAR_DAYS)}</td><td>${badge({ label: q.label, color: c })}</td></tr>`; }).join("");
    const good = [];
    for (const md of r.dasha.list) for (const ad of md.antar) if (ad.start > nowJd && good.length < 4 && h.periodRating(r, md.lord, ad.lord).r >= 3 && ad.start - nowJd < 25 * J.YEAR_DAYS) good.push(`<li><b>${h.fmtDate(ad.start, tz)} – ${h.fmtDate(ad.end, tz)}</b> (${G(md.lord)}–${G(ad.lord)})</li>`);
    dz += `<h3 class="sb-h3">${L("आने वाली महादशाएँ", "Coming mahadashas")}</h3><table class="sb-t"><thead><tr><th>${L("ग्रह", "Planet")}</th><th>${L("कब से कब", "From – to")}</th><th>${L("आयु", "Age")}</th><th>${L("कैसा समय", "Quality")}</th></tr></thead><tbody>${rows}</tbody></table>`;
    if (good.length) dz += `<div class="sb-card" style="--bc:#2f7d4a"><h3>${L("आगे का शुभ समय", "Good times ahead")}</h3><ul class="sb-ul">${good.join("")}</ul></div>`;
    out.push({ ck: "dasha", t: L("दशा — अभी और आगे", "Dasha — now and ahead"), body: dz });
    // 6. योग व दोष
    const Y = root.YogDosh.yogaCards(r, nowJd).slice(0, 6);
    const D = h.DR.filter((d) => d.result.status === "present" || d.result.status === "partial");
    out.push({ ck: "dosha", t: L("शुभ योग और दोष", "Good yogas and doshas"), body: `<div class="sb-card" style="--bc:#2f7d4a"><h3>${L("आपकी कुंडली के शुभ योग", "Good yogas in your chart")}</h3>${Y.length ? `<ul class="sb-ul">${Y.map((y) => `<li><b>${y.name.replace(/\s*\(.*\)/, "")}</b>${simple(y.text, 1) ? ` — ${simple(y.text, 1)}` : ""}</li>`).join("")}</ul>` : `<p>${L("विशेष योग नहीं — परिश्रम से उन्नति।", "No special yoga — progress through effort.")}</p>`}</div>
      <div class="sb-card" style="--bc:${D.length ? "#b3261e" : "#2f7d4a"}"><h3>${L("दोष", "Doshas")}</h3>${D.length ? `<ul class="sb-ul">${D.map((d) => `<li><b>${d.name.replace(/\s*\(.*\)/, "")}</b>${d.result.status === "partial" ? L(" (आंशिक)", " (partial)") : ""} — ${d.effect || ""}${L("।", ".")}<br><span class="sb-upay">${L("उपाय", "Remedy")}: ${d.needText}</span></li>`).join("")}</ul>` : `<p>${L("कोई बड़ा दोष नहीं है।", "There is no major dosha.")}</p>`}</div>` });
    // 7. सरल उपाय
    const weak = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"].sort((a, b) => r.strength[a] - r.strength[b]).slice(0, 2);
    const ups = [...new Set([cur ? cur.md.lord : null, ...weak].filter(Boolean))].filter((p) => FF.REMEDY && FF.REMEDY[p]);
    out.push({ ck: "granth", t: L("आपके लिए सरल उपाय", "Simple remedies for you"), body: ups.map((p) => { const R = FF.REMEDY[p]; return `<div class="sb-card" style="--bc:#b8860b"><h3>${G(p)} ${cur && p === cur.md.lord ? L("(चल रही दशा का ग्रह)", "(current dasha planet)") : L("(कमज़ोर ग्रह)", "(weak planet)")}</h3><ul class="sb-ul"><li><b>${L("व्रत / पूजा", "Fast / worship")}:</b> ${R.vrat}</li><li><b>${L("दान", "Charity")}:</b> ${R.daan}</li><li><b>${L("मन्त्र", "Mantra")}:</b> ${R.mantra}</li></ul></div>`; }).join("") + `<p class="sb-lead">${L("रत्न केवल आचार्य श्री की सलाह से ही पहनें।", "Wear gemstones only on Acharya Shri's advice.")}</p>` });
    // 8. संक्षिप्त फलादेश — अन्त में पूरी कुंडली का निचोड़
    {
      const sc = r.houses.map((hs) => ({ h: hs.h, s: h.houseScore(r, hs.h) })).sort((a, b) => b.s - a.s);
      const best = sc.slice(0, 3).map((x) => B[x.h - 1][0]), weakH = sc.filter((x) => x.s < 40).slice(-3).map((x) => B[x.h - 1][0]);
      const A = (id) => h.areas.find((a) => a.id === id);
      const word = (a) => (a ? h.tier(a.s).label : "");
      const nat = simple(String(FF.LAGNA[r.lagnaSign]).replace(/^[^:]*:\s*/, ""), 1);
      const pts = [];
      if (nat) pts.push(`<b>${L("स्वभाव", "Nature")}:</b> ${nat}`);
      pts.push(`<b>${L("सबसे अच्छे क्षेत्र", "Strongest areas")}:</b> ${best.join("; ")}${L("।", ".")}`);
      if (weakH.length) pts.push(`<b>${L("ध्यान देने योग्य", "Needs attention")}:</b> ${weakH.join("; ")}${L(" — इनके लिए उपाय करें।", " — do remedies for these.")}`);
      pts.push(`<b>${L("स्वास्थ्य", "Health")}:</b> ${word(A("health"))} · <b>${L("धन", "Wealth")}:</b> ${word(A("wealth"))} · <b>${L("करियर", "Career")}:</b> ${word(A("career"))} · <b>${L("विवाह", "Marriage")}:</b> ${word(A("marriage"))} · <b>${L("संतान", "Children")}:</b> ${word(A("children"))}`);
      if (cur) { const pr = h.periodRating(r, cur.md.lord, cur.ad.lord); pts.push(`<b>${L("अभी का समय", "Now")}:</b> ${G(cur.md.lord)}–${G(cur.ad.lord)} ${L("दशा", "dasha")} (${h.fmtDate(cur.ad.end, tz)} ${L("तक", "till")}) — ${pr.label}${L("।", ".")}`); }
      if (good.length) pts.push(`<b>${L("आगे का शुभ समय", "Next good period")}:</b> ${good[0].replace(/<\/?li>/g, "")}`);
      pts.push(`<b>${L("दोष", "Doshas")}:</b> ${D.length ? D.map((d) => d.name.replace(/\s*\(.*\)/, "")).join(", ") + L(" — उपाय सहित ऊपर दिए हैं।", " — remedies given above.") : L("कोई बड़ा दोष नहीं।", "no major dosha.")}`);
      if (ups.length) { const R = FF.REMEDY[ups[0]]; pts.push(`<b>${L("मुख्य उपाय", "Main remedy")}:</b> ${G(ups[0])} — ${R.vrat}${L("।", ".")}`); }
      out.push({ ck: "toc", t: L("संक्षिप्त फलादेश", "Brief prediction"), last: 1, body: `<div class="sb-card sb-final"><ul class="sb-ul sb-sum">${pts.map((x) => `<li>${x}</li>`).join("")}</ul></div><p class="sb-lead sb-bless">${L("॥ शुभं भवतु ॥ — ईश्वर आपको सुख, स्वास्थ्य और समृद्धि दें।", "May you be blessed with happiness, health and prosperity.")}</p>` });
    }
    return `<div class="saral-src" hidden>${out.map((c) => `<section class="sb-ch" data-ck="${c.ck}"${c.last ? " data-last=\"1\"" : ""} data-t="${c.t.replace(/"/g, "&quot;")}">${c.body}</section>`).join("")}</div>`;
  }
  root.Saral = { html };
})(window);
