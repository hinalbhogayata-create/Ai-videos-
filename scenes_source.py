"""Generate faint, animated line-art ritual scenes for the home-page hero background."""
G = 440  # ground line in a 1200 x 500 viewBox


def seated(x, s=1.0, face=1, rishi=False, offer=False, folded=False, book=False, lean=0, cls=''):
    """A seated (cross-legged) figure. face=1 looks right, -1 looks left."""
    g = G
    p = []
    p.append(f'<ellipse cx="0" cy="{-16*s:.1f}" rx="{58*s:.1f}" ry="{17*s:.1f}"/>')  # crossed legs
    p.append(f'<path d="M{-30*s:.1f} {-22*s:.1f} Q{-36*s:.1f} {-80*s:.1f} {-18*s:.1f} {-102*s:.1f} '
             f'L{18*s:.1f} {-102*s:.1f} Q{36*s:.1f} {-80*s:.1f} {30*s:.1f} {-22*s:.1f} Z"/>')  # torso
    p.append(f'<circle cx="{3*s:.1f}" cy="{-122*s:.1f}" r="{17*s:.1f}"/>')  # head
    if rishi:
        p.append(f'<circle cx="{-2*s:.1f}" cy="{-144*s:.1f}" r="{8*s:.1f}"/>')  # top-knot
        p.append(f'<path d="M{-8*s:.1f} {-112*s:.1f} Q{6*s:.1f} {-80*s:.1f} {18*s:.1f} {-110*s:.1f} Z"/>')  # beard
    if offer:  # arm reaching forward, animated (offering ahuti)
        p.append(f'<g class="offer"><path d="M{14*s:.1f} {-92*s:.1f} L{62*s:.1f} {-64*s:.1f}" '
                 f'stroke-width="{11*s:.1f}" stroke-linecap="round" fill="none" stroke="currentColor"/>'
                 f'<circle cx="{66*s:.1f}" cy="{-62*s:.1f}" r="{6*s:.1f}"/></g>')
    if folded:  # namaste hands
        p.append(f'<path d="M{12*s:.1f} {-70*s:.1f} L{34*s:.1f} {-96*s:.1f} L{30*s:.1f} {-66*s:.1f} Z"/>')
    if book:
        p.append(f'<rect x="{18*s:.1f}" y="{-78*s:.1f}" width="{34*s:.1f}" height="{22*s:.1f}" rx="2" '
                 f'transform="rotate(-12 {18*s:.1f} {-78*s:.1f})"/>')
    legs, upper = p[0], ''.join(p[1:])
    if lean:
        upper = f'<g transform="rotate({lean} 0 {-22*s:.1f})">{upper}</g>'
    return f'<g class="{cls}" transform="translate({x},{g}) scale({face},1)">{legs}{upper}</g>'


def flames(x, y, s=1.0, n=3):
    out = []
    offs = [(-14, 0.75, 0.0), (0, 1.0, 0.35), (14, 0.8, 0.7), (-7, 0.55, 0.2), (8, 0.6, 0.5)][:n]
    for dx, k, delay in offs:
        h = 70 * s * k; w = 18 * s * k
        cx = x + dx * s
        out.append(f'<path class="flame" style="animation-delay:{delay}s" d="M{cx:.1f} {y-h:.1f} '
                   f'C{cx+w:.1f} {y-h*0.55:.1f} {cx+w*0.9:.1f} {y-h*0.1:.1f} {cx:.1f} {y:.1f} '
                   f'C{cx-w*0.9:.1f} {y-h*0.1:.1f} {cx-w:.1f} {y-h*0.55:.1f} {cx:.1f} {y-h:.1f} Z"/>')
    return ''.join(out)


def smoke(x, y, n=3):
    out = []
    for i in range(n):
        out.append(f'<path class="smoke" style="animation-delay:{i*1.6}s" d="M{x+i*8-8} {y} '
                   f'q-18 -25 0 -50 q18 -25 0 -50" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>')
    return ''.join(out)


