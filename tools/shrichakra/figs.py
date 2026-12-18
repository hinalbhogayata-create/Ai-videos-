"""श्रीचक्र नित्यार्चन — सरल पहचान वाले नए चित्र (SVG): द्वारदेवता पूजन, मूलमन्त्र प्राणायाम, दीप-स्थापना, पुष्पाञ्जलि।
सब चित्र "आप (पूजक) की दृष्टि" से: चित्र में बायाँ = आपका बायाँ, दाहिना = आपका दाहिना।
हर चित्र के id अलग (एक पेज पर कई चित्र; छिपे भाग के id पर निर्भर न रहें)।"""
import math, re
DN = '०१२३४५६७८९'
dn = lambda n: ''.join(DN[int(c)] for c in str(n))
MAR, SAF, GOLD, INK = '#7B1E1E', '#E8731A', '#C9971C', '#4A2E05'

DEFS = ('<defs>'
        '<radialGradient id="gMk" cx="40%" cy="35%"><stop offset="0" stop-color="#ff6b5a"/><stop offset="1" stop-color="#b3150f"/></radialGradient>'
        '<radialGradient id="gFl" cx="50%" cy="65%"><stop offset="0" stop-color="#fff7c2"/><stop offset=".45" stop-color="#ffc233"/><stop offset="1" stop-color="#ff6a00" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="gWd" x1="0" x2="1"><stop offset="0" stop-color="#8a4a1c"/><stop offset=".5" stop-color="#b8692c"/><stop offset="1" stop-color="#7a3d14"/></linearGradient>'
        '<linearGradient id="gCl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d23a2a"/><stop offset="1" stop-color="#9c1c14"/></linearGradient>'
        '<radialGradient id="gGl" cx="50%" cy="50%"><stop offset="0" stop-color="#ffd76a" stop-opacity=".8"/><stop offset="1" stop-color="#ffd76a" stop-opacity="0"/></radialGradient>'
        '<marker id="aG" viewBox="0 0 8 8" markerWidth="3.4" markerHeight="3.4" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#2e7d32"/></marker>'
        '<marker id="aR" viewBox="0 0 8 8" markerWidth="3.4" markerHeight="3.4" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#c62828"/></marker>'
        '<marker id="aB" viewBox="0 0 8 8" markerWidth="3.4" markerHeight="3.4" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#1e5aa8"/></marker>'
        '</defs>')

def wrap(pre, vb, body, w, h):
    s = DEFS + body
    s = re.sub(r'id="([ag][A-Z][a-z]?)"', lambda m: f'id="{pre}{m.group(1)}"', s)
    s = re.sub(r'url\(#([ag][A-Z][a-z]?)\)', lambda m: f'url(#{pre}{m.group(1)})', s)
    vw, vh = map(float, vb.split()[2:])
    h = h or round(w * vh / vw)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" style="width:100%;max-width:440px;height:auto" role="img">{s}</svg>'

def mk(n, x, y, r=13):
    return (f'<circle cx="{x}" cy="{y}" r="{r+3}" fill="#fff" stroke="{GOLD}" stroke-width="2"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gMk)"/>'
            f'<text x="{x}" y="{y + r*.42:.1f}" font-size="{r*1.25:.1f}" font-weight="700" fill="#fff" text-anchor="middle">{dn(n)}</text>')

def tx(x, y, s, size=12, col=INK, anchor='middle', w='600'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}">{s}</text>'

def pill(x, y, s, bg, fg='#fff', size=12, wdt=None):
    wdt = wdt or len(s) * size * .5 + 18
    return (f'<rect x="{x - wdt/2:.1f}" y="{y - size}" width="{wdt:.1f}" height="{size*1.7:.1f}" rx="{size*.85:.1f}" fill="{bg}"/>'
            + tx(x, y + size * .28, s, size, fg, w='700'))

def flower(x, y, r=9, c='#E53935', c2='#FFC107'):
    out = ''
    for i in range(5):
        a = i * 2 * math.pi / 5 - math.pi / 2
        px, py = x + r * .62 * math.cos(a), y + r * .62 * math.sin(a)
        out += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{r*.55:.1f}" ry="{r*.4:.1f}" transform="rotate({math.degrees(a):.0f} {px:.1f} {py:.1f})" fill="{c}"/>'
    return out + f'<circle cx="{x}" cy="{y}" r="{r*.32:.1f}" fill="{c2}"/>'

