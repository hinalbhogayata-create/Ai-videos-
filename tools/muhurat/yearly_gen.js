// वार्षिक पंचांग व मुहूर्त-सूची (2026–2030) — UK (लन्दन) व भारत (अहमदाबाद) दोनों के लिए पहले से गणना।
// Niyati का अपना इंजन (namkaran/lib/astro.js + muhurta.js) — निरयण, लाहिड़ी; उदय-तिथि। केवल तारीखें (समय नहीं)।
// Usage: node yearly_gen.js <gh-pages dir> [fromYear] [toYear]
const fs = require('fs'), path = require('path');
const G = process.argv[2], Y0 = +(process.argv[3] || 2026), Y1 = +(process.argv[4] || 2030);
global.window = globalThis;
require(path.join(G, 'namkaran/lib/astro.js'));
require(path.join(G, 'namkaran/lib/muhurta.js'));
const M = globalThis.Muhurta;
M.setTradition('north');
const LOCS = { uk: { lat: 51.5074, lon: -0.1278, zone: 'Europe/London', name: 'London' },
               in: { lat: 23.0225, lon: 72.5714, zone: 'Asia/Kolkata', name: 'Ahmedabad' } };
const TYPES = ['vivah', 'grihapravesh', 'bhoomipujan', 'vyapar', 'vahan', 'upanayan', 'mundan', 'annaprashan', 'karnavedh', 'vidyarambh', 'namkaran'];
const out = { from: Y0, to: Y1, types: TYPES, loc: {} };
for (const [k, loc] of Object.entries(LOCS)) {
  const L = { name: loc.name, zone: loc.zone, days: {}, mu: {} };
  for (const t of TYPES) L.mu[t] = [];
  let prevSun = null, prevKey = null;
  for (let y = Y0; y <= Y1; y++) for (let m = 1; m <= 12; m++) {
    const nd = new Date(Date.UTC(y, m, 0)).getUTCDate();
    for (let d = 1; d <= nd; d++) {
      const di = M.dayInfo(y, m, d, loc, 10);
      if (!di) continue;
      const s = di.samples[0], f = di.flags;
      const key = `${y}${String(m).padStart(2, '0')}${String(d).padStart(2, '0')}`;
      // दैनिक: [उदय-तिथि(1-30), नक्षत्र(0-26), अमान्त मास(0-11), अधिक(0/1), सूर्य राशि, ध्वज]
      let fl = 0;
      if (f.kharmas) fl |= 1; if (f.chaturmas) fl |= 2; if (f.holashtak) fl |= 4; if (f.pitru) fl |= 8; if (f.guruAst) fl |= 16; if (f.shukraAst) fl |= 32; if (f.jupSign === 4) fl |= 128; // सिंहस्थ गुरु
      L.days[key] = [s.t, s.nk, f.month, f.adhika ? 1 : 0, f.sunSign, fl];
      // संक्रान्ति: स्थानीय मध्यरात्रि पर सूर्य राशि — आज की मध्यरात्रि पर बदली मिली तो संक्रमण कल (पिछली तारीख) को हुआ
      const midSign = Math.floor(globalThis.Astro.siderealPositionsAt(di.rise - di.riseMin / 1440).Sun / 30);
      if (prevSun !== null && midSign !== prevSun && L.days[prevKey]) L.days[prevKey][5] |= 64;
      prevSun = midSign; prevKey = key;
      for (const t of TYPES) { const r = M.evalDay(M.byId[t], di); if (r) L.mu[t].push(key + (r.grade === 'uttam' ? 'u' : 'm')); }
    }
    process.stderr.write(`${k} ${y}-${m}\r`);
  }
  out.loc[k] = L;
}
const dst = path.join(G, 'muhurat/yearly_data.js');
fs.writeFileSync(dst, '/* वार्षिक पंचांग व मुहूर्त — नियति गणना (स्वतः बना, yearly_gen.js) */\nwindow.YEARLY=' + JSON.stringify(out) + ';\n');
console.log('\nwrote', dst, fs.statSync(dst).size);
