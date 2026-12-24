"""मुहूर्त पोर्टल: (1) गृहप्रवेश / भूमिपूजन / व्यापार / वाहन व विवाह में यजमान का नाम, जन्म तिथि, समय, स्थान अनिवार्य;
(2) "यजमान को फ़ॉर्म भेजें" बटन (yajman फ़ॉर्म का लिंक); Idempotent."""
import sys, re
G = sys.argv[1]
p = f'{G}/muhurat/muhurat.js'; s = open(p, encoding='utf-8').read()
s = re.sub(r'\n    /\*karta-req\*/.*?/\*/karta-req\*/', '', s, flags=re.S)
s = re.sub(r'\n    /\*yf-share\*/.*?/\*/yf-share\*/', '', s, flags=re.S)
A = '    M.setTradition($("mTrad").value);\n    const vivah = T.id === "vivah";'
assert s.count(A) == 1, 'submit anchor'
s = s.replace(A, '''    /*karta-req*/ if (who === "owner" || who === "couple") {
      const need = [], chk = (k, lab) => { const mi = []; if (!$(k + "Name") || !$(k + "Name").value.trim()) mi.push("नाम"); if (!$(k + "Date") || !$(k + "Date").value) mi.push("जन्म तिथि"); if (!$(k + "Time") || !$(k + "Time").value) mi.push("जन्म समय"); if (!placeOf(k)) mi.push("जन्म स्थान (सूची से चुनें)"); if (mi.length) need.push("<b>" + lab + ":</b> " + mi.join(", ")); };
      chk("a", who === "couple" ? "वर" : "यजमान / कर्ता"); if (who === "couple") chk("b", "कन्या");
      if (need.length) { out.innerHTML = `<div class="card warn">🙏 यजमान के नाम से चन्द्र-बल व तारा-बल देखने हेतु ये विवरण भरें:<br>${need.join("<br>")}<br><small>जन्म समय पता न हो तो अनुमानित समय लिखें।</small></div>`; out.scrollIntoView({ behavior: "smooth", block: "start" }); return; }
    } /*/karta-req*/
''' + A)
B = '    $("chosen").innerHTML = `${T.ic} <b>${esc(tileName(T))}</b>${T.when ? ` <small>· ${esc(T.when[0])}</small>` : ""}`;'
assert s.count(B) == 1, 'chosen anchor'
s = s.replace(B, B + '''
    /*yf-share*/ (function () {
      const MTK = ["vivah", "grihapravesh", "bhoomipujan", "vyapar", "vahan", "pratishtha"], SKK = ["garbhadhan", "pumsavan", "simant", "jatakarma", "namkaran", "nishkraman", "annaprashan", "mundan", "karnavedh", "vidyarambh", "upanayan", "vedarambh", "keshant", "samavartan"];
      const f = MTK.includes(T.id) ? "m-" + T.id : SKK.includes(T.id) ? "s-" + T.id : "", url = "https://www.niyatiweddings.co.uk/yajman/" + (f ? "?f=" + f : "");
      let b = $("yfShare"); if (!b) { b = document.createElement("div"); b.id = "yfShare"; b.className = "yfs"; $("chosen").insertAdjacentElement("afterend", b); }
      b.innerHTML = `<span>📤 यजमान से विवरण मँगवाना है? उन्हें यह फ़ॉर्म भेजें — वे नाम, जन्म तिथि, समय व स्थान भरकर WhatsApp पर लौटा देंगे।</span><button type="button" class="yfb">📤 फ़ॉर्म भेजें</button><button type="button" class="yfc">🔗 लिंक कॉपी</button>`;
      const txt = "🙏 " + tileName(T) + " हेतु कृपया यह फ़ॉर्म भरकर भेजें — आचार्य श्री हिनलभाई भोगायता";
      b.querySelector(".yfb").onclick = () => { if (navigator.share) navigator.share({ title: tileName(T), text: txt, url }).catch(() => {}); else window.open("https://wa.me/?text=" + encodeURIComponent(txt + "\\n" + url), "_blank"); };
      b.querySelector(".yfc").onclick = (e) => { (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(() => { e.target.textContent = "✓ कॉपी हो गया"; }).catch(() => { prompt("लिंक:", url); }); };
    })(); /*/yf-share*/''')
O = 'dt.className = "optp"; dt.innerHTML = "<summary>👤 जिनका कार्य है, उनका जन्म विवरण <small>वैकल्पिक — भरेंगे तो चन्द्र-बल व तारा-बल भी जाँचा जाएगा</small></summary>";'
N = 'dt.className = "optp"; dt.open = true; dt.innerHTML = "<summary>👤 यजमान (जिनका कार्य है) का जन्म विवरण <small>आवश्यक — नाम, जन्म तिथि, समय व स्थान से चन्द्र-बल व तारा-बल जाँचा जाता है</small></summary>";'
if O in s: s = s.replace(O, N)
assert N in s, 'optp'
open(p, 'w', encoding='utf-8').write(s)
# CSS
p = f'{G}/muhurat/muhurat.css'; c = open(p, encoding='utf-8').read()
c = re.sub(r'\n?/\*yfs\*/.*?/\*/yfs\*/', '', c, flags=re.S)
c += '\n/*yfs*/.yfs{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:10px 0;padding:10px 12px;border-radius:12px;background:#eef8ee;border:1px solid #9cc79c;font-size:14.5px;color:#1b3d1b}.yfs span{flex:1 1 220px}.yfs button{border:0;border-radius:999px;padding:8px 14px;font:700 14.5px Mukta,sans-serif;cursor:pointer}.yfs .yfb{background:#25d366;color:#fff}.yfs .yfc{background:#fff;color:#1b5e20;border:1px solid #9cc79c}/*/yfs*/\n'
open(p, 'w', encoding='utf-8').write(c)
# (पुराने संस्करण की world-cities पंक्तियाँ हटें — पोर्टल की अपनी ऑनलाइन विश्व-खोज पर्याप्त)
p = f'{G}/muhurat/index.html'; h = open(p, encoding='utf-8').read()
h = re.sub(r'<script src="/(granthalaya/sanskar-paddhati/world-cities|places/world-cities2)\.js[^"]*"></script>\n?', '', h)
open(p, 'w', encoding='utf-8').write(h)
print('karta_patch ok')
