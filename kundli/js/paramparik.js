/*
 * paramparik.js — रिपोर्टों (कुंडली, गुण मिलान, प्रश्न, मुहूर्त) व PDF में आधुनिक इमोजी के स्थान पर पारम्परिक चिह्न:
 *   ग्रह-चिह्न ☉ ☽ ♂ ☿ ♃ ♀ ♄ ☊ ☋, ॐ, पुष्प ❀ ✿ ❦, अलंकरण ❖ ✦ ✧ ◈, ✓ ✗, ※, ◷
 * जो इमोजी सूची में नहीं, वह हटा दिया जाता है — ताकि कुछ भी "आधुनिक/कृत्रिम" न लगे।
 */
(function (root) {
  "use strict";
  const T = "︎"; // पाठ-रूप (इमोजी-रूप नहीं)
  const MAP = {
    // ग्रह व दोष
    "🔥": "♂", "⚡": "♂", "🐍": "☊", "🪐": "♄", "🌧": "♄", "⛓": "♄", "🕯": "☉", "🌑": "☽", "🌘": "☽", "🌙": "☽", "☀": "☉", "🌅": "☉", "🛞": "♃", "⚖": "♃",
    "💍": "♀", "👩": "♀", "👨": "♂", "👶": "♃", "🤰": "♃", "📚": "☿", "💼": "☉", "🏠": "☽", "✈": "☊", "💰": "♃", "🩺": "☉", "💪": "☉", "💎": "◆",
    // पूजा, मन्त्र, दान
    "🙏": "❀", "📿": "ॐ", "🕉": "ॐ", "🐘": "ॐ", "🪔": "✺", "🎁": "✿", "🌱": "❦", "🌿": "❦", "🌳": "❦", "🐄": "❦", "🌸": "✿", "🍚": "✿",
    // अलंकरण / शीर्षक
    "📜": "❖", "📖": "❖", "📋": "❖", "📘": "❖", "📊": "❖", "📄": "❖", "📝": "❖", "📅": "❖", "📆": "❖", "🗓": "❖", "🎓": "❖", "🧵": "❖", "🧱": "❖", "🏪": "❖", "🚗": "❖", "✂": "❖", "🪒": "❖", "📈": "▲", "📉": "▼",
    "✨": "✦", "⭐": "✦", "🌟": "✦", "💫": "✦", "🎯": "◎", "🧠": "◎", "🧍": "◉", "🎨": "◐", "📍": "◉", "🌐": "◉",
    // समय
    "⏳": "◷", "⏰": "◷", "🕰": "◷", "🕐": "◷", "⌛": "◷",
    // संकेत
    "⚠": "※", "❗": "※", "💡": "※", "❓": "◇", "🔎": "▸", "🔍": "▸", "📐": "▸", "🛡": "◈", "✅": "✓", "👍": "✓", "❌": "✗", "⛔": "✗",
    "🔴": "●", "🟠": "●", "🟢": "●", "🟡": "●", "🔄": "↻", "➕": "+", "⬇": "↓", "✏": "✎", "💾": "",
  };
  const PLANETS = "☉☽♂☿♃♀♄☊☋";
  // रेखा-चिह्न (icons.js) वाले इमोजी
  const ICM = {"📜": "granth", "📖": "book", "📋": "scroll", "📘": "book", "📊": "table", "📄": "scroll", "📝": "edit", "📅": "calendar", "📆": "calendar", "🗓": "calendar", "✨": "star", "⭐": "star", "🌟": "star", "💫": "star", "⏳": "hourglass", "⌛": "hourglass", "⏰": "clock", "🕰": "clock", "🕐": "clock", "⚠": "warn", "❗": "warn", "🙏": "namaste", "🪔": "diya", "🎁": "kalash", "🌱": "lotus", "🌿": "lotus", "🌸": "lotus", "🛡": "shield", "🎯": "lotus", "🧍": "user", "💡": "diya", "📍": "compass", "🌐": "compass", "🔎": "compass", "🔍": "compass", "📐": "compass", "⬇": "download", "✏": "edit", "🎓": "book", "🏠": "home", "🗺": "compass", "💎": "star", "📈": "chart", "📉": "chart"};
  const PKEY = { "☉": "Sun", "☽": "Moon", "♂": "Mars", "☿": "Mercury", "♃": "Jupiter", "♀": "Venus", "♄": "Saturn", "☊": "Rahu", "☋": "Ketu" };
  // भारतीय परम्परा: ग्रह का देवनागरी संक्षेप (सू, चं, मं …) छोटे वृत्त में
  const grh = (g) => { const J = root.Jyotish; return J && J.GRAHA_SHORT ? J.GRAHA_SHORT[PKEY[g]] : g; };
  // इमोजी पहचान (ZWJ, वेरिएशन-सेलेक्टर व त्वचा-रंग सहित)
  const RE = /(\p{Extended_Pictographic})(️|︎)?(‍\p{Extended_Pictographic}️?)*/gu;
  const KEEP = new Set(["→", "←", "↑", "↓", "↔", "✓", "✗", "✕", "©", "®", "™", "♥", "↻", "◀", "▶", "‼", "↗", "↘"]);

  function convText(s) {
    if (!/\p{Extended_Pictographic}/u.test(s)) return null;
    let changed = false;
    const out = s.replace(RE, (m, base) => {
      if (KEEP.has(base)) return m;
      changed = true;
      if (ICM[base] && root.Icon) return "\u0001" + ICM[base] + "\u0002";
      const r = MAP[base];
      return r === undefined ? "" : r === "" ? "" : r + (PLANETS.includes(r) || r === "※" ? T : "");
    });
    return changed ? out.replace(/^\s+(?=\S)/, (w) => w) : null;
  }
  function apply(el) {
    if (!el) return;
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
    const nodes = [];
    for (let n = walker.nextNode(); n; n = walker.nextNode()) if (/\p{Extended_Pictographic}/u.test(n.nodeValue)) nodes.push(n);
    for (const n of nodes) {
      if (n.parentNode && n.parentNode.closest && n.parentNode.closest("svg, textarea, input, script, style")) continue;
      const v = convText(n.nodeValue);
      if (v == null) continue;
      // चिह्नों को एक शैली-वर्ग में लपेटें
      const frag = document.createDocumentFragment();
      const parts = v.split(/(\u0001[a-z]+\u0002|[☉☽♂☿♃♀♄☊☋ॐ❀✿❦✺❖✦◎◉◐◷※◇▸◈◆▲▼●✎]︎?)/u);
      for (const p of parts) {
        if (!p) continue;
        if (/^\u0001[a-z]+\u0002$/.test(p)) { const sp = document.createElement("span"); sp.className = "ts tsi"; sp.innerHTML = root.Icon(p.slice(1, -1)); frag.appendChild(sp); continue; }
        if (/^[☉☽♂☿♃♀♄☊☋]\uFE0E?$/u.test(p)) { const sp = document.createElement("span"); sp.className = "ts grh"; sp.textContent = grh(p[0]); frag.appendChild(sp); }
        else if (/^[ॐ❀✿❦✺❖✦◎◉◐◷※◇▸◈◆▲▼●✎]\uFE0E?$/u.test(p)) { const sp = document.createElement("span"); sp.className = "ts"; sp.textContent = p; frag.appendChild(sp); }
        else frag.appendChild(document.createTextNode(p));
      }
      n.parentNode.replaceChild(frag, n);
    }
  }
  // रिपोर्ट-पात्रों पर स्वतः लागू
  const IDS = ["report", "milanReport", "prashnaReport", "muhurtaReport", "bhutReport", "printMenu", "pdfBox"];
  let busy = false;
  const obs = new MutationObserver((muts) => {
    if (busy) return;
    busy = true;
    try {
      const seen = new Set();
      for (const m of muts) {
        const t = m.target.nodeType === 1 ? m.target : m.target.parentElement;
        const host = t && (t.closest && t.closest(IDS.map((i) => "#" + i).join(",")));
        if (host && !seen.has(host)) { seen.add(host); apply(host); }
      }
    } finally { busy = false; }
  });
  function watch() {
    for (const id of IDS) { const el = document.getElementById(id); if (el) { apply(el); obs.observe(el, { childList: true, subtree: true, characterData: true }); } }
    // बाद में बनने वाले पात्र (मेनू/प्रगति-खिड़की)
    new MutationObserver((ms) => { for (const m of ms) for (const n of m.addedNodes) if (n.nodeType === 1 && IDS.includes(n.id)) { apply(n); obs.observe(n, { childList: true, subtree: true, characterData: true }); } }).observe(document.body, { childList: true });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", watch); else watch();
  root.Paramparik = { apply, convText };
})(window);