def devotee(x, y, s=1.0, label='आप (पूजक)'):
    """ऊपर से देखा गया आसन पर बैठा पूजक; मुख ऊपर (श्रीचक्र) की ओर।"""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-46" y="-6" width="92" height="40" rx="8" fill="#e9c46a" stroke="{GOLD}" stroke-width="1.5"/>'
            f'<path d="M-36,22 Q-38,-4 -14,-8 L14,-8 Q38,-4 36,22 Z" fill="#fff3d6" stroke="{INK}" stroke-width="1.4"/>'
            f'<path d="M-30,18 Q-26,2 -12,-2" fill="none" stroke="{SAF}" stroke-width="3"/>'
            f'<circle cx="0" cy="-12" r="13" fill="#2b1a10"/><circle cx="0" cy="-24" r="3" fill="#2b1a10"/>'
            f'</g>' + tx(x, y + 52 * s, label, 12, MAR, w='700'))

def mini_yantra(cx, cy, a=40):
    g, w = a * .16, a * .12
    bp = (f'M{cx-a},{cy-a} H{cx-w} V{cy-a-g} H{cx+w} V{cy-a} H{cx+a} V{cy-w} H{cx+a+g} V{cy+w} H{cx+a} V{cy+a} H{cx+w} '
          f'V{cy+a+g} H{cx-w} V{cy+a} H{cx-a} V{cy+w} H{cx-a-g} V{cy-w} H{cx-a} Z')
    out = f'<path d="{bp}" fill="#fff6dc" stroke="{GOLD}" stroke-width="2"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{a*.86:.1f}" fill="#ffe9b8" stroke="{GOLD}" stroke-width="1.4"/>'
    r0, r1 = a * .62, a * .84
    for i in range(16):
        t = 2 * math.pi * i / 16; m = (r0 + r1) / 2
        px, py = cx + m * math.cos(t), cy + m * math.sin(t)
        out += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{(r1-r0)/2+1:.1f}" ry="{a*.085:.1f}" transform="rotate({math.degrees(t):.0f} {px:.1f} {py:.1f})" fill="#ffc9a8" stroke="#d26a3a" stroke-width=".7"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{a*.62:.1f}" fill="#fff" stroke="{GOLD}" stroke-width="1"/>'
    r = a * .56
    for up, sc in ((1, 1), (0, 1), (1, .62), (0, .62), (0, .34)):
        rr = r * sc
        if up: pts = f'{cx},{cy-rr:.1f} {cx+rr*.87:.1f},{cy+rr*.5:.1f} {cx-rr*.87:.1f},{cy+rr*.5:.1f}'
        else: pts = f'{cx},{cy+rr:.1f} {cx+rr*.87:.1f},{cy-rr*.5:.1f} {cx-rr*.87:.1f},{cy-rr*.5:.1f}'
        out += f'<polygon points="{pts}" fill="none" stroke="{"#c62828" if up else "#1e5aa8"}" stroke-width="1.5"/>'
    return out + f'<circle cx="{cx}" cy="{cy}" r="{a*.05+1:.1f}" fill="#c62828"/>'

# ---------------- १. द्वारदेवता पूजन ----------------
def door():
    b = '<rect x="0" y="0" width="340" height="362" rx="14" fill="#fffaf0"/>'
    b += tx(170, 22, 'द्वार — आप सामने खड़े होकर देख रहे हैं', 13, MAR, w='700')
    b += '<rect x="30" y="38" width="280" height="252" rx="6" fill="#f4e2c4"/><path d="M60,60 H280 V280 H60 Z" fill="#5a2a0e"/>'
    b += '<rect x="62" y="96" width="36" height="184" fill="url(#gWd)" stroke="#4a2208"/>'    # बाईं चौखट
    b += '<rect x="242" y="96" width="36" height="184" fill="url(#gWd)" stroke="#4a2208"/>'   # दाहिनी चौखट
    b += '<rect x="62" y="62" width="216" height="36" fill="url(#gWd)" stroke="#4a2208"/>'    # ऊपर
    b += '<rect x="98" y="98" width="72" height="182" fill="#c98a4a" stroke="#4a2208"/><rect x="170" y="98" width="72" height="182" fill="#c98a4a" stroke="#4a2208"/>'
    for x in (108, 180):
        b += f'<rect x="{x}" y="110" width="52" height="70" rx="4" fill="none" stroke="#7a3d14" stroke-width="2"/><rect x="{x}" y="194" width="52" height="74" rx="4" fill="none" stroke="#7a3d14" stroke-width="2"/>'
    b += '<circle cx="163" cy="190" r="4" fill="#e0b13a"/><circle cx="177" cy="190" r="4" fill="#e0b13a"/>'
    for i in range(11):
        x = 72 + i * 19.6
        b += f'<path d="M{x:.1f},64 q-6,14 0,26 q6,-12 0,-26 Z" fill="#2e7d32" stroke="#1b5e20" stroke-width=".6"/>'
    b += '<rect x="50" y="280" width="240" height="12" fill="#8d5a2b"/>'
    b += '<ellipse cx="260" cy="190" rx="34" ry="100" fill="url(#gGl)"/><ellipse cx="80" cy="190" rx="34" ry="100" fill="url(#gGl)"/><ellipse cx="170" cy="80" rx="116" ry="32" fill="url(#gGl)"/>'
    b += flower(260, 160, 10) + flower(80, 160, 10) + flower(170, 80, 9)
    b += mk(1, 260, 214) + mk(2, 80, 214) + mk(3, 214, 80)
    b += pill(272, 318, 'दाहिनी चौखट', '#c0430a', size=11, wdt=96) + pill(68, 318, 'बाईं चौखट', '#1e5aa8', size=11, wdt=84) + pill(170, 318, 'ऊपर', '#6a1b9a', size=11, wdt=52)
    b += '<path d="M152,346 l18,-11 l18,11" fill="none" stroke="#7B1E1E" stroke-width="2"/>' + tx(170, 358, 'आप यहाँ खड़े हैं', 10.5, MAR)
    return wrap('d', '0 0 340 362', b, 340, None)

