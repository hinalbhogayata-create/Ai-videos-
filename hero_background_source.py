"""Use the 15 illustrated ritual scenes as the faint animated home-hero background."""
import os, re
os.chdir('/home/user/Ai-videos-/website')

SCENES = [
    ('yajna',         '50% 45%', 'वैदिक यज्ञ / हवन · Vedic Yajna'),
    ('vivah',         '50% 40%', 'विवाह संस्कार · Wedding Ceremony'),
    ('namkaran',      '50% 50%', 'नामकरण संस्कार · Namkaran'),
    ('satyanarayan',  '50% 40%', 'सत्यनारायण कथा · Satyanarayan Katha'),
    ('griha-pravesh', '50% 50%', 'गृह प्रवेश · Griha Pravesh'),
    ('ganesh-puja',   '50% 40%', 'गणेश पूजन · Ganesh Puja'),
    ('lakshmi-puja',  '50% 40%', 'लक्ष्मी पूजन · Lakshmi Puja'),
    ('navratri',      '50% 40%', 'नवरात्रि पूजन · Navratri Puja'),
    ('vahan-puja',    '50% 50%', 'वाहन पूजन · Car Puja'),
    ('vastu-puja',    '50% 55%', 'वास्तु पूजन · Vastu Puja'),
    ('sundarkand',    '50% 40%', 'सुन्दरकाण्ड पाठ · Sundarkand Path'),
    ('gita-katha',    '50% 40%', 'श्रीमद्भगवद्गीता / कथा · Bhagavad Gita Katha'),
    ('shraddh',       '50% 50%', 'श्राद्ध कर्म · Shraddh Karma'),
    ('jyotish',       '50% 50%', 'ज्योतिष परामर्श · Astrology Consultation'),
    ('anya-puja',     '50% 50%', 'अन्य पूजन एवं संस्कार · Other Pujas & Sanskars'),
]
layers = ''.join(
    f'<div class="scene{" on" if i == 0 else ""}" data-cap="{cap}" '
    f'style="background-image:url(images/hero/art-{f}.jpg);background-position:{pos}"></div>'
    for i, (f, pos, cap) in enumerate(SCENES))
stage = (f'<div class="scene-stage real" aria-hidden="true">{layers}'
         f'<p class="scene-cap">{SCENES[0][2]}</p></div>')

s = open('index.html').read()
s, n = re.subn(r'<div class="scene-stage[^"]*".*?<p class="scene-cap">.*?</p></div>', stage, s, count=1, flags=re.S)
open('index.html', 'w').write(s)
print('replaced', n)

# illustrations are lower-resolution: a touch of blur hides upscaling softness
css = open('css/style.css').read()
if 'v15 — illustrated scenes' not in css:
    css += """
/* v15 — illustrated scenes: soften slightly (they are upscaled) */
.scene-stage.real .scene { filter: saturate(.9) blur(1.5px); }
"""
    open('css/style.css', 'w').write(css)

# drop the now-unused real-photo copies made for the old background
import glob
for f in glob.glob('images/hero/*.jpg'):
    if not os.path.basename(f).startswith('art-'):
        print('unused', f)
