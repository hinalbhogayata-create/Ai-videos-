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
    '.npg .ft{position:absolute;left:0;right:0;bottom:0;height:54px;display:flex;align-items:center;gap:10px;padding:0 44px;background:#5c0f12;color:#f6e3c0;font-size:12.5px}' +
    '.npg .ft img{width:36px;height:36px;border-radius:50%;object-fit:cover;object-position:top;border:2px solid #d9ad3c;background:#f6e3b8}' +
    '.npg .ft .fn{flex:1;line-height:1.3}.npg .ft .fn b{display:block;color:#ffe3a3;font-size:13.5px}.npg .ft .so{display:flex;gap:6px}.npg .ft .pno{color:#ffe3a3;font-weight:700;margin-left:6px}' +
    '.npg .ic{width:22px;height:22px;display:block}' +
    '.npg .sig{margin-top:18px;padding:16px 18px 14px;border-radius:14px;background:linear-gradient(110deg,#fff8e7,#fde7b8);border:1px solid #d9ad3c}' +
    '.npg .sg1{display:flex;gap:18px;align-items:center}.npg .sg1>div{flex:1;min-width:0}' +
    '.npg .sig .sg1>img{width:104px;height:104px;border-radius:50%;object-fit:cover;object-position:top;border:4px solid #fff;box-shadow:0 0 0 3px #d9ad3c;flex:none}' +
    '.npg .sig .nm{font:400 26px/1.2 "Yatra One",serif;color:#7a1520}' +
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
  function foot(en) { return '<div class="ft"><img src="' + ACH + '" alt=""><div class="fn"><b>' + (en ? 'Acharya Shri Hinalbhai Bhogayata' : 'आचार्य श्री हिनलभाई भोगायता') + '</b>niyatiweddings.co.uk · WhatsApp 07459088180</div><div class="so">' + IC.ig + IC.yt + IC.fb + IC.wa + '</div><span class="pno"></span></div>'; }
  /*sbar-html*/function sbar(en) { return '<div class="sbar"><div class="sic">' + IC.fb + IC.wa + IC.ig + IC.yt + '</div><div class="sid"><b>Niyati Hindu Religious Work Services</b><small>Facebook · WhatsApp · Instagram · YouTube — ' + (en ? 'one name (ID) on every platform' : 'सभी पर इसी एक नाम (ID) से जुड़ें') + '</small></div></div>'; }/*/sbar-html*/
  function sig(en) {
    return '<div class="sig"><div class="sg1"><img src="' + ACH + '" alt=""><div><div class="nm">' + (en ? 'Acharya Shri Hinalbhai Bhogayata' : 'आचार्य श्री हिनलभाई भोगायता') + '</div><div>M.A., B.Ed. · ' + (en ? 'Sanskrit · Dharmashastra · Jyotish · Vastu' : 'संस्कृत · धर्मशास्त्र · ज्योतिष · वास्तु') + '</div><div style="color:#7a1520;font-weight:700">' + (en ? 'Niyati — Hindu Religious Work Services' : 'नियति — हिन्दू धार्मिक कार्य सेवा') + '</div>' +
      '<div class="web">' + IC.web.replace('class="ic"', 'class="ic" style="display:inline-block;vertical-align:-6px;margin-right:4px"') + ' niyatiweddings.co.uk · ' + IC.wa.replace('class="ic"', 'class="ic" style="display:inline-block;vertical-align:-6px;margin:0 4px"') + '07459088180</div></div></div>' + sbar(en) + '</div>';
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
  async function make(o) {
    var msg = o.msg || { textContent: '' }, say = function (t) { msg.textContent = t; };
    var en = !!o.en, L = function (h, e) { return en ? e : h; }; css(); say(L('PDF बन रही है…', 'Making the PDF…'));
    if (!window.html2canvas) await ls(V + 'html2canvas.min.js');
    if (!window.jspdf) await ls(V + 'jspdf.umd.min.js');
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    var host = document.getElementById('npdfh'); if (!host) { host = document.createElement('div'); host.id = 'npdfh'; document.body.appendChild(host); }
    host.innerHTML = '';
    try {
      var pages = [], LIM = 1123 - 72, hd = head(o.title, o.sub, o.en);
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
    b.onclick = function () { if (can) navigator.share({ files: [file], title: fn, text: msg }).catch(function () { }); else window.open('https://wa.me/?text=' + encodeURIComponent(msg + ' — ' + L('PDF (डाउनलोड से) संलग्न करें', 'attach the PDF (from Downloads)')), '_blank'); };
    w.appendChild(b); el.appendChild(w);
  }
  try { css(); } catch (e) { }
  window.NPDF = { make: make, wa: wa, h: H, head: head, foot: foot, sig: sig, sbar: sbar, css: css, IC: IC };
})();