# ---------------- २. मूलमन्त्र प्राणायाम ----------------
def _face(cx, cy, close_r=False, close_l=False, inn=False, out=False):
    s = (f'<ellipse cx="{cx}" cy="{cy}" rx="34" ry="42" fill="#f6d7b0" stroke="{INK}" stroke-width="1.4"/>'
         f'<path d="M{cx-34},{cy-8} Q{cx-36},{cy-50} {cx},{cy-46} Q{cx+36},{cy-50} {cx+34},{cy-8} Q{cx+24},{cy-34} {cx},{cy-34} Q{cx-24},{cy-34} {cx-34},{cy-8} Z" fill="#2b1a10"/>'
         f'<path d="M{cx-18},{cy-6} q6,-4 12,0 M{cx+6},{cy-6} q6,-4 12,0" stroke="{INK}" stroke-width="2" fill="none"/>'
         f'<path d="M{cx-4},{cy-20} v-8 M{cx+4},{cy-20} v-8" stroke="#c62828" stroke-width="2"/>'
         f'<path d="M{cx},{cy-2} q-3,12 -7,16 q7,4 14,0 q-4,-4 -7,-16" fill="#ecc496" stroke="{INK}" stroke-width="1"/>'
         f'<circle cx="{cx-5}" cy="{cy+14}" r="2.6" fill="#5a3216"/><circle cx="{cx+5}" cy="{cy+14}" r="2.6" fill="#5a3216"/>'
         f'<path d="M{cx-9},{cy+27} q9,5 18,0" stroke="#9c3d2a" stroke-width="2" fill="none"/>')
    if close_r: s += f'<rect x="{cx+6}" y="{cy+8}" width="30" height="12" rx="6" fill="#e8b98a" stroke="{INK}" stroke-width="1"/>' + tx(cx + 40, cy + 40, 'अँगूठा', 10, '#6d4c41', 'start')
    if close_l: s += f'<rect x="{cx-36}" y="{cy+8}" width="30" height="12" rx="6" fill="#e8b98a" stroke="{INK}" stroke-width="1"/>' + tx(cx - 40, cy + 40, 'अनामिका', 10, '#6d4c41', 'end')
    if inn: s += f'<path d="M{cx-70},{cy+2} Q{cx-34},{cy-4} {cx-10},{cy+12}" stroke="#2e7d32" stroke-width="4" fill="none" marker-end="url(#aG)"/>'
    if out: s += f'<path d="M{cx+10},{cy+12} Q{cx+34},{cy-4} {cx+70},{cy+2}" stroke="#c62828" stroke-width="4" fill="none" marker-end="url(#aR)"/>'
    return s

def pranayam():
    b = '<rect x="0" y="0" width="340" height="420" rx="14" fill="#fffaf0"/>'
    b += tx(170, 22, 'तीन चरण — चित्र में बायाँ = आपका बायाँ', 13, MAR, w='700')
    rows = [('पूरक — श्वास भरें', 'बाईं नासिका से', '× १', '#2e7d32', '#e8f5e9', dict(close_r=True, inn=True)),
            ('कुम्भक — रोकें', 'दोनों नासिका बन्द', '× ४', '#6a1b9a', '#f3e5f5', dict(close_r=True, close_l=True)),
            ('रेचक — छोड़ें', 'दाहिनी नासिका से', '× २', '#c62828', '#ffebee', dict(close_l=True, out=True))]
    for i, (t1, t2, n, c, bg, kw) in enumerate(rows):
        y = 34 + i * 128
        b += f'<rect x="8" y="{y}" width="324" height="120" rx="12" fill="{bg}" stroke="{c}" stroke-width="1.6"/>'
        b += _face(104, y + 62, **kw) + mk(i + 1, 26, y + 22, 11)
        b += tx(258, y + 38, t1, 14, c, w='700') + tx(258, y + 60, t2, 12.5, INK)
        b += f'<rect x="210" y="{y+74}" width="96" height="30" rx="15" fill="{c}"/>' + tx(258, y + 95, 'मूलमन्त्र ' + n, 13, '#fff', w='700')
    return wrap('p', '0 0 340 420', b, 340, None)

