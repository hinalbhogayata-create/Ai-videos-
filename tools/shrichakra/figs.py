"""श्रीचक्र नित्यार्चन — न्यास के नए चित्र (SVG): देहरक्षा, ऋष्यादिन्यास, षडङ्गन्यास (शरीर) और करन्यास (हाथ)।
दर्पण-दृश्य: आपका दाहिना अंग चित्र में दाहिनी ओर। हर चित्र के id अलग (एक पेज पर कई चित्र)।"""
import math

DN = '०१२३४५६७८९'
dn = lambda n: ''.join(DN[int(c)] for c in str(n))
SKIN, LINE, HAIR = '#F6D7B0', '#7B1E1E', '#2B1810'
FONT = "'Noto Sans Devanagari','Mukta','Kohinoor Devanagari',sans-serif"


def defs(k):
    return f'''<defs>
<radialGradient id="{k}h" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE7A8" stop-opacity=".95"/><stop offset=".55" stop-color="#F7C873" stop-opacity=".45"/><stop offset="1" stop-color="#F7C873" stop-opacity="0"/></radialGradient>
<radialGradient id="{k}a" cx="50%" cy="45%" r="55%"><stop offset="0" stop-color="#FFF1CF" stop-opacity=".9"/><stop offset="1" stop-color="#FFF1CF" stop-opacity="0"/></radialGradient>
<linearGradient id="{k}s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FBE3C2"/><stop offset="1" stop-color="#EEC392"/></linearGradient>
<linearGradient id="{k}d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF6E2"/><stop offset="1" stop-color="#F1DDB0"/></linearGradient>
<linearGradient id="{k}c" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E0661B"/><stop offset="1" stop-color="#B8320F"/></linearGradient>
<radialGradient id="{k}m" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#F0533F"/><stop offset="1" stop-color="#A3161A"/></radialGradient>
<filter id="{k}f" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="0" dy="1.2" stdDeviation="1.4" flood-color="#5a0d0d" flood-opacity=".45"/></filter>
</defs>'''


def marker(k, n, x, y, px=None, py=None):
    s = ''
    if px is not None:
        s += f'<line x1="{x}" y1="{y}" x2="{px}" y2="{py}" stroke="#C0392B" stroke-width="1.3" stroke-dasharray="3 2"/><circle cx="{px}" cy="{py}" r="2.6" fill="#C0392B"/>'
    s += (f'<g filter="url(#{k}f)"><circle cx="{x}" cy="{y}" r="15" fill="#E03131" opacity=".16"/>'
          f'<circle cx="{x}" cy="{y}" r="11" fill="url(#{k}m)" stroke="#FFE6A3" stroke-width="2"/>'
          f'<text x="{x}" y="{y + 4.6}" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#fff">{dn(n)}</text></g>')
    return s


def limb(d, w):
    return f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="{w + 3}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="SKIN" stroke-width="{w}" stroke-linecap="round"/>'


