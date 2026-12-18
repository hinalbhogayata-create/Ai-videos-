"""श्रीचक्र नित्यार्चन — सादे, सहज रेखा-चित्र (SVG): द्वारदेवता पूजन, मूलमन्त्र प्राणायाम, दीप-स्थापना, पुष्पाञ्जलि।
हल्के रंग, बिना चमक; छोटी लिखावट। सब चित्र आप (पूजक) की दृष्टि से: चित्र में बायाँ = आपका बायाँ।"""
import math
DN = '०१२३४५६७८९'
dn = lambda n: ''.join(DN[int(c)] for c in str(n))
LN, MAR, INK, SOFT, PAPER = '#7a5230', '#8a2a1a', '#4a2e05', '#f6e7cc', '#fffaf0'
W = 'stroke-linejoin="round" stroke-linecap="round"'

def svg(vb, body, w=340):
    vw, vh = map(float, vb.split()[2:])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{round(w*vh/vw)}" '
            f'style="width:100%;max-width:400px;height:auto" role="img">'
            f'<rect x="0" y="0" width="{vw:g}" height="{vh:g}" rx="12" fill="{PAPER}"/>{body}</svg>')

def num(n, x, y, r=10):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{MAR}"/>'
            f'<text x="{x}" y="{y + r*.4:.1f}" font-size="{r*1.2:.1f}" font-weight="700" fill="#fff" text-anchor="middle">{dn(n)}</text>')

def tx(x, y, s, size=12, col=INK, anchor='middle', w='600'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}">{s}</text>'

def flower(x, y, r=6):
    out = ''.join(f'<circle cx="{x + r*.6*math.cos(a):.1f}" cy="{y + r*.6*math.sin(a):.1f}" r="{r*.45:.1f}" fill="#e07a5f"/>'
                  for a in [i * 2 * math.pi / 5 - math.pi / 2 for i in range(5)])
    return out + f'<circle cx="{x}" cy="{y}" r="{r*.3:.1f}" fill="#f2c14e"/>'

def you(x, y):
    """आप (पूजक) — सादा चिह्न: सिर व कन्धे, ऊपर की ओर मुख।"""
    return (f'<path d="M{x-22},{y+16} Q{x-22},{y} {x},{y} Q{x+22},{y} {x+22},{y+16} Z" fill="{SOFT}" stroke="{LN}" stroke-width="1.4"/>'
            f'<circle cx="{x}" cy="{y-6}" r="8" fill="#fff" stroke="{LN}" stroke-width="1.4"/>'
            + tx(x, y + 32, 'आप', 12, LN))

def yantra(cx, cy, a):
    g, w = a * .16, a * .12
    bp = (f'M{cx-a},{cy-a} H{cx-w} V{cy-a-g} H{cx+w} V{cy-a} H{cx+a} V{cy-w} H{cx+a+g} V{cy+w} H{cx+a} V{cy+a} H{cx+w} '
          f'V{cy+a+g} H{cx-w} V{cy+a} H{cx-a} V{cy+w} H{cx-a-g} V{cy-w} H{cx-a} Z')
    o = f'<path d="{bp}" fill="#fff" stroke="{LN}" stroke-width="1.4" {W}/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="{a*.84:.1f}" fill="none" stroke="{LN}" stroke-width="1"/>'
    r0, r1 = a * .6, a * .84
    for i in range(16):
        t1, t2 = 2 * math.pi * i / 16, 2 * math.pi * (i + 1) / 16; tm = (t1 + t2) / 2
        o += (f'<path d="M{cx + r0*math.cos(t1):.1f},{cy + r0*math.sin(t1):.1f} Q{cx + r1*1.02*math.cos(tm):.1f},{cy + r1*1.02*math.sin(tm):.1f} '
              f'{cx + r0*math.cos(t2):.1f},{cy + r0*math.sin(t2):.1f}" fill="none" stroke="#c9a06a" stroke-width="1"/>')
    o += f'<circle cx="{cx}" cy="{cy}" r="{r0:.1f}" fill="none" stroke="{LN}" stroke-width="1"/>'
    r = a * .55
    for up, sc in ((1, 1), (0, 1), (1, .6), (0, .6), (0, .3)):
        rr = r * sc; sg = -1 if up else 1
        o += (f'<polygon points="{cx},{cy + sg*rr:.1f} {cx + rr*.87:.1f},{cy - sg*rr*.5:.1f} {cx - rr*.87:.1f},{cy - sg*rr*.5:.1f}" '
              f'fill="none" stroke="{"#b5523b" if up else "#7a6a9a"}" stroke-width="1.2" {W}/>')
    return o + f'<circle cx="{cx}" cy="{cy}" r="2" fill="{MAR}"/>'

# ---------------- १. द्वारदेवता पूजन ----------------
def door():
    b = tx(170, 22, 'द्वार (सामने से)', 13, MAR, w='700')
    b += f'<path d="M70,270 V60 H270 V270" fill="none" stroke="{LN}" stroke-width="14" {W}/>'          # चौखट
    b += f'<rect x="84" y="74" width="86" height="196" fill="{SOFT}" stroke="{LN}" stroke-width="1.2"/><rect x="170" y="74" width="86" height="196" fill="{SOFT}" stroke="{LN}" stroke-width="1.2"/>'
    b += f'<line x1="50" y1="276" x2="290" y2="276" stroke="{LN}" stroke-width="3"/>'
    b += flower(270, 140) + flower(70, 140) + flower(170, 60)
    b += num(1, 270, 170) + num(2, 70, 170) + num(3, 196, 60)
    b += tx(296, 200, 'दाहिनी', 11.5, MAR) + tx(44, 200, 'बाईं', 11.5, MAR)
    b += tx(226, 64, 'ऊपर', 11.5, MAR, 'start')
    b += you(170, 300)
    return svg('0 0 340 344', b)

