/* Copied from the Niyati Kundli app (kundli/js/astro.js, gh-pages c8827b1) for the separate Namkaran page. */
/*
 * astro.js — ज्योतिषीय गणना इंजन (सायन ग्रह-स्थिति → निरयण / लाहिरी अयनांश)
 * ग्रह-स्थिति: Paul Schlyter की कक्षीय-तत्व विधि (चन्द्र, गुरु, शनि के मुख्य विक्षोभ सहित)
 * सटीकता: सूर्य व चन्द्र — Meeus/VSOP87/ELP उच्च-परिशुद्धता (Swiss Ephemeris से ±0.003°); ग्रह ~1-2 कला।
 */
(function (root) {
  "use strict";
  const D2R = Math.PI / 180, R2D = 180 / Math.PI;
  const norm = (x) => ((x % 360) + 360) % 360;
  const sind = (x) => Math.sin(x * D2R), cosd = (x) => Math.cos(x * D2R);
  const atan2d = (y, x) => Math.atan2(y, x) * R2D;

  // ---------- जूलियन दिवस ----------
  function julianDay(y, m, d, hourUT) {
    if (m <= 2) { y -= 1; m += 12; }
    const A = Math.floor(y / 100);
    const B = (y > 1582 || (y === 1582 && (m > 10 || (m === 10 && d >= 15)))) ? 2 - A + Math.floor(A / 4) : 0;
    return Math.floor(365.25 * (y + 4716)) + Math.floor(30.6001 * (m + 1)) + d + B - 1524.5 + hourUT / 24;
  }
  function jdToDate(jd) { return new Date((jd - 2440587.5) * 86400000); }
  function dateToJd(date) { return date.getTime() / 86400000 + 2440587.5; }

  // ---------- लाहिरी अयनांश ----------
  function ayanamsaLahiri(jd) {
    const T = (jd - 2451545.0) / 36525;
    // J2000 पर 23°51'11" ; वार्षिक अयन-गति ~50.29"
    // Swiss Ephemeris (SIDM_LAHIRI) से मिलान हेतु +0.0039° संशोधन
    return 23.85695 + 1.39741 * T + 0.000308 * T * T;
  }

  // ---------- केप्लर ----------
  function solveKepler(M, e) {
    let E = M + e * R2D * sind(M) * (1 + e * cosd(M));
    for (let k = 0; k < 30; k++) {
      const dE = (E - e * R2D * sind(E) - M) / (1 - e * cosd(E));
      E -= dE;
      if (Math.abs(dE) < 1e-7) break;
    }
    return E;
  }

  function orbitalElements(name, d) {
    switch (name) {
      case "Sun": return { N: 0, i: 0, w: 282.9404 + 4.70935e-5 * d, a: 1, e: 0.016709 - 1.151e-9 * d, M: 356.047 + 0.9856002585 * d };
      case "Moon": return { N: 125.1228 - 0.0529538083 * d, i: 5.1454, w: 318.0634 + 0.1643573223 * d, a: 60.2666, e: 0.0549, M: 115.3654 + 13.0649929509 * d };
      case "Mercury": return { N: 48.3313 + 3.24587e-5 * d, i: 7.0047 + 5e-8 * d, w: 29.1241 + 1.01444e-5 * d, a: 0.387098, e: 0.205635 + 5.59e-10 * d, M: 168.6562 + 4.0923344368 * d };
      case "Venus": return { N: 76.6799 + 2.4659e-5 * d, i: 3.3946 + 2.75e-8 * d, w: 54.891 + 1.38374e-5 * d, a: 0.72333, e: 0.006773 - 1.302e-9 * d, M: 48.0052 + 1.6021302244 * d };
      case "Mars": return { N: 49.5574 + 2.11081e-5 * d, i: 1.8497 - 1.78e-8 * d, w: 286.5016 + 2.92961e-5 * d, a: 1.523688, e: 0.093405 + 2.516e-9 * d, M: 18.6021 + 0.5240207766 * d };
      case "Jupiter": return { N: 100.4542 + 2.76854e-5 * d, i: 1.303 - 1.557e-7 * d, w: 273.8777 + 1.64505e-5 * d, a: 5.20256, e: 0.048498 + 4.469e-9 * d, M: 19.895 + 0.0830853001 * d };
      case "Saturn": return { N: 113.6634 + 2.3898e-5 * d, i: 2.4886 - 1.081e-7 * d, w: 339.3939 + 2.97661e-5 * d, a: 9.55475, e: 0.055546 - 9.499e-9 * d, M: 316.967 + 0.0334442282 * d };
    }
  }

  function helio(el) {
    const M = norm(el.M);
    const E = solveKepler(M, el.e);
    const xv = el.a * (cosd(E) - el.e);
    const yv = el.a * Math.sqrt(1 - el.e * el.e) * sind(E);
    const v = atan2d(yv, xv), r = Math.hypot(xv, yv);
    const N = el.N, w = el.w, i = el.i;
    const x = r * (cosd(N) * cosd(v + w) - sind(N) * sind(v + w) * cosd(i));
    const y = r * (sind(N) * cosd(v + w) + cosd(N) * sind(v + w) * cosd(i));
    const z = r * sind(v + w) * sind(i);
    return { x, y, z, r, v };
  }

  // सायन (tropical) भूकेन्द्रीय भोगांश
  function tropicalLongitudes(jd) {
    const d = jd - 2451543.5;
    const out = {};
    // सूर्य
    const s = orbitalElements("Sun", d);
    const sM = norm(s.M);
    const sE = solveKepler(sM, s.e);
    const sxv = cosd(sE) - s.e, syv = Math.sqrt(1 - s.e * s.e) * sind(sE);
    const sv = atan2d(syv, sxv), sr = Math.hypot(sxv, syv);
    const sunLon = norm(sv + s.w);
    out.Sun = sunLon;
    const xs = sr * cosd(sunLon), ys = sr * sind(sunLon);

    // चन्द्र
    const m = orbitalElements("Moon", d);
    const mh = helio(m);
    let moonLon = atan2d(mh.y, mh.x);
    const Ms = sM, Mm = norm(m.M);
    const Ls = norm(s.w + sM), Lm = norm(m.N + m.w + m.M);
    const D = Lm - Ls, F = Lm - m.N;
    moonLon += -1.274 * sind(Mm - 2 * D) + 0.658 * sind(2 * D) - 0.186 * sind(Ms)
      - 0.059 * sind(2 * Mm - 2 * D) - 0.057 * sind(Mm - 2 * D + Ms) + 0.053 * sind(Mm + 2 * D)
      + 0.046 * sind(2 * D - Ms) + 0.041 * sind(Mm - Ms) - 0.035 * sind(D)
      - 0.031 * sind(Mm + Ms) - 0.015 * sind(2 * F - 2 * D) + 0.011 * sind(Mm - 4 * D);
    out.Moon = norm(moonLon);

    // ग्रह
    const MjM = norm(orbitalElements("Jupiter", d).M), MsM = norm(orbitalElements("Saturn", d).M);
    for (const p of ["Mercury", "Venus", "Mars", "Jupiter", "Saturn"]) {
      const h = helio(orbitalElements(p, d));
      let hx = h.x, hy = h.y;
      if (p === "Jupiter" || p === "Saturn") {
        let lon = atan2d(h.y, h.x), lat = atan2d(h.z, Math.hypot(h.x, h.y));
        const Mj = MjM, Mst = MsM;
        if (p === "Jupiter") {
          lon += -0.332 * sind(2 * Mj - 5 * Mst - 67.6) - 0.056 * sind(2 * Mj - 2 * Mst + 21)
            + 0.042 * sind(3 * Mj - 5 * Mst + 21) - 0.036 * sind(Mj - 2 * Mst)
            + 0.022 * cosd(Mj - Mst) + 0.023 * sind(2 * Mj - 3 * Mst + 52) - 0.016 * sind(Mj - 5 * Mst - 69);
        } else {
          lon += 0.812 * sind(2 * Mj - 5 * Mst - 67.6) - 0.229 * cosd(2 * Mj - 4 * Mst - 2)
            + 0.119 * sind(Mj - 2 * Mst - 3) + 0.046 * sind(2 * Mj - 6 * Mst - 69) + 0.014 * sind(Mj - 3 * Mst + 32);
          lat += -0.020 * cosd(2 * Mj - 4 * Mst - 2) + 0.018 * sind(2 * Mj - 6 * Mst - 49);
        }
        const rr = h.r * cosd(lat);
        hx = rr * cosd(lon); hy = rr * sind(lon);
      }
      out[p] = norm(atan2d(hy + ys, hx + xs));
    }
    // राहु (मध्यम पात) — केतु = राहु + 180
    out.Rahu = norm(m.N);
    out.Ketu = norm(m.N + 180);
    return out;
  }

  function obliquity(jd) {
    const T = (jd - 2451545) / 36525;
    return 23.4392911 - 0.0130042 * T;
  }
  function gmstDeg(jd) {
    const T = (jd - 2451545) / 36525;
    return norm(280.46061837 + 360.98564736629 * (jd - 2451545) + 0.000387933 * T * T - T * T * T / 38710000);
  }
  // सायन लग्न
  function ascendantTropical(jd, lat, lon) {
    const ramc = norm(gmstDeg(jd) + lon);
    const eps = obliquity(jd);
    const asc = atan2d(cosd(ramc), -(sind(ramc) * cosd(eps) + Math.tan(lat * D2R) * sind(eps)));
    const mc = norm(atan2d(sind(ramc), cosd(ramc) * cosd(eps)));
    return { asc: norm(asc), mc };
  }

  // ---------- समय-क्षेत्र (IANA) से UTC अन्तर — ऐतिहासिक DST सहित ----------
  function tzOffsetMinutes(utcMs, timeZone) {
    const f = new Intl.DateTimeFormat("en-US", {
      timeZone, hourCycle: "h23", year: "numeric", month: "2-digit", day: "2-digit",
      hour: "2-digit", minute: "2-digit", second: "2-digit",
    });
    const p = {};
    for (const part of f.formatToParts(new Date(utcMs))) p[part.type] = part.value;
    const asUTC = Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour % 24, +p.minute, +p.second);
    return Math.round((asUTC - utcMs) / 60000);
  }
  function offsetForLocal(y, mo, d, h, mi, timeZone) {
    const guess = Date.UTC(y, mo - 1, d, h, mi);
    let off = tzOffsetMinutes(guess, timeZone);
    off = tzOffsetMinutes(guess - off * 60000, timeZone);
    return off;
  }

  // ---------- मुख्य: जन्म-कुंडली डेटा ----------
  const PLANETS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"];

  function computeChart({ year, month, day, hour, minute, lat, lon, tzOffsetMin }) {
    const localHours = hour + minute / 60;
    const utHours = localHours - tzOffsetMin / 60;
    const jd = julianDay(year, month, day, utHours);
    const ayan = ayanamsaLahiri(jd);
    const trop = tropicalLongitudes(jd);
    const tropNext = tropicalLongitudes(jd + 1 / 24);
    const tropPrev = tropicalLongitudes(jd - 1 / 24);
    const { asc } = ascendantTropical(jd, lat, lon);

    const planets = {};
    for (const p of PLANETS) {
      const sid = norm(trop[p] - ayan);
      let speed = norm(tropNext[p] - tropPrev[p] + 180) - 180; // प्रति 2 घण्टे
      speed = speed * 12; // प्रति दिन
      planets[p] = {
        lon: sid,
        sign: Math.floor(sid / 30),
        deg: sid % 30,
        speed,
        retro: (p === "Rahu" || p === "Ketu") ? true : speed < 0,
      };
    }
    const ascSid = norm(asc - ayan);
    return { jd, ayanamsa: ayan, ascendant: { lon: ascSid, sign: Math.floor(ascSid / 30), deg: ascSid % 30 }, planets };
  }


  // ---------- उच्च-परिशुद्धता सूर्य व चन्द्र (Jean Meeus, Astronomical Algorithms, अ. 25 व 47 — ELP-2000/82 के 60+60 पद) ----------
  // Swiss Ephemeris से मिलान: चन्द्र ≈ 0.003°, सूर्य ≈ 0.003° (परीक्षण 2020-2035) — नक्षत्र/तिथि-अन्त का समय ±1 मिनट के भीतर
  function deltaT(jd) { const y = 2000 + (jd - 2451545) / 365.25; return y < 2005 ? 64.7 : 69.2 + 0.2 * (y - 2025); } // सेकण्ड (TT − UT)
  const ML = [[0,0,1,0,6288774],[2,0,-1,0,1274027],[2,0,0,0,658314],[0,0,2,0,213618],[0,1,0,0,-185116],[0,0,0,2,-114332],[2,0,-2,0,58793],[2,-1,-1,0,57066],
    [2,0,1,0,53322],[2,-1,0,0,45758],[0,1,-1,0,-40923],[1,0,0,0,-34720],[0,1,1,0,-30383],[2,0,0,-2,15327],[0,0,1,2,-12528],[0,0,1,-2,10980],
    [4,0,-1,0,10675],[0,0,3,0,10034],[4,0,-2,0,8548],[2,1,-1,0,-7888],[2,1,0,0,-6766],[1,0,-1,0,-5163],[1,1,0,0,4987],[2,-1,1,0,4036],
    [2,0,2,0,3994],[4,0,0,0,3861],[2,0,-3,0,3665],[0,1,-2,0,-2689],[2,0,-1,2,-2602],[2,-1,-2,0,2390],[1,0,1,0,-2348],[2,-2,0,0,2236],
    [0,1,2,0,-2120],[0,2,0,0,-2069],[2,-2,-1,0,2048],[2,0,1,-2,-1773],[2,0,0,2,-1595],[4,-1,-1,0,1215],[0,0,2,2,-1110],[3,0,-1,0,-892],
    [2,1,1,0,-810],[4,-1,-2,0,759],[0,2,-1,0,-713],[2,2,-1,0,-700],[2,1,-2,0,691],[2,-1,0,-2,596],[4,0,1,0,549],[0,0,4,0,537],
    [4,-1,0,0,520],[1,0,-2,0,-487],[2,1,0,-2,-399],[0,0,2,-2,-381],[1,1,1,0,351],[3,0,-2,0,-340],[4,0,-3,0,330],[2,-1,2,0,327],
    [0,2,1,0,-323],[1,1,-1,0,299],[2,0,3,0,294]];
  const VL0 = [[175347046,0,0],[3341656,4.6692568,6283.07585],[34894,4.6261,12566.1517],[3497,2.7441,5753.3849],[3418,2.8289,3.5231],[3136,3.6277,77713.7715],
    [2676,4.4181,7860.4194],[2343,6.1352,3930.2097],[1324,0.7425,11506.7698],[1273,2.0371,529.691],[1199,1.1096,1577.3435],[990,5.233,5884.927],[902,2.045,26.298],
    [857,3.508,398.149],[780,1.179,5223.694],[753,2.533,5507.553],[505,4.583,18849.228],[492,4.205,775.523],[357,2.92,0.067],[317,5.849,11790.629],[284,1.899,796.298],
    [271,0.315,10977.079],[243,0.345,5486.778],[206,4.806,2544.314],[205,1.869,5573.143],[202,2.458,6069.777],[156,0.833,213.299],[132,3.411,2942.463],[126,1.083,20.775],
    [115,0.645,0.98],[103,0.636,4694.003],[102,0.976,15720.839],[102,4.267,7.114],[99,6.21,2146.17],[98,0.68,155.42],[86,5.98,161000.69],[85,1.3,6275.96],[85,3.67,71430.7],
    [80,1.81,17260.15],[79,3.04,12036.46],[75,1.76,5088.63],[74,3.5,3154.69],[74,4.68,801.82],[70,0.83,9437.76],[62,3.98,8827.39],[61,1.82,7084.9],[57,2.78,6286.6],
    [56,4.39,14143.5],[56,3.47,6279.55],[52,0.19,12139.55],[52,1.33,1748.02],[51,0.28,5856.48],[49,0.49,1194.45],[41,5.37,8429.24],[41,2.4,19651.05],[39,6.17,10447.39],
    [37,6.04,10213.29],[37,2.57,1059.38],[36,1.71,2352.87],[36,1.78,6812.77],[33,0.59,17789.85],[30,0.44,83996.85],[30,2.74,1349.87],[25,3.16,4690.48]];
  const VL1 = [[628331966747,0,0],[206059,2.678235,6283.07585],[4303,2.6351,12566.1517],[425,1.59,3.523],[119,5.796,26.298],[109,2.966,1577.344],[93,2.59,18849.23],
    [72,1.14,529.69],[68,1.87,398.15],[67,4.41,5507.55],[59,2.89,5223.69],[56,2.17,155.42],[45,0.4,796.3],[36,0.47,775.52],[29,2.65,7.11],[21,5.34,0.98],[19,1.85,5486.78],
    [19,4.97,213.3],[17,2.99,6275.96],[16,0.03,2544.31],[16,1.43,2146.17],[15,1.21,10977.08],[12,2.83,1748.02],[12,3.26,5088.63],[12,5.27,1194.45],[12,2.08,4694],
    [11,0.77,553.57],[10,1.3,6286.6],[10,4.24,1349.87],[9,2.7,242.73],[9,5.64,951.72],[8,5.3,2352.87],[6,2.65,9437.76],[6,4.67,4690.48]];
  const VL2 = [[52919,0,0],[8720,1.0721,6283.0758],[309,0.867,12566.152],[27,0.05,3.52],[16,5.19,26.3],[16,3.68,155.42],[10,0.76,18849.23],[9,2.06,77713.77],[7,0.83,775.52],[5,4.66,1577.34]];
  const VL3 = [[289,5.844,6283.076],[35,0,0],[17,5.49,12566.15],[3,5.2,155.42],[1,4.72,3.52]];
  function moonSunPrecise(jdUT) {
    const T = (jdUT + deltaT(jdUT) / 86400 - 2451545) / 36525, T2 = T * T, T3 = T2 * T, T4 = T3 * T;
    const Lp = 218.3164477 + 481267.88123421 * T - 0.0015786 * T2 + T3 / 538841 - T4 / 65194000;
    const D = 297.8501921 + 445267.1114034 * T - 0.0018819 * T2 + T3 / 545868 - T4 / 113065000;
    const M = 357.5291092 + 35999.0502909 * T - 0.0001536 * T2 + T3 / 24490000;
    const Mp = 134.9633964 + 477198.8675055 * T + 0.0087414 * T2 + T3 / 69699 - T4 / 14712000;
    const F = 93.2720950 + 483202.0175233 * T - 0.0036539 * T2 - T3 / 3526000 + T4 / 863310000;
    const E = 1 - 0.002516 * T - 0.0000074 * T2;
    let sl = 0;
    for (const [d, m, mp, f, c] of ML) { const e = m === 0 ? 1 : Math.abs(m) === 1 ? E : E * E; sl += c * e * sind(d * D + m * M + mp * Mp + f * F); }
    const A1 = 119.75 + 131.849 * T, A2 = 53.09 + 479264.29 * T;
    sl += 3958 * sind(A1) + 1962 * sind(Lp - F) + 318 * sind(A2);
    const moon = norm(Lp + sl / 1e6);
    // सूर्य — VSOP87 (पृथ्वी, Meeus परिशिष्ट III के मुख्य पद) से भूकेन्द्रीय भोगांश, विपथन सहित; नुटेशन अयनांश के साथ निरस्त
    const tau = T / 10;
    const ser = (a) => a.reduce((acc, [A, B, Cc]) => acc + A * Math.cos(B + Cc * tau), 0);
    const L = (ser(VL0) + ser(VL1) * tau + ser(VL2) * tau * tau + ser(VL3) * tau ** 3 + 114 * Math.cos(3.142) * tau ** 4) / 1e8;
    const sun = norm(L * R2D + 180 - 0.09033 / 3600 - 20.4898 / 3600);
    return { moon, sun };
  }
  function siderealPositionsAt(jd) {
    const ayan = ayanamsaLahiri(jd);
    const t = tropicalLongitudes(jd);
    const pr = moonSunPrecise(jd); t.Moon = pr.moon; t.Sun = pr.sun;
    const r = {};
    for (const p of PLANETS) r[p] = norm(t[p] - ayan);
    return r;
  }

  // ---------- सूर्योदय (सामान्य) ----------
  function sunriseSunset(year, month, day, lat, lon, tzOffsetMin) {
    // NOAA सरलीकृत विधि
    const n = Math.round(julianDay(year, month, day, 12) - 2451545.0);
    const Js = n - lon / 360;
    const M = norm(357.5291 + 0.98560028 * Js);
    const C = 1.9148 * sind(M) + 0.02 * sind(2 * M) + 0.0003 * sind(3 * M);
    const L = norm(M + C + 180 + 102.9372);
    const Jt = 2451545 + Js + 0.0053 * sind(M) - 0.0069 * sind(2 * L);
    const dec = Math.asin(sind(L) * sind(23.44)) * R2D;
    const cosH = (sind(-0.833) - sind(lat) * sind(dec)) / (cosd(lat) * cosd(dec));
    if (cosH < -1 || cosH > 1) return null;
    const H = Math.acos(cosH) * R2D;
    const rise = Jt - H / 360, set = Jt + H / 360;
    const toLocal = (jd) => { const ms = (jd - 2440587.5) * 86400000 + tzOffsetMin * 60000; const dt = new Date(ms); return { h: dt.getUTCHours(), m: dt.getUTCMinutes() }; };
    return { rise: toLocal(rise), set: toLocal(set), riseJd: rise };
  }

  root.Astro = {
    PLANETS, norm, julianDay, jdToDate, dateToJd, ayanamsaLahiri, tropicalLongitudes,
    ascendantTropical, computeChart, siderealPositionsAt, tzOffsetMinutes, offsetForLocal, sunriseSunset,
  };
  if (typeof module !== "undefined") module.exports = root.Astro;
})(typeof window !== "undefined" ? window : globalThis);