def figure(k):
    sk = f'url(#{k}s)'
    g = []
    g.append(f'<ellipse cx="150" cy="236" rx="118" ry="214" fill="url(#{k}a)"/>')
    g.append(f'<circle cx="150" cy="62" r="54" fill="url(#{k}h)"/><circle cx="150" cy="62" r="40" fill="none" stroke="#E9B955" stroke-width="1.2" stroke-dasharray="2 4" opacity=".8"/>')
    # कमल-आसन
    pet = ''
    for i in range(-4, 5):
        x = 150 + i * 16
        pet += f'<path d="M{x - 11},410 Q{x},{392 - abs(i) * 1.5} {x + 11},410 Z" fill="#F6C7B6" stroke="#C05A4A" stroke-width="1"/>'
    g.append(pet + '<ellipse cx="150" cy="412" rx="82" ry="9" fill="#F3D9A4" stroke="#C9973B" stroke-width="1.2"/>')
    # भुजाएँ (पीछे)
    for d in ('M200,116 Q216,150 213,200 Q211,236 208,262', 'M100,116 Q84,150 87,200 Q89,236 92,262'):
        g.append(limb(d, 21).replace('SKIN', sk))
    # धड़
    g.append(f'<path d="M141,86 L141,102 L159,102 L159,86 Z" fill="{sk}" stroke="{LINE}" stroke-width="1.4"/>')
    g.append(f'<path d="M104,108 Q150,96 196,108 Q207,113 206,126 L200,188 Q196,212 184,220 L116,220 Q104,212 100,188 L94,126 Q93,113 104,108 Z" fill="{sk}" stroke="{LINE}" stroke-width="1.6"/>')
    g.append(f'<path d="M126,132 Q138,140 146,134 M154,134 Q162,140 174,132" fill="none" stroke="#D9A574" stroke-width="1.2"/>')
    # जनेऊ (यज्ञोपवीत) — बाएँ कन्धे से दाहिनी कमर
    g.append('<path d="M112,110 Q150,168 190,214" fill="none" stroke="#FFF7DA" stroke-width="3"/><path d="M112,110 Q150,168 190,214" fill="none" stroke="#D9B66A" stroke-width="1"/>')
    # रुद्राक्ष माला
    for i in range(15):
        t = i / 14
        x = (1 - t) ** 2 * 134 + 2 * (1 - t) * t * 150 + t * t * 166
        y = (1 - t) ** 2 * 100 + 2 * (1 - t) * t * 150 + t * t * 100
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="#7A2E12" stroke="#4A1A08" stroke-width=".6"/>')
    # धोती व कमरबन्द
    g.append(f'<path d="M114,214 L186,214 Q193,300 185,392 L158,392 L152,296 L148,296 L142,392 L115,392 Q107,300 114,214 Z" fill="url(#{k}d)" stroke="{LINE}" stroke-width="1.6"/>')
    g.append('<path d="M150,222 L150,292 M138,226 Q142,262 140,300 M162,226 Q158,262 160,300" fill="none" stroke="#D8BE8A" stroke-width="1.1"/>')
    g.append(f'<path d="M115,380 L142,380 L142,392 L115,392 Z M158,380 L185,380 L185,392 L158,392 Z" fill="{LINE}"/><path d="M115,377 H142 M158,377 H185" stroke="#D9A52E" stroke-width="1.6"/>')
    g.append(f'<path d="M110,206 Q150,198 190,206 L190,222 Q150,214 110,222 Z" fill="url(#{k}c)" stroke="{LINE}" stroke-width="1.2"/>')
    # पैर
    g.append(f'<ellipse cx="129" cy="399" rx="15" ry="6.5" fill="{sk}" stroke="{LINE}" stroke-width="1.4"/><ellipse cx="171" cy="399" rx="15" ry="6.5" fill="{sk}" stroke="{LINE}" stroke-width="1.4"/>')
    # सिर
    g.append(f'<ellipse cx="127" cy="66" rx="4.5" ry="7" fill="{sk}" stroke="{LINE}" stroke-width="1.2"/><ellipse cx="173" cy="66" rx="4.5" ry="7" fill="{sk}" stroke="{LINE}" stroke-width="1.2"/>')
    g.append(f'<ellipse cx="150" cy="64" rx="22" ry="26" fill="{sk}" stroke="{LINE}" stroke-width="1.6"/>')
    g.append(f'<path d="M128,58 Q129,35 150,35 Q171,35 172,58 Q166,45 150,45 Q134,45 128,58 Z" fill="{HAIR}"/>')
    g.append(f'<circle cx="150" cy="29" r="5.5" fill="{HAIR}"/><path d="M152,26 Q160,20 158,12" fill="none" stroke="{HAIR}" stroke-width="2.2" stroke-linecap="round"/>')
    g.append('<path d="M145,48 Q150,61 155,48" fill="none" stroke="#E8590C" stroke-width="2"/><circle cx="150" cy="56" r="1.8" fill="#C92A2A"/>')
    g.append('<path d="M138,67 q4.5,3 9,0 M153,67 q4.5,3 9,0" fill="none" stroke="#5A3A2A" stroke-width="1.5" stroke-linecap="round"/><path d="M144,80 q6,4 12,0" fill="none" stroke="#B5523B" stroke-width="1.5" stroke-linecap="round"/>')
    return ''.join(g)


def lr(y, x0=18, x1=282):
    return (f'<text x="{x0}" y="{y}" font-family="{FONT}" font-size="13" fill="{LINE}" font-weight="600">◂ बायाँ (वाम)</text>'
            f'<text x="{x1}" y="{y}" text-anchor="end" font-family="{FONT}" font-size="13" fill="{LINE}" font-weight="600">दाहिना (दक्ष) ▸</text>')


def body(k, marks, extra='', vb='0 0 300 450', w=300, h=450, lab_y=440):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" role="img" aria-label="न्यास के स्थान">' + defs(k) +
            figure(k) + extra + ''.join(marker(k, *m) for m in marks) + lr(lab_y) + '</svg>')


def deharaksha():
    return body('fdr', [(1, 213, 168), (2, 87, 168), (3, 169, 268), (4, 131, 268), (5, 129, 399), (5, 171, 399), (6, 150, 194), (7, 150, 146)])


