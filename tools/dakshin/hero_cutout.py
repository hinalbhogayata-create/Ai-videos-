#!/usr/bin/env python3
"""Dakshin puja paddhati hero: acharya cutout photo on a maroon/gold banner (replaces the photo background). Idempotent.
Usage: hero_cutout.py <gh-pages worktree>"""
import sys, os, re, shutil
G = sys.argv[1]
d = f'{G}/granthalaya/dakshin-puja-paddhati'
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build', 'acharya-cutout.webp'), f'{d}/acharya-cutout.webp')
p = f'{d}/index.html'; t = open(p, encoding='utf-8').read()
CSS = '''<!--dkcut--><style>
.ph{background:
 url(acharya-cutout.webp) 62% 100%/auto 94% no-repeat,
 radial-gradient(42% 50% at 62% 48%,rgba(255,196,90,.55),rgba(255,160,60,.18) 55%,rgba(255,160,60,0) 72%),
 url(/images/mandala.svg) 62% 46%/min(560px,90%) no-repeat,
 radial-gradient(70% 95% at 62% 42%,#7d1622,#5c0a18 72%)!important}
.ph{animation:dkg 10s ease-in-out infinite}
.ph::after{content:"";position:absolute;left:0;right:0;bottom:0;height:22%;background:linear-gradient(0deg,rgba(61,6,16,.75),rgba(61,6,16,0));pointer-events:none}
.ph span{z-index:2;font-size:18px!important;line-height:1.35;text-align:right;padding:8px 16px!important;border-radius:12px!important;background:rgba(61,6,16,.78)!important;border:1px solid rgba(242,183,5,.7)!important}
.ph span small{display:block;font:600 12px/1.4 Mukta,sans-serif;color:#f2b705;letter-spacing:.12em}
@keyframes dkg{50%{filter:saturate(1.08) brightness(1.04)}}
@media(max-width:820px){.ph{height:420px!important;background:
 url(acharya-cutout.webp) 50% 100%/auto 96% no-repeat,
 radial-gradient(55% 46% at 50% 46%,rgba(255,196,90,.55),rgba(255,160,60,.15) 58%,rgba(255,160,60,0) 75%),
 url(/images/mandala.svg) 50% 40%/360px no-repeat,
 radial-gradient(120% 90% at 50% 25%,#8e1b24,#5c0a18 60%,#3d0610)!important}}
@media(prefers-reduced-motion:reduce){.ph{animation:none}}
</style><!--/dkcut-->'''
t = re.sub(r'<!--dkcut-->.*?<!--/dkcut-->', '', t, flags=re.S)
t = t.replace('</head>', CSS + '\n</head>', 1)
t = t.replace('aria-label="आचार्य श्री, पूजा वेदी के सामने नमस्कार मुद्रा में"><span>आचार्य श्री</span>',
              'aria-label="आचार्य श्री हिनलभाई भोगायता"><span><small>रचयिता</small>आचार्य श्री हिनलभाई भोगायता</span>')
open(p, 'w', encoding='utf-8').write(t); print('dakshin hero ok')
