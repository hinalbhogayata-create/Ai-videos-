/* nodark.js — फ़ोन Dark Mode में हो तब भी हर PDF सामान्य (सफ़ेद) बने।
   html2canvas पेज की प्रति (clone) बनाकर उसे चित्र में बदलता है; उस प्रति में
   prefers-color-scheme: dark वाले सभी CSS नियम निष्क्रिय कर देते हैं। स्क्रीन पर Dark Mode जैसा है वैसा रहता है। */
(function () {
  if (window.__noDarkPdf) return; window.__noDarkPdf = 1;
  var RX = /prefers-color-scheme\s*:\s*dark/gi;
  function sheetText(s) { try { return [].map.call(s.cssRules, function (r) { return r.cssText; }).join("\n"); } catch (e) { return null; } }
  function light(d) {
    try {
      var de = d.documentElement; de.style.colorScheme = "light";
      [].forEach.call(d.querySelectorAll('meta[name="color-scheme"]'), function (m) { m.setAttribute("content", "light"); });
      [].forEach.call(d.querySelectorAll("style"), function (s) { if (RX.test(s.textContent)) s.textContent = s.textContent.replace(RX, "prefers-color-scheme: no-dark"); RX.lastIndex = 0; });
      [].forEach.call(d.querySelectorAll('link[rel~="stylesheet"]'), function (l) {
        var src = [].filter.call(document.styleSheets, function (s) { return s.href && s.href === l.href; })[0], t = src && sheetText(src);
        if (t && RX.test(t)) { RX.lastIndex = 0; var st = d.createElement("style"); st.textContent = t.replace(RX, "prefers-color-scheme: no-dark"); l.parentNode.insertBefore(st, l); l.parentNode.removeChild(l); }
        RX.lastIndex = 0;
      });
      var css = d.createElement("style"); css.textContent = ":root{color-scheme:light!important}"; (d.head || de).appendChild(css);
    } catch (e) { /* PDF फिर भी बने */ }
  }
  function wrap(h) {
    if (typeof h !== "function" || h.__nd) return h;
    var w = function (el, o) { o = o || {}; var oc = o.onclone; o.onclone = function (d, e) { light(d); return oc ? oc(d, e) : undefined; }; return h.call(this, el, o); };
    for (var k in h) try { w[k] = h[k]; } catch (e) { /* */ }
    w.__nd = 1; return w;
  }
  var cur = wrap(window.html2canvas);
  try { Object.defineProperty(window, "html2canvas", { configurable: true, enumerable: true, get: function () { return cur; }, set: function (v) { cur = wrap(v); } }); }
  catch (e) { /* पुराना ब्राउज़र */ }
  window.NoDarkPdf = { light: light };
})();
