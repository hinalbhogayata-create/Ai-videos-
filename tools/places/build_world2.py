"""world-cities2.js — world-cities.js के ऊपर और स्थान (GeoNames, CC-BY 4.0, PyPI geonamescache के माध्यम से)।
विश्व के 15,000+ जनसंख्या वाले सभी शहर (भारत छोड़कर — उसके लिए places-in.js), नेपाल / भूटान / श्रीलंका के 500+ वाले सब स्थान, UK के 5,000+ वाले।
उपयोग: python3 build_world2.py <geonamescache/data dir>  → यहीं world-cities2.js"""
import json, sys, os, unicodedata
D = sys.argv[1]
cn = {c['iso']: c['name'] for c in json.load(open(f'{D}/countries.json')).values()}
def asc(x): return all(ord(ch) < 128 for ch in x)
def nm(c):
    n = c['name']
    if asc(n): return n
    d = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().strip()
    if len(d) >= max(2, len(n) - 3): return d
    for a in c.get('alternatenames') or []:
        if asc(a) and a[:1].isupper() and len(a) > 2: return a
    return d or n
rows, seen = [], set()
def add(src, keep):
    for c in json.load(open(f'{D}/{src}')).values():
        if not keep(c['countrycode']): continue
        n = nm(c); k = (n.lower(), round(c['latitude'], 1), round(c['longitude'], 1))
        if k in seen: continue
        seen.add(k); rows.append([n, cn.get(c['countrycode'], c['countrycode']), round(c['latitude'], 4), round(c['longitude'], 4), c['timezone'], c['population']])
add('cities500.json', lambda cc: cc in ('NP', 'BT', 'LK'))
add('cities5000.json', lambda cc: cc in ('GB',))
add('cities15000.json', lambda cc: cc != 'IN')
rows.sort(key=lambda r: -r[5])
W = json.dumps([r[:5] for r in rows], ensure_ascii=False, separators=(',', ':'))
js = ('/* world-cities2.js — और ' + str(len(rows)) + ' स्थान (GeoNames CC-BY 4.0): विश्व के 15,000+ जनसंख्या वाले शहर, नेपाल / भूटान / श्रीलंका के छोटे स्थान, UK के 5,000+ वाले */\n'
      '(function(root){var W=' + W + ';var C=root.CITIES||(root.CITIES=[]);var seen={};C.forEach(function(c){seen[String(c.name).replace(/^.*\\((.*)\\)$/,"$1").toLowerCase()+"|"+Math.round(c.lat)+"|"+Math.round(c.lon)]=1});'
      'W.forEach(function(w){var k=w[0].toLowerCase()+"|"+Math.round(w[2])+"|"+Math.round(w[3]);if(seen[k])return;seen[k]=1;C.push({name:w[0],region:w[1],lat:w[2],lon:w[3],tz:w[4]})})})(typeof window!=="undefined"?window:globalThis);\n')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'world-cities2.js'), 'w', encoding='utf-8').write(js)
print(len(rows), len(js))