def havan_kund(x, s=1.0):
    g = G
    return (f'<rect x="{x-62*s:.1f}" y="{g-28*s:.1f}" width="{124*s:.1f}" height="{28*s:.1f}" rx="3"/>'
            f'<rect x="{x-46*s:.1f}" y="{g-46*s:.1f}" width="{92*s:.1f}" height="{20*s:.1f}" rx="3"/>'
            + flames(x, g - 46 * s, s, 5))


def kalash(x, y, s=1.0, coconut=True):
    out = (f'<ellipse cx="{x}" cy="{y-24*s:.1f}" rx="{26*s:.1f}" ry="{24*s:.1f}"/>'
           f'<rect x="{x-11*s:.1f}" y="{y-58*s:.1f}" width="{22*s:.1f}" height="{14*s:.1f}"/>'
           f'<path d="M{x-28*s:.1f} {y-58*s:.1f} Q{x-10*s:.1f} {y-74*s:.1f} {x} {y-58*s:.1f} Q{x+10*s:.1f} {y-74*s:.1f} {x+28*s:.1f} {y-58*s:.1f} Z"/>')
    if coconut:
        out += f'<ellipse cx="{x}" cy="{y-76*s:.1f}" rx="{13*s:.1f}" ry="{16*s:.1f}"/>'
    return out


def diya(x, y, s=1.0):
    return (f'<path d="M{x-20*s:.1f} {y-8*s:.1f} Q{x} {y+10*s:.1f} {x+20*s:.1f} {y-8*s:.1f} Z"/>'
            + flames(x, y - 8 * s, 0.35 * s, 1))


def standing(x, s=1.0, bride=False, cls='', y=G):
    p = [f'<path d="M{-15*s:.1f} {-118*s:.1f} L{15*s:.1f} {-118*s:.1f} L{27*s:.1f} 0 L{-27*s:.1f} 0 Z"/>',
         f'<circle cx="0" cy="{-134*s:.1f}" r="{14*s:.1f}"/>']
    if bride:
        p.append(f'<path d="M{-18*s:.1f} {-140*s:.1f} Q0 {-162*s:.1f} {18*s:.1f} {-140*s:.1f} L{30*s:.1f} {-70*s:.1f} L{-30*s:.1f} {-70*s:.1f} Z" opacity=".75"/>')
    else:
        p.append(f'<ellipse cx="0" cy="{-148*s:.1f}" rx="{17*s:.1f}" ry="{9*s:.1f}"/>')  # turban
    return f'<g class="{cls}" transform="translate({x},{y})">{"".join(p)}</g>'


# ---------------- Scene 1: Yajna ----------------
yajna = (havan_kund(600, 1.2) + smoke(600, 300, 3)
         + seated(430, 1.05, 1, rishi=True, offer=True) + seated(770, 1.05, -1, rishi=True, offer=True)
         + seated(290, 0.85, 1, rishi=True, folded=True) + seated(910, 0.85, -1, rishi=True, folded=True)
         + kalash(190, G, 0.9) + kalash(1010, G, 0.9))

# ---------------- Scene 2: Namkaran ----------------
namkaran = (seated(560, 1.15, 1)
            # baby in mother's arms
            + f'<ellipse cx="600" cy="{G-80}" rx="44" ry="15"/><circle cx="646" cy="{G-86}" r="12"/>'
            + seated(712, 1.15, -1, lean=22)
            # whisper waves from father toward baby's ear
            + ''.join(f'<path class="whisper" style="animation-delay:{i*0.5}s" d="M{676-i*9} {G-108+i*3} q-10 10 0 20" '
                      f'fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>' for i in range(3))
            + kalash(380, G, 0.9) + diya(470, G - 4, 1.2) + diya(820, G - 4, 1.2)
            + '<path d="M860 440 l14 -26 l14 26 z M874 414 v-40"/>')  # small lamp stand

# ---------------- Scene 3: Vivah – mangal phere ----------------
mandap = ('<rect x="380" y="150" width="14" height="290"/><rect x="806" y="150" width="14" height="290"/>'
          '<path d="M360 152 Q600 40 840 152 Z"/>'
          + ''.join(f'<path d="M{x} 160 q{w/2} 30 {w} 0" fill="none" stroke="currentColor" stroke-width="5"/>' for x, w in [(394, 136), (530, 140), (670, 136)]))
