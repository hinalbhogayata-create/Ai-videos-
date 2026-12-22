/* विवाह — वर-पक्ष व कन्या-पक्ष गोत्र विवरण फ़ॉर्म (/yajman/?f=gotra).
   यजमान भरें → WhatsApp पर आचार्य श्री को भेजें, या स्वयं PDF बनाएँ। कुछ भी सर्वर पर नहीं जाता;
   भरा हुआ विवरण केवल इसी फ़ोन में (localStorage) रहता है ताकि दोबारा न भरना पड़े। */
window.GotraForm = function (C) {
  var T = C.T, $ = C.$, esc = C.esc, WA = C.WA, EN = C.EN, KEY = "yf_gotra1";
  var UP = { b: ["शर्मणः", "Sharma (Brahmin)"], k: ["वर्मणः", "Varma (Kshatriya)"], v: ["गुप्तस्य", "Gupta (Vaishya)"], o: ["दासस्य", "Das (other)"] };
  var VEDA = [["", T("— पता न हो तो खाली —", "— leave blank if unknown —")], ["ऋग्वेद", T("ऋग्वेद", "Rigveda")], ["यजुर्वेद (शुक्ल)", T("शुक्ल यजुर्वेद", "Shukla Yajurveda")], ["यजुर्वेद (कृष्ण)", T("कृष्ण यजुर्वेद", "Krishna Yajurveda")], ["सामवेद", T("सामवेद", "Samaveda")], ["अथर्ववेद", T("अथर्ववेद", "Atharvaveda")]];
  var F = [ // [id, हिंदी, English, required, hint]
    ["n", "नाम", "Name", 1],
    ["fa", "पिता का नाम", "Father's name", 1],
    ["gf", "दादा का नाम (पितामह)", "Grandfather's name (father's father)", 1],
    ["ggf", "परदादा का नाम (प्रपितामह)", "Great-grandfather's name", 0, T("पता हो तो", "if known")],
    ["mo", "माता का नाम", "Mother's name", 0],
    ["go", "गोत्र", "Gotra", 1, T("जैसे: कश्यप, भारद्वाज, वत्स", "e.g. Kashyap, Bharadwaj, Vats")],
    ["pr", "प्रवर", "Pravar", 0, T("पता न हो तो खाली छोड़ें — आचार्य श्री गोत्र से देख लेंगे", "leave blank if unknown — Acharya Shri will check from the gotra")],
    ["kd", "कुलदेवी / कुलदेवता", "Kuldevi / Kuldevta", 0],
    ["vl", "मूल गाँव / वतन", "Ancestral village (vatan)", 0],
    ["ad", "अभी का पता (शहर)", "Present town / city", 0]
  ];
  function side(p, head) {
    var h = '<div class="card"><h2>' + head + "</h2>";
    F.forEach(function (f) {
      h += '<label class="' + (f[3] ? "req" : "") + '">' + T(f[1], f[2]) + (f[4] ? " <small>" + f[4] + "</small>" : "") + '<input id="' + p + "_" + f[0] + '" autocomplete="off"></label>';
      if (f[0] === "pr") h += "<label>" + T("वेद / शाखा", "Veda / shakha") + '<select id="' + p + '_ve">' + VEDA.map(function (o) { return '<option value="' + o[0] + '">' + o[1] + "</option>"; }).join("") + "</select></label>";
    });
    h += "<label>" + T("वर्ण (नाम के बाद मन्त्र में क्या बोला जाए)", "Varna (word used after the names in the mantra)") + '<select id="' + p + '_up">' +
      Object.keys(UP).map(function (k) { return '<option value="' + k + '">' + UP[k][0] + " — " + UP[k][1] + "</option>"; }).join("") + "</select></label>";
    return h + "</div>";
  }
  var H = [];
  H.push('<div class="kind"><span class="ic">💍</span><div><b>' + T("विवाह — गोत्र विवरण", "Wedding — Gotra details") + "</b><span>" +
    T("विवाह में गोत्रोच्चार, कन्यादान और संकल्प में वर और कन्या दोनों पक्षों के गोत्र, प्रवर और तीन पीढ़ियों के नाम बोले जाते हैं। कृपया दोनों पक्ष यह विवरण भरें। फिर हरे बटन से WhatsApp पर भेजें, या PDF बनाकर रख लें।",
      "During the wedding the gotra, pravar and three generations of names of both families are recited (gotrochchar, kanyadaan, sankalp). Please fill in both sides, then send on WhatsApp with the green button, or make a PDF.") + "</span></div></div>");
  H.push('<div class="card"><h2>📅 ' + T("विवाह", "Wedding") + '</h2><div class="row"><label>' + T("विवाह की तारीख", "Wedding date") + ' <small>' + T("वैकल्पिक", "optional") + '</small><input type="date" id="wd"></label><label>' + T("विवाह का स्थान", "Wedding place") + ' <small>' + T("वैकल्पिक", "optional") + '</small><input id="wp"></label></div>' +
    "<label>" + T("फ़ॉर्म कौन भर रहा है?", "Who is filling this form?") + '<select id="who"><option value="both">' + T("दोनों पक्ष", "Both families") + '</option><option value="v">' + T("केवल वर-पक्ष", "Groom's family only") + '</option><option value="k">' + T("केवल कन्या-पक्ष", "Bride's family only") + "</option></select></label></div>");
  H.push('<div id="sv">' + side("v", "🤵 " + T("वर-पक्ष (दूल्हा)", "Groom's side")) + "</div>");
  H.push('<div id="sk">' + side("k", "👰 " + T("कन्या-पक्ष (दुल्हन)", "Bride's side")) + "</div>");
  H.push('<div class="card"><label>' + T("कोई और बात", "Anything else") + " <small>" + T("वैकल्पिक", "optional") + '</small><textarea id="nt" rows="3"></textarea></label></div>');
  H.push('<p class="err" id="er"></p><button type="button" class="send" id="go1">📲 ' + T("WhatsApp पर आचार्य श्री को भेजें", "Send to Acharya Shri on WhatsApp") + "</button>" +
    '<div class="gbt"><button type="button" id="gpdf">📄 ' + T("PDF बनाएँ", "Make PDF") + '</button><button type="button" id="gshr">🔗 ' + T("यह फ़ॉर्म किसी को भेजें", "Share this form") + '</button><button type="button" id="grst">↺ ' + T("सब मिटाएँ", "Clear all") + "</button></div>" +
    '<p class="hint" id="gmsg"></p><div id="gprev"></div>' +
    '<p class="priv">🔒 ' + T("आपका विवरण केवल आपके फ़ोन में रहता है और आपके WhatsApp से सीधे आचार्य श्री को जाता है — यह वेबसाइट कुछ भी सहेजती नहीं।", "Your details stay on your phone and go straight from your WhatsApp to Acharya Shri — this website stores nothing.") + "</p>");
  $("m").innerHTML = H.join("") + "<style>.gbt{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}.gbt button{flex:1 1 30%;min-width:120px;padding:12px 10px;border-radius:30px;border:1.5px solid #c98a2b;background:#fff8e8;color:#6b1020;font:inherit;font-weight:700;cursor:pointer}" +
    ".gpv{background:#fff;border-radius:14px;padding:14px;margin-top:12px;border:1px solid #ecd9b6}.gpv h3{margin:6px 0;color:#7b1e1e}.gpv .gl{font-family:'Tiro Devanagari Sanskrit','Noto Serif Devanagari',serif;font-size:17px;line-height:1.8;color:#5a1010}.gpv mark{background:#e3f4e8;color:#0b5a32;border-radius:4px;padding:0 2px}</style>";

  var ids = ["wd", "wp", "who", "nt"]; ["v", "k"].forEach(function (p) { F.forEach(function (f) { ids.push(p + "_" + f[0]); }); ids.push(p + "_ve", p + "_up"); });
  var v = function (id) { var e = $(id); return e ? String(e.value || "").trim() : ""; };
  try { var sv = JSON.parse(localStorage.getItem(KEY) || "{}"); ids.forEach(function (id) { if (sv[id] != null && $(id)) $(id).value = sv[id]; }); } catch (e) { /* */ }
  function save() { var o = {}; ids.forEach(function (id) { o[id] = v(id); }); try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) { /* */ } }
  function who() { var w = v("who"); $("sv").hidden = w === "k"; $("sk").hidden = w === "v"; }
  ids.forEach(function (id) { var e = $(id); if (e) e.addEventListener("input", function () { save(); if (id === "who") who(); prev(); }); });
  $("who").addEventListener("change", function () { save(); who(); prev(); });
  who();

  function sides() { var w = v("who"); return w === "both" ? ["v", "k"] : [w]; }
  function d(p) { var o = {}; F.forEach(function (f) { o[f[0]] = v(p + "_" + f[0]); }); o.ve = v(p + "_ve"); o.up = UP[v(p + "_up")] ? v(p + "_up") : "b"; return o; }
  function check() {
    $("er").textContent = "";
    var s = sides();
    for (var i = 0; i < s.length; i++) for (var j = 0; j < F.length; j++) {
      var f = F[j], id = s[i] + "_" + f[0];
      if (f[3] && !v(id)) { $("er").textContent = "⚠️ " + (s[i] === "v" ? T("वर-पक्ष: ", "Groom's side: ") : T("कन्या-पक्ष: ", "Bride's side: ")) + T(f[1], f[2]) + T(" लिखें।", " is needed."); $(id).focus(); $(id).scrollIntoView({ block: "center", behavior: "smooth" }); return false; }
    }
    return true;
  }
  var dmy = function (s) { return s ? s.split("-").reverse().join("-") : ""; };
  // गोत्रोच्चार — ग्रंथ (वैदिक विवाह पद्धति) के "अमुक" के स्थान पर भरे नाम
  function gotrochchar(p, o) {
    var u = UP[o.up][0], m = function (x, fb) { return "<mark>" + esc(x || fb) + "</mark>"; };
    var G = m(o.go, "अमुक") + "-गोत्रस्य " + m(o.pr, "अमुक") + "-प्रवरस्य ";
    var L = [G + m(o.ggf, "अमुक") + "-" + u + " " + (p === "v" ? "प्रपौत्राय" : "प्रपौत्रीम्") + " ॥",
      G + m(o.gf, "अमुक") + "-" + u + " " + (p === "v" ? "पौत्राय" : "पौत्रीम्") + " ॥",
      G + m(o.fa, "अमुक") + "-" + u + " " + (p === "v" ? "पुत्राय " + m(o.n, "अमुक") + "-नाम्ने वराय" : "पुत्रीं " + m(o.n, "अमुक") + "-नाम्नीं कन्याम्") + " ॥"];
    return L;
  }
  function rows(o) {
    var r = [];
    F.forEach(function (f) { if (o[f[0]]) r.push([T(f[1], f[2]), o[f[0]]]); if (f[0] === "pr" && o.ve) r.push([T("वेद / शाखा", "Veda / shakha"), o.ve]); });
    return r;
  }
  function html(forPdf) {
    var h = "", s = sides();
    if (v("wd") || v("wp")) h += '<p style="margin:4px 0 10px"><b>' + T("विवाह: ", "Wedding: ") + "</b>" + esc([dmy(v("wd")), v("wp")].filter(Boolean).join(" · ")) + "</p>";
    s.forEach(function (p) {
      var o = d(p);
      h += "<h3>" + (p === "v" ? "🤵 " + T("वर-पक्ष", "Groom's side") : "👰 " + T("कन्या-पक्ष", "Bride's side")) + (o.n ? " — " + esc(o.n) : "") + "</h3>";
      h += '<table class="tb" style="width:100%;border-collapse:collapse;margin-bottom:8px">' + rows(o).map(function (r) { return '<tr><td style="padding:5px 8px;border:1px solid #ecd9b6;background:#fff8ea;width:38%;font-weight:600">' + esc(r[0]) + '</td><td style="padding:5px 8px;border:1px solid #ecd9b6">' + esc(r[1]) + "</td></tr>"; }).join("") + "</table>";
      h += '<p style="margin:8px 0 2px;color:#7b1e1e;font-weight:700">' + (p === "v" ? T("वर-पक्ष गोत्रोच्चार", "Groom's gotrochchar") : T("कन्या-पक्ष गोत्रोच्चार", "Bride's gotrochchar")) + "</p><div class=\"gl\">" + gotrochchar(p, o).map(function (l) { return "• " + l; }).join("<br>") + "</div>";
    });
    if (v("nt")) h += "<p><b>" + T("और बात: ", "Note: ") + "</b>" + esc(v("nt")) + "</p>";
    return h;
  }
  function prev() { $("gprev").innerHTML = '<div class="gpv"><b>👁 ' + T("पूर्वावलोकन (हरे शब्द आपके भरे हुए)", "Preview (green = what you filled)") + "</b>" + html() + "</div>"; }
  prev();

  $("go1").addEventListener("click", function () {
    if (!check()) return;
    var L = ["🙏 *" + T("विवाह — गोत्र विवरण", "Wedding — Gotra details") + "*"];
    if (v("wd") || v("wp")) L.push(T("विवाह: ", "Wedding: ") + [dmy(v("wd")), v("wp")].filter(Boolean).join(" · "));
    sides().forEach(function (p) {
      var o = d(p); L.push("", (p === "v" ? "🤵 " + T("वर-पक्ष", "GROOM'S SIDE") : "👰 " + T("कन्या-पक्ष", "BRIDE'S SIDE")));
      rows(o).forEach(function (r) { L.push(r[0] + ": " + r[1]); });
      L.push(T("वर्ण-पद: ", "Varna word: ") + UP[o.up][0]);
    });
    if (v("nt")) L.push("", T("और बात: ", "Note: ") + v("nt"));
    location.href = "https://wa.me/" + WA + "?text=" + encodeURIComponent(L.join("\n"));
  });
  $("gpdf").addEventListener("click", function () {
    if (!check()) return;
    if (!window.NPDF) { $("gmsg").textContent = T("PDF अभी तैयार नहीं — पेज दोबारा खोलें।", "PDF not ready — please reload the page."); return; }
    var nm = sides().map(function (p) { return d(p).n; }).filter(Boolean).join(" · ");
    NPDF.make({ title: T("विवाह — गोत्र विवरण", "Wedding — Gotra details"), sub: (nm ? nm + " · " : "") + T("वर-पक्ष व कन्या-पक्ष · गोत्रोच्चार", "Groom's & bride's families · gotrochchar"),
      blocks: ['<style>.gl{font-size:17px;line-height:1.8;color:#5a1010}.gl mark{background:#e3f4e8;color:#0b5a32}</style>' + html(true)],
      filename: "Vivah-Gotra-" + (sides().map(function (p) { return d(p).n; }).filter(Boolean).join("-").replace(/[^\w\u0900-\u097F-]+/g, "") || "Vivran") + ".pdf", msg: $("gmsg") }).catch(function () { });
  });
  $("gshr").addEventListener("click", function () {
    var u = location.origin + "/yajman/?f=gotra" + (EN ? "&l=en" : ""), t = T("🙏 विवाह हेतु गोत्र विवरण — कृपया यह फ़ॉर्म भरें:", "🙏 Gotra details for the wedding — please fill in this form:");
    if (navigator.share) navigator.share({ title: T("गोत्र विवरण फ़ॉर्म", "Gotra details form"), text: t, url: u }).catch(function () { });
    else location.href = "https://wa.me/?text=" + encodeURIComponent(t + "\n" + u);
  });
  $("grst").addEventListener("click", function () {
    if (!confirm(T("भरा हुआ सब विवरण मिटा दें?", "Clear everything you filled?"))) return;
    ids.forEach(function (id) { var e = $(id); if (!e) return; e.value = e.tagName === "SELECT" ? e.options[0].value : ""; });
    try { localStorage.removeItem(KEY); } catch (e) { /* */ } who(); prev(); $("er").textContent = "";
  });
};
