"""Add a 'Powered by Niyati' pill to QR cards and to the branded social-media photos/videos."""
import glob, os, subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = '/home/user/Ai-videos-'
BRAND = Image.open(f'{ROOT}/website/images/niyati-brand.png').convert('RGBA')
GOLD_L = (241, 207, 115); CREAM = (243, 227, 208); MAROON_D = (63, 8, 18); GOLD = (212, 164, 55)


def font(name, sz):
    return ImageFont.truetype(glob.glob('/usr/share/fonts/**/' + name, recursive=True)[0], sz)


def pill(h):
    """Render the 'POWERED BY [logo] Niyati / Hindu Religious Work Service' pill at height h (RGBA)."""
    s = 4  # supersample
    H = h * s
    f_lab = font('DejaVuSans.ttf', int(H * 0.20))
    f_name = font('DejaVuSerif-Bold.ttf', int(H * 0.34))
    f_sub = font('DejaVuSans.ttf', int(H * 0.17))
    pad = int(H * 0.32); logo = int(H * 0.78); gap = int(H * 0.16)
    tmp = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    w_lab = tmp.textlength('POWERED BY', font=f_lab)
    w_txt = max(tmp.textlength('Niyati', font=f_name), tmp.textlength('Hindu Religious Work Service', font=f_sub))
    W = int(pad + w_lab + gap + logo + gap + w_txt + pad)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], radius=H // 2, fill=MAROON_D + (225,), outline=GOLD + (255,), width=max(2, H // 40))
    x = pad
    d.text((x, H / 2), 'POWERED BY', font=f_lab, fill=CREAM, anchor='lm'); x += w_lab + gap
    lg = BRAND.resize((logo, logo), Image.LANCZOS); im.paste(lg, (int(x), (H - logo) // 2), lg); x += logo + gap
    d.text((x, H * 0.40), 'Niyati', font=f_name, fill=GOLD_L, anchor='lm')
    d.text((x, H * 0.70), 'Hindu Religious Work Service', font=f_sub, fill=CREAM, anchor='lm')
    return im.resize((W // s, h), Image.LANCZOS)


# ---------- QR cards ----------
os.chdir(f'{ROOT}/qr')
subprocess.run(['python3', 'make_qr.py'], check=True)  # fresh cards
for f in ['niyati-website-qr-card.png', 'niyati-google-review-qr-card.png']:
    c = Image.open(f).convert('RGBA')
    d = ImageDraw.Draw(c)
    d.rectangle([0, 1696, c.width, c.height], fill=(255, 248, 236, 255))  # clear bottom margin
    p = pill(64)
    c.alpha_composite(p, ((c.width - p.width) // 2, 1690))
    c.convert('RGB').save(f, dpi=(300, 300))
    print('card', f)

# ---------- branded photos ----------
os.chdir(ROOT)
for p in sorted(glob.glob('website/images/photos/*.jpg')):
    im = Image.open(p).convert('RGB')
    short = min(im.size)
    size = max(90, int(short * 0.16)); margin = int(short * 0.03)
    lg = BRAND.resize((size, size), Image.LANCZOS)
    im.paste(lg, (im.width - size - margin, margin), lg)
    pl = pill(max(34, int(short * 0.075)))
    im.paste(pl, (im.width - pl.width - margin, im.height - pl.height - margin), pl)
    im.save(f'branded/photos/{os.path.basename(p)}', quality=90, optimize=True, progressive=True)
print('photos done')

# ---------- branded videos ----------
for v in sorted(glob.glob('website/videos/*.mp4')):
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                    '-of', 'csv=p=0', v], capture_output=True, text=True).stdout.strip().split(','))
    short = min(w, h); size = int(short * 0.16) // 2 * 2; margin = int(short * 0.03)
    ov = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    lg = BRAND.resize((size, size), Image.LANCZOS); ov.paste(lg, (w - size - margin, margin), lg)
    pl = pill(int(short * 0.075)); ov.paste(pl, (w - pl.width - margin, h - pl.height - margin), pl)
    ov_path = '/tmp/claude-0/-home-user-Ai-videos-/aaa54d12-cb61-5683-933c-c0ad20607f73/scratchpad/ov.png'
    ov.save(ov_path)
    audio = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', v],
                           capture_output=True, text=True).stdout.strip()
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', ov_path, '-filter_complex', '[0:v][1:v]overlay=0:0[out]', '-map', '[out]']
    cmd += ['-map', '0:a', '-c:a', 'copy'] if audio else []
    cmd += ['-c:v', 'libx264', '-crf', '23', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
            f'branded/videos/{os.path.basename(v)}']
    subprocess.run(cmd, check=True)
    print('video', os.path.basename(v))
