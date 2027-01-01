"""Draws the login background (Dashboard > Branding > splash screen), 1920x1080.   Usage: python tools/build_branding.py"""
import pathlib
from build_logo import BAR, RING
from glass import Studio, glass, image
root = pathlib.Path(__file__).resolve().parent.parent; (root / "assets/branding").mkdir(parents=True, exist_ok=True)
st = Studio(1920, 1080)
back = '''<defs><linearGradient id="v" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#070816"/><stop offset=".45" stop-color="#1f1d78"/><stop offset=".78" stop-color="#5b5bf0"/><stop offset="1" stop-color="#63dcff"/></linearGradient>
<filter id="q" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="120"/></filter>
<linearGradient id="d" x2="0" y2="1"><stop stop-color="#070816" stop-opacity=".42"/><stop offset=".3" stop-color="#070816" stop-opacity="0"/><stop offset=".7" stop-color="#070816" stop-opacity="0"/><stop offset="1" stop-color="#070816" stop-opacity=".6"/></linearGradient></defs>
<rect width="1920" height="1080" fill="url(#v)"/><g filter="url(#q)"><circle cx="1730" cy="860" r="300" fill="#ff6fb0" opacity=".85"/><circle cx="1180" cy="960" r="260" fill="#a24df2" opacity=".75"/><circle cx="1250" cy="160" r="220" fill="#4f7dff" opacity=".7"/></g>
<path d="M0 760Q480 620 960 750T1920 660V1080H0Z" fill="#2b1f9a" opacity=".38"/><path d="M0 900Q560 770 1100 890T1920 830V1080H0Z" fill="#0f0b45" opacity=".62"/><rect width="1920" height="1080" fill="url(#d)"/>'''
img = st.svg(back, False)[..., :3]
M = lambda s: st.mask(f'<g transform="translate(1180 210) scale(1.27)">{s}</g>')
img = glass(img, st.mask('<circle cx="230" cy="930" r="320"/>'), tint=("#ffffff", "#b9c8ff"), a=.1, soft=6, bevel=90, bend=60)
img = glass(img, st.mask('<circle cx="660" cy="170" r="92"/>'), tint=("#ffffff", "#b9c8ff"), a=.08, soft=4, bevel=46, bend=40)
img = glass(img, M(RING.format("#fff")), tint=("#ffffff", "#e6dcff"), a=.2, soft=12, bevel=62, bend=52)
img = glass(img, M(BAR.format("")), tint=("#ffffff", "#ffffff"), a=.58, soft=10, bevel=56, bend=50, shadow=.42)
st.close(); image(img).save(root / "assets/branding/glassly-login.jpg", quality=92, subsampling=0)