orbit = 'M600 410 m-150 0 a150 40 0 1 0 300 0 a150 40 0 1 0 -300 0'
couple = (standing(0, 0.95, bride=False, y=0) + standing(52, 0.9, bride=True, y=0)
          + '<path d="M10 -70 Q26 -40 44 -66" fill="none" stroke="currentColor" stroke-width="5"/>')  # granthi bandhan
vivah = (mandap + f'<rect x="560" y="{G-26}" width="80" height="26" rx="3"/>' + flames(600, G - 26, 1.0, 5)
         + f'<g><g transform="translate(-26,0)">{couple}</g>'
         f'<animateMotion dur="14s" repeatCount="indefinite" path="{orbit}"/></g>')

# ---------------- Scene 4: Satyanarayan Katha ----------------
banana = lambda x, d: (f'<path d="M{x} 440 L{x} 210" stroke="currentColor" stroke-width="8" fill="none"/>'
                       + ''.join(f'<path d="M{x} {y} q{d*60} -30 {d*95} 10 q{-d*50} 0 {-d*95} -10 Z"/>' for y in (230, 280, 330)))
satya = (banana(470, -1) + banana(730, 1)
         + '<rect x="500" y="330" width="200" height="110" rx="4"/>'          # chowki
         + '<rect x="555" y="190" width="90" height="120" rx="6" fill="none" stroke="currentColor" stroke-width="6"/>'
         + '<circle cx="600" cy="235" r="26" fill="none" stroke="currentColor" stroke-width="5"/>'  # Vishnu frame halo
         + kalash(600, 330, 0.8) + diya(530, 326, 1.0) + diya(670, 326, 1.0)
         + seated(330, 1.05, 1, book=True)
         + seated(870, 0.95, -1, folded=True) + seated(990, 0.85, -1, folded=True))

# ---------------- Scene 5: Griha Pravesh / Aarti ----------------
toran = ''.join(f'<circle cx="{x}" cy="{150+int(18*__import__("math").sin((x-470)/260*3.14159))}" r="9"/>' for x in range(470, 735, 22))
griha = ('<path d="M450 440 L450 190 Q600 90 750 190 L750 440" fill="none" stroke="currentColor" stroke-width="10"/>'
         '<rect x="530" y="250" width="140" height="190" rx="4" fill="none" stroke="currentColor" stroke-width="6"/>'
         + toran + kalash(415, G, 0.9) + kalash(785, G, 0.9)
         + '<path d="M585 330 h30 M600 315 v30 M585 315 v15 M615 345 v-15 M600 315 h15 M600 345 h-15" stroke="currentColor" stroke-width="5" fill="none"/>'  # swastik
         + standing(880, 1.05, bride=True)
         + '<g><g transform="translate(838,372)"><ellipse cx="0" cy="0" rx="26" ry="7"/>' + flames(0, -4, 0.35, 3) + '</g>'
           '<animateTransform attributeName="transform" type="rotate" values="0 870 366;360 870 366" dur="4s" repeatCount="indefinite"/></g>'
         + standing(300, 1.0) + standing(350, 0.95, bride=True))

SCENES = [
    ('yajna', yajna, 'यज्ञ · Havan'),
    ('namkaran', namkaran, 'नामकरण संस्कार · Naming Ceremony'),
    ('vivah', vivah, 'विवाह संस्कार · Mangal Phere'),
    ('satya', satya, 'सत्यनारायण कथा · Satyanarayan Katha'),
    ('griha', griha, 'गृह प्रवेश · Griha Pravesh'),
]


def html():
    groups = ''.join(f'<g class="scene{" on" if i == 0 else ""}" data-cap="{cap}">{body}</g>'
                     for i, (k, body, cap) in enumerate(SCENES))
    return ('<div class="scene-stage" aria-hidden="true">'
            f'<svg viewBox="0 0 1200 500" preserveAspectRatio="xMidYMax meet" fill="currentColor">{groups}</svg>'
            f'<p class="scene-cap">{SCENES[0][2]}</p></div>')


if __name__ == '__main__':
    import sys
    open(sys.argv[1], 'w').write(html())