# ---------------- ३. दीप-स्थापना ----------------
def diya(x, y, wick, body):
    return (f'<ellipse cx="{x}" cy="{y-6}" rx="48" ry="30" fill="url(#gGl)"/>'
            f'<path d="M{x-30},{y} Q{x},{y+30} {x+30},{y} Q{x+36},{y-2} {x+38},{y-8} L{x+22},{y-4} Q{x},{y-10} {x-30},{y} Z" fill="{body}" stroke="#5a2a0e" stroke-width="1.4"/>'
            f'<ellipse cx="{x}" cy="{y-2}" rx="24" ry="6" fill="#ffd66b" opacity=".85"/>'
            f'<path d="M{x+24},{y-6} l10,-5" stroke="{wick}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M{x+24},{y-6} l10,-5" stroke="#5a2a0e" stroke-width=".6" stroke-linecap="round" fill="none"/>'
            f'<ellipse cx="{x+36}" cy="{y-26}" rx="14" ry="22" fill="url(#gFl)"/>'
            f'<path d="M{x+36},{y-42} q9,13 0,30 q-9,-13 0,-30 Z" fill="#ffb300"/><path d="M{x+36},{y-33} q4,8 0,16 q-4,-8 0,-16 Z" fill="#fff6c2"/>')

def deep():
    b = '<rect x="0" y="0" width="340" height="384" rx="14" fill="#fffaf0"/>'
    b += tx(170, 22, 'ऊपर से देखा गया पूजा-स्थान', 13, MAR, w='700')
    b += '<rect x="16" y="34" width="308" height="240" rx="10" fill="url(#gCl)"/><rect x="24" y="42" width="292" height="224" rx="8" fill="none" stroke="#ffd54f" stroke-width="2" stroke-dasharray="6 4"/>'
    b += mini_yantra(170, 108, 44)
    b += pill(170, 184, 'श्रीचक्र / देवी', MAR, size=11, wdt=100)
    b += diya(66, 222, '#ffffff', '#f3d9a4') + diya(250, 222, '#e53935', '#a5522a')
    b += pill(80, 258, 'घी का दीपक', '#b8860b', size=11, wdt=84) + pill(262, 258, 'तेल का दीपक', '#6d2c12', size=11, wdt=90)
    b += tx(80, 292, 'सफ़ेद बत्ती', 11.5, INK) + tx(262, 292, 'लाल बत्ती', 11.5, '#c62828')
    b += '<path d="M100,308 L58,308" stroke="#1e5aa8" stroke-width="3" marker-end="url(#aB)"/><path d="M242,308 L284,308" stroke="#1e5aa8" stroke-width="3" marker-end="url(#aB)"/>'
    b += tx(80, 326, 'आपकी बाईं ओर', 11.5, '#1e5aa8', w='700') + tx(262, 326, 'आपकी दाहिनी ओर', 11.5, '#1e5aa8', w='700')
    b += devotee(170, 320, .62)
    return wrap('e', '0 0 340 384', b, 340, None)

# ---------------- ४. पुष्पाञ्जलि ----------------
def pushpanjali():
    b = '<rect x="0" y="0" width="340" height="380" rx="14" fill="#fffaf0"/>'
    b += tx(170, 22, 'ऊपर से देखा गया श्रीचक्र', 13, MAR, w='700')
    cx, cy = 170, 150
    b += mini_yantra(cx, cy, 96)
    for n, x, y in ((1, cx, cy), (2, cx, cy + 82), (3, cx - 82, cy), (4, cx + 82, cy)):
        b += f'<circle cx="{x}" cy="{y}" r="19" fill="url(#gGl)"/>' + flower(x, y, 12)
    b += mk(1, cx + 20, cy - 20, 10) + mk(2, cx + 24, cy + 66, 10) + mk(3, cx - 82, cy - 28, 10) + mk(4, cx + 82, cy - 28, 10)
    b += '<path d="M170,300 V266" stroke="#7B1E1E" stroke-width="2" stroke-dasharray="4 3"/>'
    b += devotee(170, 318, .62)
    return wrap('f', '0 0 340 380', b, 340, None)

# शीर्षक-अंश → चित्र
FIGS = {'द्वारदेवता पूजन': door, 'मूलमन्त्र प्राणायामः': pranayam, 'दीपपूजा': deep, 'पुष्पाञ्जलिः': pushpanjali}
# न्यास के चित्र पूरी तरह हटाने हैं (शीर्षक-अंश)
DROP = ('देहरक्षा', 'ऋष्यादिन्यासः', 'करन्यासः', 'अङ्गन्यासः')