# ---------------- २. मूलमन्त्र प्राणायाम ----------------
def _nose(cx, cy, l_open, r_open, arrow):
    """सादा मुख: दो नासिका-छिद्र; बन्द छिद्र पर अँगुली; तीर से श्वास।"""
    o = f'<ellipse cx="{cx}" cy="{cy}" rx="34" ry="40" fill="#fff" stroke="{LN}" stroke-width="1.4"/>'
    o += f'<path d="M{cx},{cy-16} q-4,14 -10,20 q10,5 20,0 q-6,-6 -10,-20" fill="none" stroke="{LN}" stroke-width="1.2" {W}/>'
    lx, rx = cx - 6, cx + 6   # चित्र में बायाँ = आपका बायाँ
    o += f'<circle cx="{lx}" cy="{cy+5}" r="2.6" fill="{LN}"/><circle cx="{rx}" cy="{cy+5}" r="2.6" fill="{LN}"/>'
    if not l_open: o += f'<rect x="{lx-24}" y="{cy+1}" width="22" height="9" rx="4.5" fill="#f1d3b3" stroke="{LN}" stroke-width="1"/>'
    if not r_open: o += f'<rect x="{rx+2}" y="{cy+1}" width="22" height="9" rx="4.5" fill="#f1d3b3" stroke="{LN}" stroke-width="1"/>'
    if arrow == 'in':
        o += f'<path d="M{cx-34},{cy+34} L{lx-2},{cy+10}" stroke="#4f8a4f" stroke-width="2.2" fill="none"/><path d="M{lx-2},{cy+10} l-2,8 l-6,-5 z" fill="#4f8a4f"/>'
    if arrow == 'out':
        o += f'<path d="M{rx+2},{cy+10} L{cx+32},{cy+34}" stroke="#b5523b" stroke-width="2.2" fill="none"/><path d="M{cx+32},{cy+34} l-8,-1 l4,-6 z" fill="#b5523b"/>'
    return o

def pranayam():
    b = tx(170, 22, 'प्राणायाम — तीन चरण', 13, MAR, w='700')
    cols = [(60, 'भरें', 'बाईं से', '१ बार', dict(l_open=True, r_open=False, arrow='in')),
            (170, 'रोकें', 'दोनों बन्द', '४ बार', dict(l_open=False, r_open=False, arrow=None)),
            (280, 'छोड़ें', 'दाहिनी से', '२ बार', dict(l_open=False, r_open=True, arrow='out'))]
    for i, (x, t1, t2, t3, kw) in enumerate(cols):
        b += num(i + 1, x - 40, 42) + _nose(x, 92, **kw)
        b += tx(x, 158, t1, 13.5, MAR, w='700') + tx(x, 176, t2, 11.5) + tx(x, 194, 'मूलमन्त्र ' + t3, 11.5, LN)
        if i < 2: b += f'<path d="M{x+46},92 h14" stroke="#c9a06a" stroke-width="2"/><path d="M{x+62},92 l-6,-4 v8 z" fill="#c9a06a"/>'
    b += tx(170, 222, 'चित्र में बायाँ = आपका बायाँ', 11, LN, w='500')
    return svg('0 0 340 236', b)

# ---------------- ३. दीप-स्थापना ----------------
def diya(x, y):
    return (f'<path d="M{x-22},{y} Q{x},{y+20} {x+22},{y} Z" fill="{SOFT}" stroke="{LN}" stroke-width="1.4" {W}/>'
            f'<path d="M{x},{y-4} q6,-10 0,-20 q-6,10 0,20 z" fill="#f2b84b" stroke="#d98b2b" stroke-width="1"/>')

def deep():
    b = tx(170, 22, 'दीप (ऊपर से)', 13, MAR, w='700')
    b += f'<rect x="30" y="38" width="280" height="190" rx="8" fill="#fbf0dc" stroke="{LN}" stroke-width="1.2"/>'
    b += yantra(170, 104, 44)
    b += diya(80, 196) + diya(260, 196)
    b += tx(80, 220, 'घी', 13, MAR, w='700') + tx(260, 220, 'तेल', 13, MAR, w='700')
    b += tx(80, 246, 'सफ़ेद बत्ती · आपके बाएँ', 11, INK) + tx(260, 246, 'लाल बत्ती · आपके दाहिने', 11, INK)
    b += you(170, 270)
    return svg('0 0 340 314', b)

# ---------------- ४. पुष्पाञ्जलि ----------------
def pushpanjali():
    b = tx(170, 22, 'श्रीचक्र (ऊपर से)', 13, MAR, w='700')
    cx, cy = 170, 142
    b += yantra(cx, cy, 86)
    for n, x, y, dx, dy in ((1, cx, cy, 14, -14), (2, cx, cy + 72, 16, 0), (3, cx - 72, cy, 0, -16), (4, cx + 72, cy, 0, -16)):
        b += flower(x, y, 7) + num(n, x + dx, y + dy, 8.5)
    b += you(170, 268)
    return svg('0 0 340 312', b)

# शीर्षक-अंश → चित्र
FIGS = {'द्वारदेवता पूजन': door, 'मूलमन्त्र प्राणायामः': pranayam, 'दीपपूजा': deep, 'पुष्पाञ्जलिः': pushpanjali}
# न्यास के चित्र पूरी तरह हटाने हैं (शीर्षक-अंश)
DROP = ('देहरक्षा', 'ऋष्यादिन्यासः', 'करन्यासः', 'अङ्गन्यासः')
