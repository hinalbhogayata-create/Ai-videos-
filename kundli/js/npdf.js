/* नियति PDF — one standard for every report (same look as the Vastu Vichar PDF).
   Header: main heading + subtitle, Niyati brand. Footer on every page: acharya photo, name, website, WhatsApp, social icons, page no.
   Last block: signature with social links. A4, rendered at scale 3.
   Usage: await NPDF.make({title:'विवाह मुहूर्त', sub:'Vivah Muhurat · शुभ मुहूर्त पत्रक', blocks:[html,...], filename:'x.pdf', msg:el}) */
(function () {
  if (window.NPDF) return;
  var V = '/kundli/js/vendor/';
  var CSS = '#npdfh{position:fixed;left:-10000px;top:0;z-index:-1;pointer-events:none}' +
    '#npdfh .npg table{display:table!important;width:100%!important}#npdfh .npg thead{display:table-header-group!important}#npdfh .npg tbody{display:table-row-group!important}#npdfh .npg tr{display:table-row!important}#npdfh .npg td,#npdfh .npg th{display:table-cell!important;float:none!important}#npdfh .npg td:before,#npdfh .npg th:before{content:none!important}#npdfh .npg table{table-layout:auto!important}#npdfh .npg .tb td,#npdfh .npg .tb th{width:auto!important;min-width:0!important;max-width:none!important}#npdfh .npg .tb td:first-child{white-space:nowrap}#npdfh .npg .meta td{width:auto!important}#npdfh .npg .meta td:nth-child(odd){width:15%!important}' +
    '.npg{width:794px;height:1123px;box-sizing:border-box;background:#fff;color:#1f140d;padding:34px 44px 0;position:relative;font:15.5px/1.55 Mukta,"Noto Sans Devanagari",sans-serif;overflow:hidden;text-align:left}' +
    '.npg *{box-sizing:border-box}' +
    '.npg .hd h1.lg{font-size:27px}.npg .hd>h1{flex:1;min-width:0}.npg .hd .br{flex:none;margin-left:12px}' +
    '.npg .hd{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #d9ad3c;padding:6px 0 10px;margin-bottom:14px}' +
    '.npg .hd h1{margin:0;font:400 34px/1.2 "Yatra One","Noto Serif Devanagari",serif;color:#7a1520}' +
    '.npg .hd h1 small{display:block;font:600 14px Mukta,sans-serif;color:#8a6a4a;letter-spacing:.1em;margin-top:3px}' +
    '.npg .hd .br{display:flex;align-items:center;gap:10px;text-align:right;font-size:12.5px;color:#6b5a48;flex:none}' +
    '.npg .hd .br img{height:54px;width:auto}.npg .hd .br b{display:block;font:400 21px "Yatra One",serif;color:#7a1520}' +
    '.npg .bd{position:relative}' +
    '.npg .meta{width:100%;border-collapse:collapse;font-size:15px;margin-bottom:14px}' +
    '.npg .meta td{border:1px solid #ead9b9;padding:6px 10px;vertical-align:top}' +
    '.npg .meta td:nth-child(odd){background:#fbf3e2;color:#7a1520;font-weight:700;width:18%;white-space:nowrap}' +
    '.npg h2{font:700 20px/1.3 Mukta,sans-serif;margin:16px 0 8px;padding:4px 12px;border-radius:8px;color:#fff;background:var(--hc,#7a1520)}' +
    '.npg .sum{display:flex;gap:10px;margin:0 0 12px}.npg .sum div{flex:1;border-radius:12px;padding:10px;text-align:center;background:#fbf3e2;border:1px solid #ead9b9}' +
    '.npg .sum b{display:block;font:700 30px/1.1 Mukta,sans-serif;color:#7a1520}.npg .sum small{font-size:13.5px;color:#6b5a48}' +
    '.npg .pi{border:1px solid #ead9b9;border-left:6px solid var(--lc,#7a1520);border-radius:10px;padding:9px 12px;margin:0 0 10px}' +
    '.npg .nph{display:flex;justify-content:space-between;gap:10px;align-items:flex-start}.npg .nph b{font-size:17px;line-height:1.35;color:#1f140d}' +
    '.npg .npb{flex:none;font-size:13px;font-weight:700;color:#fff;background:var(--lc,#7a1520);border-radius:999px;padding:2px 10px}' +
    '.npg .pi p{margin:4px 0 0;font-size:15px}.npg .pi small{color:#6b5a48}' +
    '.npg .dt{display:flex;gap:14px;align-items:flex-start}.npg .dn{flex:none;width:88px;text-align:center;border-radius:10px;background:var(--lc,#7a1520);color:#fff;padding:6px 4px}' +
    '.npg .dn b{display:block;color:#fff!important;font:700 29px/1.05 Poppins,Mukta,sans-serif;letter-spacing:-.02em;font-variant-numeric:lining-nums}.npg .dn span{display:block;color:#fff;font:600 13px/1.2 Mukta,sans-serif;margin-top:2px}.npg .dn span+span{margin-top:3px;padding-top:2px;border-top:1px solid rgba(255,255,255,.35);font-weight:500}.npg .dt>div:last-child{flex:1;min-width:0}' +
    '.npg .best{margin-top:6px!important;padding:6px 10px;border-radius:8px;background:#fff1d6;font-weight:600}' +
    '.npg .tb{width:100%;border-collapse:collapse;font-size:14px;margin:0 0 10px}.npg .tb th{background:#7a1520;color:#fff;text-align:left;padding:6px 8px;font-weight:700}' +
    '.npg .tb td{border-bottom:1px solid #ead9b9;padding:6px 8px;vertical-align:top}.npg .tb tr:nth-child(even) td{background:#fdf8ee}' +
    '.npg .note{font-size:13px;color:#6b5a48;margin-top:10px}.npg .mantra{font:18px/1.75 "Tiro Devanagari Sanskrit",serif;background:#fff3dc;border:1px solid #e9c97a;border-radius:10px;padding:10px 14px;margin:8px 0;color:#5c0f12;text-align:center}' +
    '.npg .nft{position:absolute;left:0;right:0;bottom:0;height:62px;display:flex;align-items:center;gap:14px;padding:0 40px;background:#5c0f12;color:#f6e3c0;text-align:left;font-size:12.5px;border-top:3px solid #d9ad3c}' +
    '.npg .nft img{width:42px;height:42px;border-radius:50%;object-fit:cover;object-position:top;border:2px solid #fff3d6;box-shadow:0 0 0 2px #d9ad3c;background:#f6e3b8;flex:none}' +
    '.npg .nft .nfn{flex:1;min-width:0;line-height:1.25}.npg .nft .nfn b{display:block;color:#ffe3a3;font:400 16px/1.2 "Yatra One",Mukta,serif;letter-spacing:.2px}.npg .nft .nfn span{display:block;color:#f3d9b0;font:600 10.5px/1.3 Mukta,sans-serif;letter-spacing:.6px;text-transform:uppercase;opacity:.9}' +
    '.npg .nft .nfc{display:flex;flex-direction:column;gap:3px;padding-left:14px;border-left:1px solid rgba(255,227,163,.35);font:600 12.5px/1.2 Mukta,sans-serif;color:#fff}.npg .nft .nfc span{display:flex;align-items:center;gap:6px;white-space:nowrap}.npg .nft .nfc svg{width:16px;height:16px;flex:none;border-radius:50%}' +
    '.npg .nft .pno{margin-left:6px;padding:3px 10px;border-radius:999px;background:#d9ad3c;color:#4a0a0d;font:700 11.5px/1.3 Poppins,Mukta,sans-serif;white-space:nowrap}.npg .nft .pno:empty{display:none}' +
'.npg .ic{width:22px;height:22px;display:block}' +
    '.npg .sig{margin-top:18px;padding:16px 18px 14px;border-radius:14px;background:linear-gradient(110deg,#fff8e7,#fde7b8);border:1px solid #d9ad3c}' +
    '.npg .sg1{display:flex;gap:18px;align-items:center}.npg .sg1>div{flex:1;min-width:0}' +
    '.npg .sig .sg1>img{width:104px;height:104px;border-radius:50%;object-fit:cover;object-position:top;border:4px solid #fff;box-shadow:0 0 0 3px #d9ad3c;flex:none}' +
    '.npg .sig .nm{font:400 26px/1.2 "Yatra One",serif;color:#7a1520}' +
    '.npg .srv{margin-top:12px;padding:10px 10px 12px;border-radius:12px;background:#fff;border:1px solid #e3c27a}.npg .srh{font:700 14px/1.3 Mukta,sans-serif;color:#7a1520;text-align:center;margin-bottom:8px}' +
    '.npg .srg{display:grid;grid-template-columns:repeat(6,1fr);gap:7px}.npg .sri{display:flex;flex-direction:column;align-items:center;gap:2px;padding:7px 3px 6px;border-radius:10px;background:linear-gradient(#fff8ea,#fbe6bb);border:1px solid #d9ad3c;text-align:center}.npg .sri span{font-size:22px;line-height:1.1}.npg .sri b{font:700 11.5px/1.2 Mukta,sans-serif;color:#4a0a0d}' +
    '.npg .sig .web{margin-top:4px;font-size:14px;color:#5a3a22}' +
    /*sbar-css*/'.sbar{margin-top:12px;padding:12px 14px;border-radius:999px;background:#7a1520;display:flex;align-items:center;gap:16px;color:#fff}.sbar .sic{display:flex;gap:9px;flex:none}.sbar .sic svg{width:40px;height:40px;display:block;border-radius:50%;box-shadow:0 0 0 2.5px #fff,0 3px 8px rgba(0,0,0,.35)}.sbar .sid{flex:1;min-width:0;line-height:1.3}.sbar .sid b{display:block;font:400 21px/1.25 "Yatra One",serif;color:#ffe3a3}.sbar .sid small{display:block;font:500 12.5px Mukta,sans-serif;color:#fff;opacity:.92}'/*/sbar-css*/;
  var IC = {
    ig: '<svg class="ic" viewBox="0 0 24 24"><defs><linearGradient id="nigg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#f9a825"/><stop offset=".5" stop-color="#e91e63"/><stop offset="1" stop-color="#6a1b9a"/></linearGradient></defs><rect width="24" height="24" rx="12" fill="url(#nigg)"/><rect x="6" y="6" width="12" height="12" rx="4" fill="none" stroke="#fff" stroke-width="2"/><circle cx="12" cy="12" r="3" fill="none" stroke="#fff" stroke-width="2"/><circle cx="16.3" cy="7.7" r="1.1" fill="#fff"/></svg>',
    yt: '<svg class="ic" viewBox="0 0 24 24"><rect width="24" height="24" rx="12" fill="#e53935"/><path d="M10 8l6 4-6 4z" fill="#fff"/></svg>',
    fb: '<svg class="ic" viewBox="0 0 24 24"><rect width="24" height="24" rx="12" fill="#1877f2"/><path d="M13.3 19v-6h2l.3-2.4h-2.3V9.2c0-.7.2-1.2 1.2-1.2h1.2V5.9c-.2 0-1-.1-1.8-.1-1.8 0-3 1.1-3 3.1v1.7h-2V13h2v6z" fill="#fff"/></svg>',
    wa: '<svg class="ic" width="22" height="22" viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#25d366"/><path d="M12 4.9a6.9 6.9 0 0 0-5.95 10.4L5 19.1l3.9-1.05A6.9 6.9 0 1 0 12 4.9z" fill="#fff"/><path d="M9.6 8.9c.2-.4.4-.4.6-.4h.4c.1 0 .3 0 .4.3l.6 1.4c0 .1.1.3 0 .4l-.3.5c-.1.1-.2.3 0 .5.5.9 1.3 1.6 2.2 2 .2.1.4.1.5-.1l.5-.6c.1-.2.3-.2.5-.1l1.3.6c.2.1.3.2.3.3 0 .5-.2 1-.6 1.2-.5.3-1.3.4-2.6-.1a7 7 0 0 1-3.6-3.4c-.5-1-.5-1.9-.2-2.5z" fill="#25d366"/></svg>',
    web: '<svg class="ic" viewBox="0 0 24 24"><rect width="24" height="24" rx="12" fill="#c43e00"/><circle cx="12" cy="12" r="6.5" fill="none" stroke="#fff" stroke-width="1.6"/><path d="M5.5 12h13M12 5.5c2.2 2.2 2.2 10.8 0 13M12 5.5c-2.2 2.2-2.2 10.8 0 13" fill="none" stroke="#fff" stroke-width="1.4"/></svg>'
  };
  var ACH = '/images/acharya-portal.webp', BRAND = '/images/niyati-brand.webp';
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function ls(src) { return new Promise(function (ok, no) { var s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = function () { no(new Error(src)); }; document.head.appendChild(s); }); }
  function head(title, sub, en) { return '<div class="hd"><h1' + (String(title).length > 20 ? ' class="lg"' : '') + '>' + esc(title) + (sub ? '<small>' + esc(sub) + '</small>' : '') + '</h1><div class="br"><div><b>' + (en ? 'Niyati' : 'नियति · Niyati') + '</b>Hindu Religious Work Services</div><img src="' + BRAND + '" alt=""></div></div>'; }
  function foot(en) { var sm = function (x) { return x.replace(/class="ic"( width="22" height="22")?/, 'width="16" height="16"'); }; return '<div class="nft"><img src="' + ACH + '" alt=""><div class="nfn"><b>' + (en ? 'Acharya Shri Hinalbhai Bhogayata' : 'आचार्य श्री हिनलभाई भोगायता') + '</b><span>Niyati · Hindu Religious Work Services</span></div><div class="nfc"><span data-u="' + SITE + '/">' + sm(IC.web) + 'niyatiweddings.co.uk</span><span data-u="https://wa.me/447459088180">' + sm(IC.wa) + 'WhatsApp 07459088180</span></div><span class="pno"></span></div>'; }
  /*sbar-html*/function sbar(en) { return '<div class="sbar"><div class="sic">' + IC.fb + IC.wa + IC.ig + IC.yt + '</div><div class="sid"><b>Niyati Hindu Religious Work Services</b><small>Facebook · WhatsApp · Instagram · YouTube — ' + (en ? 'one name (ID) on every platform' : 'सभी पर इसी एक नाम (ID) से जुड़ें') + '</small></div></div>'; }/*/sbar-html*/
  var SITE = 'https://www.niyatiweddings.co.uk';
  var SRV = [['🕉️', 'जन्म कुंडली', 'Birth chart', 'kundli'], ['💞', 'कुंडली मिलान', 'Kundli matching', 'milan'], ['❓', 'प्रश्न कुंडली', 'Prashna', 'prashna'], ['◷', 'भूतकाल विचार', 'Past events', 'bhut'],
    ['💍', 'विवाह मुहूर्त', 'Wedding muhurat', 'm-vivah'], ['📜', 'विवाह गोत्र फ़ॉर्म', 'Wedding gotra form', 'gotra'], ['🏠', 'गृहप्रवेश', 'Griha Pravesh', 'm-grihapravesh'], ['⛏️', 'भूमिपूजन', 'Bhoomi Pujan', 'm-bhoomipujan'],
    ['🏪', 'व्यापार आरम्भ', 'Business opening', 'm-vyapar'], ['🚗', 'वाहन मुहूर्त', 'Vehicle muhurat', 'm-vahan'], ['🛕', 'देव प्रतिष्ठा', 'Deity Pratishtha', 'm-pratishtha'], ['🪔', 'संस्कार · पूजा · अन्य', 'Samskara · puja · all', '']];
  function srv(en) { var l = en ? 'en' : 'hi'; return '<div class="srv"><div class="srh">' + (en ? '👆 Tap a service — fill the form and send it to us on WhatsApp' : '👆 जिस सेवा हेतु चाहिए, उस चिह्न को स्पर्श करें — फ़ॉर्म भरकर हमें WhatsApp पर भेजें') + '</div><div class="srg">' +
    SRV.map(function (x) { return '<div class="sri" data-u="' + SITE + '/yajman/' + (x[3] ? '?f=' + x[3] + '&l=' + l : '?l=' + l) + '"><span>' + x[0] + '</span><b>' + (en ? x[2] : x[1]) + '</b></div>'; }).join('') + '</div></div>'; }
  function sig(en) {
    return '<div class="sig"><div class="sg1"><img src="' + ACH + '" alt=""><div><div class="nm">' + (en ? 'Acharya Shri Hinalbhai Bhogayata' : 'आचार्य श्री हिनलभाई भोगायता') + '</div><div>M.A., B.Ed. · ' + (en ? 'Sanskrit · Dharmashastra · Jyotish · Vastu' : 'संस्कृत · धर्मशास्त्र · ज्योतिष · वास्तु') + '</div><div style="color:#7a1520;font-weight:700">' + (en ? 'Niyati — Hindu Religious Work Services' : 'नियति — हिन्दू धार्मिक कार्य सेवा') + '</div>' +
      '<div class="web">' + IC.web.replace('class="ic"', 'class="ic" style="display:inline-block;vertical-align:-6px;margin-right:4px"') + ' niyatiweddings.co.uk · ' + IC.wa.replace('class="ic"', 'class="ic" style="display:inline-block;vertical-align:-6px;margin:0 4px"') + '07459088180</div></div></div>' + srv(en) + sbar(en) + '</div>';
  }

  function css() { if (document.getElementById('npdfCss')) return; var s = document.createElement('style'); s.id = 'npdfCss'; s.textContent = CSS; document.head.appendChild(s); if (!document.getElementById('npdfFont')) { var l = document.createElement('link'); l.id = 'npdfFont'; l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Yatra+One&family=Mukta:wght@400;500;600;700&family=Poppins:wght@500;600;700&display=swap'; document.head.appendChild(l); } }
  var H = {
    esc: esc,
    meta: function (rows) { var r = rows.filter(function (x) { return x && x[1]; }), out = ''; for (var i = 0; i < r.length; i += 2) { var a = r[i], b = r[i + 1]; out += '<tr><td>' + esc(a[0]) + '</td><td' + (b ? '' : ' colspan="3"') + '>' + esc(a[1]) + '</td>' + (b ? '<td>' + esc(b[0]) + '</td><td>' + esc(b[1]) + '</td>' : '') + '</tr>'; } return '<table class="meta">' + out + '</table>'; },
    h2: function (t, c) { return '<h2 style="--hc:' + (c || '#7a1520') + '">' + esc(t) + '</h2>'; },
    sum: function (items) { return '<div class="sum">' + items.map(function (x) { return '<div><b>' + esc(x[0]) + '</b><small>' + esc(x[1]) + '</small></div>'; }).join('') + '</div>'; },
    table: function (head, rows) { return '<table class="tb"><thead><tr>' + head.map(function (h) { return '<th>' + esc(h) + '</th>'; }).join('') + '</tr></thead><tbody>' + rows.map(function (r) { return '<tr>' + r.map(function (c) { return '<td>' + c + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table>'; },
    note: function (html) { return '<p class="note">' + html + '</p>'; }
  };
  /*en-tr*/ /* अंग्रेज़ी PDF: वही गणना, शब्द अंग्रेज़ी में (शब्दकोश tools/pdf/en_dict.txt से) */
  var EN_D = "जनवरी=January|फ़रवरी=February|फरवरी=February|मार्च=March|अप्रैल=April|मई=May|जून=June|जुलाई=July|अगस्त=August|सितंबर=September|सितम्बर=September|अक्टूबर=October|नवंबर=November|नवम्बर=November|दिसंबर=December|दिसम्बर=December|रविवार=Sunday|सोमवार=Monday|मंगलवार=Tuesday|बुधवार=Wednesday|गुरुवार=Thursday|गुरूवार=Thursday|शुक्रवार=Friday|शनिवार=Saturday|प्रतिपदा=Pratipada|द्वितीया=Dwitiya|तृतीया=Tritiya|चतुर्थी=Chaturthi|पंचमी=Panchami|षष्ठी=Shashthi|सप्तमी=Saptami|अष्टमी=Ashtami|नवमी=Navami|दशमी=Dashami|एकादशी=Ekadashi|द्वादशी=Dwadashi|त्रयोदशी=Trayodashi|चतुर्दशी=Chaturdashi|पूर्णिमा=Purnima|अमावस्या=Amavasya|शुक्ल पक्ष=Shukla Paksha|कृष्ण पक्ष=Krishna Paksha|शुक्ल=Shukla|कृष्ण=Krishna|शु.=Sh.|कृ.=Kr.|पक्ष=Paksha|अश्विनी=Ashwini|भरणी=Bharani|कृत्तिका=Krittika|रोहिणी=Rohini|मृगशिरा=Mrigashira|मृगशीर्ष=Mrigashira|आर्द्रा=Ardra|पुनर्वसु=Punarvasu|पुष्य=Pushya|आश्लेषा=Ashlesha|मघा=Magha|पूर्वा फाल्गुनी=Purva Phalguni|उत्तरा फाल्गुनी=Uttara Phalguni|हस्त=Hasta|चित्रा=Chitra|स्वाती=Swati|स्वाति=Swati|विशाखा=Vishakha|अनुराधा=Anuradha|ज्येष्ठा=Jyeshtha|मूल=Mula|पूर्वाषाढ़ा=Purva Ashadha|उत्तराषाढ़ा=Uttara Ashadha|श्रवण=Shravana|धनिष्ठा=Dhanishtha|शतभिषा=Shatabhisha|शतभिषक्=Shatabhisha|पूर्वा भाद्रपद=Purva Bhadrapada|उत्तरा भाद्रपद=Uttara Bhadrapada|रेवती=Revati|पू.फा.=P.Phalguni|उ.फा.=U.Phalguni|पू.षा.=P.Ashadha|उ.षा.=U.Ashadha|पू.भा.=P.Bhadrapada|उ.भा.=U.Bhadrapada|अभिजित्=Abhijit|मेष=Aries|वृषभ=Taurus|वृष=Taurus|मिथुन=Gemini|कर्क=Cancer|सिंह=Leo|कन्या=Virgo|तुला=Libra|वृश्चिक=Scorpio|धनु=Sagittarius|मकर=Capricorn|कुम्भ=Aquarius|कुंभ=Aquarius|मीन=Pisces|चैत्र=Chaitra|वैशाख=Vaishakha|ज्येष्ठ=Jyeshtha|जेठ=Jyeshtha|आषाढ़=Ashadha|श्रावण=Shravana|भाद्रपद=Bhadrapada|आश्विन=Ashwin|आसो=Ashwin|कार्तिक=Kartika|कारतक=Kartika|मार्गशीर्ष=Margashirsha|मागशर=Margashirsha|पौष=Pausha|पोष=Pausha|माघ=Magha|महा=Magha|फाल्गुन=Phalguna|फागण=Phalguna|अधिक=Adhika|अमान्त=Amanta|पूर्णिमान्त=Purnimanta|विष्कुम्भ=Vishkumbha|प्रीति=Priti|आयुष्मान=Ayushman|सौभाग्य=Saubhagya|शोभन=Shobhana|अतिगण्ड=Atiganda|सुकर्मा=Sukarma|धृति=Dhriti|शूल=Shula|गण्ड=Ganda|वृद्धि=Vriddhi|ध्रुव=Dhruva|व्याघात=Vyaghata|हर्षण=Harshana|वज्र=Vajra|सिद्धि=Siddhi|व्यतीपात=Vyatipata|वरीयान=Variyan|परिघ=Parigha|शिव=Shiva|सिद्ध=Siddha|साध्य=Sadhya|ब्रह्म=Brahma|इन्द्र=Indra|वैधृति=Vaidhriti|बव=Bava|बालव=Balava|कौलव=Kaulava|तैतिल=Taitila|गर=Gara|वणिज=Vanija|विष्टि=Vishti|भद्रा=Bhadra|किंस्तुघ्न=Kimstughna|शकुनि=Shakuni|चतुष्पद=Chatushpada|नाग=Naga|उद्वेग=Udveg|चल=Chal|लाभ=Labh|अमृत=Amrit|रोग=Rog|शुभ चौघड़िया=Shubh Choghadiya|काल चौघड़िया=Kaal Choghadiya|चौघड़िया=Choghadiya|राहुकाल=Rahu Kaal|राहु काल=Rahu Kaal|गुलिक काल=Gulika Kaal|यमगण्ड=Yamaganda|अभिजित मुहूर्त=Abhijit Muhurta|चर=Movable|स्थिर=Fixed|द्विस्वभाव=Dual|सूर्य=Sun|चन्द्र=Moon|चंद्र=Moon|मंगल=Mars|बुध=Mercury|गुरु=Jupiter|शुक्र=Venus|शनि=Saturn|राहु=Rahu|केतु=Ketu|सूर्योदय=Sunrise|सूर्यास्त=Sunset|चन्द्रोदय=Moonrise|चन्द्रास्त=Moonset|चन्द्र-बल=Moon strength|तारा-बल=Tara strength|गुरु-बल=Jupiter strength|सूर्य-बल=Sun strength|चन्द्र बल=Moon strength|तारा बल=Tara strength|पूजा से=with puja|भाव=house|जन्म=Janma|सम्पत्=Sampat|विपत्=Vipat|क्षेम=Kshema|प्रत्यरि=Pratyari|साधक=Sadhaka|वध=Vadha|मित्र=Mitra|अतिमित्र=Ati-mitra|अगले दिन=next day|अगले दिन तक=until next day|तक=until|से=from|व=and|और=and|या=or|में=in|का=of|की=of|के=of|को=on|है=is|हैं=are|नहीं=not|भी=also|पर=on|लिए=for|हेतु=for|सहित=with|अनुसार=as per|यह=this|इस=this|वे=they|सभी=all|केवल=only|छपा=printed|छपी=printed|छपे=printed|मुहूर्त=Muhurat|शुभ मुहूर्त=Auspicious Muhurat|शुभ मुहूर्त पत्रक=Auspicious Muhurat Sheet|मुहूर्त पत्रक=Muhurat Sheet|शुभ=auspicious|उत्तम=Excellent|मध्यम=Medium|श्रेणी=Grade|सर्वश्रेष्ठ मुहूर्त=Best Muhurats|सर्वोत्तम समय=Best time|सम्पूर्ण शुभ अवधि=Full auspicious period|पूर्ण=Full|शुभ अवधि=Auspicious period|शुभ समय=Auspicious time|अन्य शुभ दिन=Other auspicious days|शुभ दिन=auspicious day|उत्तम मुहूर्त=Excellent muhurats|मध्यम मुहूर्त=Medium muhurat|शास्त्रोक्त दिन=Scriptural day|कुल-परम्परा=Family tradition|पंचांग-शुद्ध दिन=Panchang-pure days|व्यक्तिगत बल भी अनुकूल=Personal strength also favourable|व्यक्तिगत बल=Personal strength|चयनित शुभ मुहूर्त=Selected auspicious muhurats|शास्त्रीय काल=Scriptural period|कार्य=Ceremony|व्यक्ति=Person|स्थान=Place|समय-क्षेत्र=Time zone|अवधि=Period|गणना तिथि=Calculated on|दिनांक=Date|तारीख=Date|तिथि=Tithi|नक्षत्र=Nakshatra|योग=Yoga|करण=Karana|वार=Day|मास=month|लग्न=Lagna|राशि=Rashi|समय=Time|आधार=Basis|संस्कार=Sanskar|नाम=Name|वर=Groom|कन्या (वधू)=Bride|वधू=Bride|पंचांग=Panchang|ऋतु=Ritu|अयन=Ayana|उत्तरायण=Uttarayana|दक्षिणायन=Dakshinayana|संवत्=Samvat|वि.सं.=VS|शक=Shaka|दिन=day|रात्रि=Night|रात=night|आज=today|विवरण=Details|सारणी=Table|वर्ष=year|पृष्ठ=page|क्रमशः=continued|गुजरात समय=Gujarat time|आपकी चुनी अवधि:=Your chosen period:|आज से=from today|छह मास=six months|एक वर्ष=one year|नामाक्षर=Name syllable|वर्ण=Varna|संस्कार का स्थान=Venue|जन्म तिथि=Date of birth|जन्म समय=Time of birth|जन्म स्थान=Place of birth|मुहूर्त चिन्तामणि=Muhurta Chintamani|प्रकरण=chapter|वास्तु=Vastu|गृहप्रवेश=Griha Pravesh|गृहारम्भ=house construction|भूमिपूजन=Bhoomi Pujan|नक्षत्र प्रकरण=Nakshatra chapter|क्रय-विक्रय=buying and selling|आपण-आरम्भ=opening a shop|वाहन=vehicle|विवाह प्रकरण=Vivah chapter|संस्कार प्रकरण=Sanskar chapter|पारस्कर गृह्यसूत्र=Paraskara Grihya Sutra|गृह्यसूत्र=Grihya Sutra|काल हेतु=for the period|वर-कन्या का बल=Strength of the bride and groom|गणना निरयण (लाहिड़ी अयनांश), कार्य-स्थल के सूर्योदय से=Calculation: sidereal (Lahiri ayanamsha), from sunrise at the venue|गणना निरयण (लाहिड़ी अयनांश), संस्कार-स्थल के सूर्योदय से=Calculation: sidereal (Lahiri ayanamsha), from sunrise at the venue|ग्रंथोक्त उत्तम लग्न + शुभ / अमृत / लाभ चौघड़िया=excellent Lagna per the texts + Shubh / Amrit / Labh Choghadiya|अन्तिम निर्णय आचार्य कुल-परम्परा देखकर करें=The Acharya takes the final decision considering the family tradition|लाहिड़ी अयनांश=Lahiri ayanamsha|निरयण=sidereal|अन्तिम निर्णय=final decision|आचार्य=Acharya|संदेश प्रत्यक्ष पंचांग सं.=Sandesh Pratyaksh Panchang VS|संदेश प्रत्यक्ष पंचांग=Sandesh Pratyaksh Panchang|संदेश पंचांग=Sandesh Panchang|हरिलाल प्रेस पंचांग=Harilal Press Panchang|सं.=VS|नियति गणना में भी=also in Niyati's calculation|केवल पंचांग में=Panchang only|नियति गणना=Niyati calculation|नियति=Niyati|गुजरात=Gujarat|भारत=India|समय (गुजरात)=Time (Gujarat)|पंचांग अनुसार=as per Panchang|पंचांग में छपा=printed in the Panchang|में भी छपा=also printed in|वास्तु-कळश (गृहप्रवेश)=Vastu-Kalash (Griha Pravesh)|वास्तु-कळश=Vastu-Kalash|खात (भूमिपूजन / नींव)=Khat (Bhoomi Pujan / foundation)|खात=Khat|देव प्रतिष्ठा मुहूर्त=Deva Pratishtha Muhurat|देव प्रतिष्ठा=Deva Pratishtha|सर्व देव=All deities|विष्णु सिवाय सर्व देव=All deities except Vishnu|देवी और विष्णु=Devi and Vishnu|केवल महादेव=Mahadev (Shiva) only|पंचांग में छपी देव प्रतिष्ठा की तारीखें=Deva Pratishtha dates printed in the Panchang|समय गुजरात (भारत) के अनुसार=Times as per Gujarat (India)|समय गुजरात (भारत) के सूर्योदय अनुसार=Times as per sunrise in Gujarat (India)|तारीखें=dates|पंचांग विवरण=Panchang details|सिंहस्थ गुरु के कारण कार्तिक व मार्गशीर्ष में वास्तु मुहूर्त नहीं=no Vastu muhurat in Kartika and Margashirsha (Jupiter in Leo — Simhastha)|सिंहस्थ गुरु (मघा से पूर्वा फाल्गुनी प्रथम चरण) के कारण कार्तिक व मार्गशीर्ष में खात मुहूर्त नहीं=no Khat muhurat in Kartika and Margashirsha (Jupiter in Leo — Simhastha)|मीनार्क=Meenark (Sun in Pisces)|धनार्क=Dhanark (Sun in Sagittarius)|मिथुन संक्रान्ति=Sun in Gemini|कन्या संक्रान्ति=Sun in Virgo|धनु संक्रान्ति (धनार्क)=Sun in Sagittarius (Dhanark)|शुक्र लोप=Venus combust|गुरु लोप=Jupiter combust|संक्रान्ति=Sankranti|सिंहस्थ गुरु=Simhastha Jupiter|बुधवार / बारस मुहूर्त=Wednesday / Dwadashi muhurat|बारस=Dwadashi|सूर्योदय से अगले दिन=from sunrise to next day|समय पंचांग में नहीं छपा=time not printed in the Panchang|पंचांग में 18-06 छपा है, पर शनिवार व पूर्णिमा-मूल 19-06 को है=The Panchang prints 18-06, but Saturday with Purnima and Mula falls on 19-06|पंचांग में चतुर्थी छपी; सूर्योदय पर पंचमी=The Panchang prints Chaturthi; Panchami at sunrise|फिर=then|दैनिक=Daily|दैनिक पंचांग=Daily Panchang|विषय=Item|संवत=Samvat|विक्रम=Vikram|गुलिक=Gulika|यम=Yama|खरमास=Kharmas|मलमास=Malamas|अशुभ=inauspicious|काल=Kaal|स्थल=venue|कार्य-स्थल=venue|संस्कार-स्थल=venue|देखकर करें=considering|न हो सके तो=if not possible, then|एक=one|जनोई (यज्ञोपवीत) मुहूर्त=Janoi (Yajnopavita) Muhurat|जनोई=Janoi|यज्ञोपवीत=Yajnopavita|गुजराती पंचांग=Gujarati Panchang|गुजराती=Gujarati|जनोईनां मुहूर्तो=Janoi muhurats|पंचांग में दी गई तिथियाँ=dates given in the Panchang|जातक का चन्द्र-बल / गुरु-बल अलग से देखें=check the person's Moon and Jupiter strength separately|तिथियाँ=dates|जातक=person|अलग से=separately|देखें=see|गणना=Calculation|स्थिति=Position|घड़ी=Ghadi|दिशा=Direction|दिशाशूल=Dishashool|चन्द्र राशि=Moon sign|सूर्य राशि=Sun sign|नक्षत्र स्वामी=Nakshatra lord|पाद=pada|चरण=pada|अक्षर=syllable|ग्रह=Planet|दोष=Dosha|शान्ति=Shanti|पूजा=Puja|वर्ज्य=avoid|त्याज्य=to avoid|श्रेष्ठ=best|ग्राह्य=acceptable|मुहूर्त का समय=Muhurat time|अभिजित=Abhijit|होलाष्टक=Holashtak|चातुर्मास=Chaturmas|पितृपक्ष=Pitru Paksha|अस्त=combust|उदय=rise|ग्रहण=eclipse|संक्रांति=Sankranti|पर्व=festival|व्रत=vrat|उत्सव=festival|जन्म से=from birth|मास पर=month|विवाह=Marriage|विवाह मुहूर्त=Marriage Muhurat|विवाह-स्थल=Wedding venue|शुभ विवाह तिथियाँ=auspicious wedding dates|वर-वधू=bride and groom|वर-कन्या=bride and groom|अनुकूल नहीं=not favourable|अनुकूल=favourable|पंचांग की तारीखें=Panchang dates|वर-वधू के लिए शुभ=auspicious for the couple|नियम=Rule|बाद=after|पहले=before|शेष=rest|वर व वधू दोनों की राशि से चन्द्र 4, 8, 12वें न हो=Moon must not be 4th, 8th or 12th from the Rashi of either the groom or the bride|वर की राशि से सूर्य 4, 8, 12वें न हो=Sun must not be 4th, 8th or 12th from the groom's Rashi|वधू की राशि से गुरु 4, 8, 12वें न हो=Jupiter must not be 4th, 8th or 12th from the bride's Rashi|गणना निरयण (लाहिड़ी अयनांश), विवाह-स्थल के सूर्योदय से=Calculation: sidereal (Lahiri ayanamsha), from sunrise at the wedding venue|तारीखें ऊपर लिखे पंचांग से ली गई हैं=The dates are taken from the Panchangs listed above|दोनों=both|न हो=not be", EN_M = null, EN_RE = null, EN_RL = null;
  function enInit() { EN_M = {}; EN_D.split('|').forEach(function (kv) { var i = kv.indexOf('='); if (i > 0) EN_M[kv.slice(0, i)] = kv.slice(i + 1); });
    var ks = Object.keys(EN_M).sort(function (a, b) { return b.length - a.length; }).map(function (k) { return k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); });
    EN_RE = new RegExp('(^|[^\\u0900-\\u097F])(' + ks.join('|') + ')(?![\\u0900-\\u097F])', 'g');
    var lk = Object.keys(EN_M).filter(function (k) { return k.length >= 14 && k.indexOf(' ') > 0; }).sort(function (a, b) { return b.length - a.length; }).map(function (k) { return k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); });
    EN_RL = new RegExp('(^|[^\\u0900-\\u097F])(' + lk.join('|') + ')(?![\\u0900-\\u097F])', 'g'); }
  function ordEn(n) { n = +n; var s = (n % 100 > 10 && n % 100 < 14) ? 'th' : ({ 1: 'st', 2: 'nd', 3: 'rd' }[n % 10] || 'th'); return n + s; }
  function toEn(s) {
    if (s == null) return s; if (!EN_M) enInit(); s = String(s);
    if (!/[\u0900-\u097F]/.test(s)) return s;
    s = s.replace(/।/g, '.').replace(/॥/g, '');
    s = s.replace(/[०-९]/g, function (c) { return '०१२३४५६७८९'.indexOf(c); });
    s = s.replace(EN_RL, function (m, p, k) { return p + EN_M[k]; });
    s = s.replace(/[\u0900-\u097F][\u0900-\u097F .,/-]*\s*\(([A-Za-z][^()\u0900-\u097F]*)\)/g, '$1');
    s = s.replace(/(\d+)\s?(वाँ|वें|वां|ला|रा|था|ठा|वीं|वी)(?![\u0900-\u097F])/g, function (m, n) { return ordEn(n); });
    s = s.replace(/(\d{1,2}:\d\d|सूर्योदय) से (अगले दिन )?(\d{1,2}:\d\d)( तक)?/g, function (m, a, nx, b) { return a + ' to ' + b + (nx ? ' (next day)' : ''); });
    s = s.replace(/(\d) से (\d)/g, '$1 to $2'); s = s.replace(/(\d{1,2}:\d\d(?:\s*\(अगले दिन\))?) तक/g, 'until $1'); s = s.replace(/(\d{1,2}:\d\d) तक/g, 'until $1').replace(/(\d{1,2}:\d\d) से/g, 'from $1');
    s = s.replace(/(संदेश प्रत्यक्ष पंचांग सं\. \d+|संदेश पंचांग|हरिलाल प्रेस पंचांग|पंचांग) में (भी )?छपा/g, function (m, a, bh) { return (bh ? 'Also printed in ' : 'Printed in ') + a; });
    s = s.replace(/(\d{1,2}:\d\d) के बाद/g, 'after $1').replace(/(\d{1,2}:\d\d) से पहले/g, 'before $1');
    s = s.replace(/([\u0900-\u097F]+) की राशि से/g, "from $1's Rashi").replace(/([\u0900-\u097F]+) से (\d+(?:st|nd|rd|th))/g, '$2 from $1');
    s = s.replace(/([\u0900-\u097F]+) ([\u0900-\u097F]+) में(?![\u0900-\u097F])/g, function (m, a, b) { return EN_M[a + ' ' + b] ? 'in ' + a + ' ' + b : a + ' in ' + b; });
    s = s.replace(EN_RE, function (m, p, k) { return p + EN_M[k]; });
    s = s.replace(EN_RE, function (m, p, k) { return p + EN_M[k]; });
    return s.replace(/(^|[^\w])([A-Z][\w-]*) · \2(?![\w])/g, '$1$2').replace(/([A-Z][\w-]*) \(\1\)/g, '$1');
  }
  function enHtml(html) {
    var w = document.createElement('div'); w.innerHTML = html;
    var tw = document.createTreeWalker(w, NodeFilter.SHOW_TEXT), n, a = []; while ((n = tw.nextNode())) a.push(n);
    a.forEach(function (x) { if (/[\u0900-\u097F]/.test(x.nodeValue)) x.nodeValue = toEn(x.nodeValue); });
    return w.innerHTML;
  }
  var enAt = 0;
  function isEn() { return Date.now() - enAt < 6000; }
  /* हर PDF बटन के साथ "English" बटन — वही काम, PDF अंग्रेज़ी में */
  function dual(btn) {
    if (!btn || btn.dataset.dual) return; btn.dataset.dual = '1';
    var h = btn.textContent.replace(/\s+/g, ' ').trim(); btn.textContent = h + ' · हिंदी';
    var e = btn.cloneNode(false); e.removeAttribute('id'); e.removeAttribute('onclick'); e.textContent = h.replace(/PDF.*$/, 'PDF') + ' · English'; e.dataset.dual = 'en'; e.setAttribute('lang', 'en');
    btn.addEventListener('click', function () { if (!btn._viaEn) enAt = 0; btn._viaEn = false; }, true);
    e.addEventListener('click', function () { if (btn.disabled) return; enAt = Date.now(); btn._viaEn = true; btn.click(); });
    btn.after(e); return e;
  }
  /*/en-tr*/
  async function make(o) {
    var msg = o.msg || { textContent: '' }, say = function (t) { msg.textContent = t; };
    var en = isEn() || !!o.en; enAt = 0; var L = function (h, e) { return en ? e : h; }; if (en) { o = Object.assign({}, o, { title: toEn(o.title), sub: toEn(o.sub), blocks: o.blocks.map(enHtml) }); } css(); say(L('PDF बन रही है…', 'Making the PDF…'));
    if (!window.html2canvas) await ls(V + 'html2canvas.min.js');
    if (!window.jspdf) await ls(V + 'jspdf.umd.min.js');
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    var host = document.getElementById('npdfh'); if (!host) { host = document.createElement('div'); host.id = 'npdfh'; document.body.appendChild(host); }
    host.innerHTML = '';
    try {
      var pages = [], LIM = 1123 - 72, hd = head(o.title, o.sub, en);
      var bot = function (pg) { var t0 = pg.getBoundingClientRect().top, m = 0; [].forEach.call(pg.querySelector('.bd').children, function (c) { m = Math.max(m, c.getBoundingClientRect().bottom - t0); }); return m; };
      var newPage = function () { var p = document.createElement('div'); p.className = 'npg'; p.innerHTML = hd + '<div class="bd"></div>' + foot(en); host.appendChild(p); pages.push(p); return p.querySelector('.bd'); };
      var bd = newPage(), blocks = o.blocks.concat(o.noSig ? [] : [sig(en)]);
      for (var k = 0; k < blocks.length; k++) {
        var w = document.createElement('div'); w.innerHTML = blocks[k]; var el = w.childElementCount === 1 ? w.firstElementChild : w; bd.appendChild(el);
        if (bot(pages[pages.length - 1]) > LIM && bd.childElementCount > 1) {
          bd.removeChild(el); var pv = bd.lastElementChild, mv = pv && pv.tagName === 'H2' ? pv : null; if (mv) bd.removeChild(mv);
          bd = newPage(); if (mv) bd.appendChild(mv); bd.appendChild(el);
        }
      }
      if (document.fonts && document.fonts.ready) await document.fonts.ready;
      await Promise.all([].map.call(host.querySelectorAll('img'), function (i) { return i.decode ? i.decode().catch(function () {}) : 0; }));
      var pdf = new window.jspdf.jsPDF({ unit: 'mm', format: 'a4', orientation: 'portrait', compress: true });
      pdf.setProperties({ title: o.title, author: 'Niyati', creator: 'Niyati' });
      var sc = o.scale || (Math.min(screen.width, screen.height) < 700 ? 2.4 : 3);
      for (var i = 0; i < pages.length; i++) {
        pages[i].querySelector('.pno').textContent = (i + 1) + ' / ' + pages.length; say(L('PDF बन रही है… पृष्ठ ', 'Making the PDF… page ') + (i + 1) + ' / ' + pages.length);
        var cv = await window.html2canvas(pages[i], { scale: sc, backgroundColor: '#ffffff', useCORS: true, logging: false, width: 794, height: 1123, windowWidth: 794 });
        if (i) pdf.addPage('a4', 'portrait'); pdf.addImage(cv.toDataURL('image/jpeg', .93), 'JPEG', 0, 0, 210, 297, undefined, 'FAST'); cv.width = cv.height = 0;
        var P0 = pages[i].getBoundingClientRect(), k2 = 210 / 794; [].forEach.call(pages[i].querySelectorAll('[data-u]'), function (e) { var r = e.getBoundingClientRect(); try { pdf.link((r.left - P0.left) * k2, (r.top - P0.top) * k2, r.width * k2, r.height * k2, { url: e.getAttribute('data-u') }); } catch (x) { } });
      }
      var blob = pdf.output('blob'), fn = o.filename || 'Niyati.pdf', url = URL.createObjectURL(blob), a = document.createElement('a');
      a.href = url; a.download = fn; document.body.appendChild(a); a.click(); a.remove();
      if (msg.innerHTML !== undefined) msg.innerHTML = L('✓ PDF तैयार — ', '✓ PDF ready — ') + '<a href="' + url + '" target="_blank" rel="noopener">' + esc(fn) + '</a>' + (/iPhone|iPad/.test(navigator.userAgent) ? '<br><small>' + L('iPhone: PDF खुलने पर Share ⬆️ से WhatsApp / Files में भेजें।', 'iPhone: open the PDF, then use Share ⬆️ to send it to WhatsApp / Files.') + '</small>' : '');
      if (msg.appendChild) wa(blob, fn, msg, en);
      return { pages: pages.length, blob: blob };
    } catch (e) { console.error(e); say(L('⚠️ PDF नहीं बन सकी — फिर प्रयास करें।', '⚠️ Could not make the PDF — please try again.')); throw e; }
    finally { host.innerHTML = ''; }
  }
  /* WhatsApp पर सीधे भेजें — iPhone/Android पर share-sheet (फ़ाइल सहित), अन्यथा wa.me */
  function wa(blob, fn, el, en, text) {
    if (!el || !blob) return; var L = function (h, e) { return en ? e : h; };
    [].slice.call(el.querySelectorAll('.npdf-wa')).forEach(function (x) { x.remove(); });
    var file = null, can = false; try { file = new File([blob], fn, { type: 'application/pdf' }); can = !!(navigator.canShare && navigator.canShare({ files: [file] })); } catch (e) { }
    var msg = text || L('नियति — हिन्दू धार्मिक कार्य सेवा · niyatiweddings.co.uk · WhatsApp 07459088180', 'Niyati Hindu Religious Work Services · niyatiweddings.co.uk · WhatsApp 07459088180');
    var w = document.createElement('div'); w.className = 'npdf-wa'; w.style.cssText = 'margin:10px 0 4px';
    var b = document.createElement('button'); b.type = 'button';
    b.style.cssText = 'display:inline-flex;align-items:center;gap:8px;padding:10px 20px;border:0;border-radius:999px;background:#25d366;color:#fff;font:700 16px/1.2 Mukta,"Noto Sans Devanagari",sans-serif;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.2);touch-action:manipulation';
    b.innerHTML = '<span style="display:inline-flex;width:24px;height:24px">' + IC.wa.replace('class="ic" width="22" height="22"', 'width="24" height="24"') + '</span>' + L('WhatsApp पर भेजें', 'Send on WhatsApp');
    b.onclick = function () { if (can) { navigator.share({ files: [file] }).catch(function () { }); return; } var u = URL.createObjectURL(blob), a = document.createElement('a'); a.href = u; a.download = fn; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(u); }, 60000); var n = w.querySelector('.npdf-n') || w.appendChild(document.createElement('p')); n.className = 'npdf-n'; n.style.cssText = 'margin:6px 0 0;font:500 14px/1.4 Mukta,sans-serif;color:#5a3a22'; n.textContent = L('PDF सहेज ली गई है (' + fn + ') — WhatsApp खोलकर 📎 से यही PDF भेजें।', 'PDF saved (' + fn + ') — open WhatsApp and attach it with 📎.'); };
    w.appendChild(b); el.appendChild(w);
  }
  try { css(); } catch (e) { }
  window.NPDF = { make: make, wa: wa, toEn: toEn, enHtml: enHtml, isEn: isEn, dual: dual, h: H, head: head, foot: foot, sig: sig, sbar: sbar, css: css, IC: IC };
})();
