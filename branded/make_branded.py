"""Make branded copies (Niyati logo in the corner) of every ritual photo and video."""
import glob, os, subprocess
from PIL import Image

ROOT = '/home/user/Ai-videos-'
LOGO = Image.open(f'{ROOT}/website/images/niyati-brand.png').convert('RGBA')
OUT = f'{ROOT}/branded'
os.makedirs(f'{OUT}/photos', exist_ok=True)
os.makedirs(f'{OUT}/videos', exist_ok=True)


def brand_photo(src, dst):
    im = Image.open(src).convert('RGB')
    short = min(im.size)
    size = max(90, int(short * 0.16))          # logo ~16% of the short side
    margin = int(short * 0.03)
    logo = LOGO.resize((size, size), Image.LANCZOS)
    im.paste(logo, (im.width - size - margin, margin), logo)
    im.save(dst, quality=90, optimize=True, progressive=True)


photos = sorted(glob.glob(f'{ROOT}/website/images/photos/*.jpg'))
for p in photos:
    brand_photo(p, f'{OUT}/photos/{os.path.basename(p)}')
print('photos', len(photos))

# logo file for ffmpeg overlay
logo_png = f'{OUT}/.logo-overlay.png'
LOGO.save(logo_png)

videos = sorted(glob.glob(f'{ROOT}/website/videos/*.mp4'))
for v in videos:
    dst = f'{OUT}/videos/{os.path.basename(v)}'
    has_audio = bool(subprocess.run(
        ['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', v],
        capture_output=True, text=True).stdout.strip())
    # logo width = 16% of the video's short side, top-right with 3% margin
    fc = ("[1:v][0:v]scale2ref=w='0.16*min(main_w,main_h)':h=ow[lg][base];"
          "[base][lg]overlay=x='main_w-overlay_w-0.03*min(main_w,main_h)':y='0.03*min(main_w,main_h)':format=auto[out]")
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', logo_png, '-filter_complex', fc, '-map', '[out]']
    cmd += ['-map', '0:a', '-c:a', 'copy'] if has_audio else []
    cmd += ['-c:v', 'libx264', '-crf', '23', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', dst]
    subprocess.run(cmd, check=True)
    print('video', os.path.basename(v), 'audio' if has_audio else 'no-audio')

os.remove(logo_png)
