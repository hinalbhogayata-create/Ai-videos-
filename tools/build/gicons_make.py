from PIL import Image, ImageDraw, ImageFilter
import json, sys
im=Image.open('/root/.claude/uploads/96539320-c122-548b-9c23-23cdf8f85eb5/c8fc5626-image.png').convert('RGBA')
C=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'gicons_centres.json')))  # C[col][row]=(cx,cy,w)
B=[131,115,99,94,94]
names="gita gita-note bhagavat shrichakra shrichakra-krama panchang vivah saptapadi sanskar tulsi-vivah dakshin markandeya tarpan kharmas tulsi-script school-guide flyers gujarati-font f-apps f-shastra f-nitya f-vivah f-puja f-sangrah f-seva".split()
out=sys.argv[1]; K=4; S=256*K
def ring():
    r=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(r);c=S/2
    for rad,col in [(127,'#6e3c08'),(125.5,'#d9a73a'),(122,'#f6dc8e'),(118.5,'#e7bd52'),(114,'#b8801a'),(111.5,'#f3d27a'),(109,'#7a1520'),(106.5,None)]:
        R=rad*K
        if col: d.ellipse((c-R,c-R,c+R,c+R),fill=col)
        else: d.ellipse((c-R,c-R,c+R,c+R),fill=(0,0,0,0))
    # small gold dots on band
    import math
    for i in range(36):
        t=i*math.pi/18;R=120.3*K;x=c+R*math.cos(t);y=c+R*math.sin(t);q=1.6*K
        d.ellipse((x-q,y-q,x+q,y+q),fill='#a8321b')
    return r
RING=ring()
AR=107  # art radius on 256 canvas
for i,n in enumerate(names):
    row,col=divmod(i,5);cx,cy,w=C[col][row];a=w/2;b=B[row]
    m=27; aw=a-m; ah=b-m*b/a
    s=min(aw/ah,1.18); r=ah*s           # radius in stretched px
    hw=r; hh=r/s                         # crop half-width, half-height in source
    cr=im.crop((round(cx-hw),round(cy-hh),round(cx+hw),round(cy+hh))).convert('RGB')
    cr=cr.resize((2*AR*K,2*AR*K),Image.LANCZOS)
    art=Image.new('RGBA',(S,S),(0,0,0,0));off=S//2-AR*K;art.paste(cr,(off,off))
    mk=Image.new('L',(S,S),0);ImageDraw.Draw(mk).ellipse((off,off,off+2*AR*K,off+2*AR*K),fill=255)
    base=Image.new('RGBA',(S,S),(0,0,0,0));base.paste(art,(0,0),mk)
    base.alpha_composite(RING)
    base.resize((256,256),Image.LANCZOS).save(f'{out}/{n}.webp',quality=84,method=6)