def rishyadi():
    out = '<rect x="58" y="10" width="184" height="414" rx="88" fill="none" stroke="#D62828" stroke-width="1.6" stroke-dasharray="6 5"/>'
    return body('fri', [(1, 104, 30, 147, 40), (2, 104, 86, 147, 79), (3, 150, 146), (4, 150, 238), (5, 129, 399), (5, 171, 399), (6, 150, 194), (7, 232, 54)], out)


def shadanga():
    k = 'fan'
    ex = (f'<circle cx="150" cy="58" r="47" fill="none" stroke="#D62828" stroke-width="1.6" stroke-dasharray="6 5"/>'
          f'<path d="M193,40 l7,-1 -2,7" fill="none" stroke="#D62828" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<linearGradient id="fanb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFBF2" stop-opacity="0"/><stop offset=".35" stop-color="#FFFBF2"/></linearGradient><rect x="40" y="226" width="220" height="56" fill="url(#fanb)"/>')
    marks = [(1, 150, 152), (2, 92, 40, 146, 44), (3, 206, 16, 155, 27), (4, 104, 112), (4, 196, 112), (5, 88, 84, 150, 62), (6, 212, 76)]
    return body(k, marks, ex, vb='40 4 220 272', w=280, h=346, lab_y=270).replace(lr(270), lr(270, 46, 254))


def hand():
    k = 'fhd'
    sk = f'url(#{k}s)'
    g = [defs(k), f'<ellipse cx="160" cy="190" rx="140" ry="170" fill="url(#{k}a)"/>']
    g.append(f'<path d="M116,360 L121,298 L192,298 L198,360 Z" fill="{sk}" stroke="{LINE}" stroke-width="1.6"/>')
    g.append('<path d="M119,306 H194 M119,312 H194" stroke="#C92A2A" stroke-width="3.2"/><path d="M119,309 H194" stroke="#F2C14E" stroke-width="2"/>')
    fing = [(118, 30, 104, 'कनिष्ठिका'), (147, 31, 70, 'अनामिका'), (177, 31, 54, 'मध्यमा'), (206, 29, 72, 'तर्जनी')]
    for cx, wd, top, _ in fing:
        x = cx - wd / 2
        g.append(f'<rect x="{x}" y="{top}" width="{wd}" height="{200 - top}" rx="{wd / 2}" fill="{sk}" stroke="{LINE}" stroke-width="1.6"/>')
        g.append(f'<rect x="{cx - wd / 2 + 6}" y="{top + 4}" width="{wd - 12}" height="15" rx="6" fill="#F9D9D0" stroke="#D49A8A" stroke-width=".8"/>')
        for jy in (top + (200 - top) * .38, top + (200 - top) * .68):
            g.append(f'<path d="M{cx - wd / 2 + 5},{jy:.0f} q{wd / 2 - 5},3 {wd - 10},0" fill="none" stroke="#D0A070" stroke-width="1"/>')
    g.append(f'<path d="M104,200 Q100,250 112,300 L196,300 Q214,286 220,250 L222,196 Q220,182 206,180 L114,180 Q104,182 104,200 Z" fill="{sk}" stroke="{LINE}" stroke-width="1.6"/>')
    g.append(f'<path d="M206,296 Q236,280 252,236 Q258,214 266,196 Q270,182 258,178 Q246,176 240,192 Q232,214 216,228 Z" fill="{sk}" stroke="{LINE}" stroke-width="1.6"/>')
    g.append(f'<path d="M248,184 Q256,178 262,186 Q258,196 250,194 Z" fill="#F9D9D0" stroke="#D49A8A" stroke-width=".8"/><path d="M238,222 q8,4 14,-2" fill="none" stroke="#D0A070" stroke-width="1"/>')
    g.append('<path d="M110,212 Q152,222 214,204 M112,232 Q150,240 200,228 M206,252 Q170,248 154,200" fill="none" stroke="#C9956B" stroke-width="1.3" stroke-linecap="round"/>')
    g.append(f'<text x="10" y="340" font-family="{FONT}" font-size="12.5" fill="{LINE}" font-weight="600">दाहिनी हथेली</text><text x="10" y="355" font-family="{FONT}" font-size="11.5" fill="#8A5A3A">(हथेली आपकी ओर)</text>')
    marks = [(1, 278, 168), (2, 206, 52), (3, 177, 34), (4, 147, 50), (5, 118, 86), (6, 160, 262)]
    g += [marker(k, *m) for m in marks]
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 362" width="280" height="338" role="img" aria-label="करन्यास">' + ''.join(g) + '</svg>'


FIGS = {'देहरक्षा': deharaksha, 'ऋष्यादिन्यासः': rishyadi, 'करन्यासः': hand, 'अङ्गन्यासः': shadanga}
