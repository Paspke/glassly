"""Draws the Glassly logo (SVG), the app icons and the favicon set.   Usage: python tools/build_logo.py
Needs: numpy scipy pillow playwright fonttools"""
import base64, io, math, pathlib
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image
from glass import Studio, glass, image

root = pathlib.Path(__file__).resolve().parent.parent
out = root / "assets/logo"; out.mkdir(parents=True, exist_ok=True)

# ── The mark: an open ring and a clear capsule laid over its end form a "G" ──
R, SW, C = 192, 124, 256
a0, a1 = math.radians(-47), math.radians(14)
p = lambda a: f"{C + R * math.cos(a):.1f} {C + R * math.sin(a):.1f}"
ARC = f"M{p(a0)}A{R} {R} 0 1 0 {p(a1)}"
RING = '<path d="' + ARC + f'" fill="none" stroke="{{}}" stroke-width="{SW}" stroke-linecap="round"/>'
BX, BY, BW, BH = 236, 206, 276, 124
BAR = f'<rect x="{BX}" y="{BY}" width="{BW}" height="{BH}" rx="{BH/2}" {{}}/>'


def symbol(light=False):
    """light=True: the capsule gets a cool tint and a darker edge, so it stays visible on light backgrounds."""
    s = f'''<defs><linearGradient id="a" gradientUnits="userSpaceOnUse" x1="60" y1="40" x2="430" y2="480"><stop stop-color="#62e6ff"/><stop offset=".42" stop-color="#6f7bff"/><stop offset=".72" stop-color="#a45cf6"/><stop offset="1" stop-color="#ff7ab8"/></linearGradient>
<linearGradient id="b" x2=".25" y2="1"><stop stop-color="#fff" stop-opacity=".92"/><stop offset=".55" stop-color="#e4e6ff" stop-opacity=".66"/><stop offset="1" stop-color="#c9ccff" stop-opacity=".74"/></linearGradient>
<linearGradient id="r" x2=".8" y2="1"><stop stop-color="#fff"/><stop offset=".4" stop-color="#fff" stop-opacity=".3"/><stop offset=".65" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity=".8"/></linearGradient>
<linearGradient id="h" x2=".6" y2="1"><stop stop-color="#fff" stop-opacity=".75"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="c">{BAR.format("")}</clipPath><mask id="m">{RING.format("#fff")}</mask><mask id="n"><path fill="#fff" d="M0 0H520V520H0Z"/>{BAR.format('fill="#000"')}</mask>
<filter id="f" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="13"/></filter><filter id="s" x="-30%" y="-60%" width="160%" height="240%"><feGaussianBlur stdDeviation="11"/></filter></defs>
<g mask="url(#n)">{RING.format("url(#a)")}<g mask="url(#m)"><circle cx="{C}" cy="{C}" r="{R + SW/2 - 3}" fill="none" stroke="url(#h)" stroke-width="7"/><circle cx="{C}" cy="{C}" r="{R - SW/2 + 2}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="5"/><g filter="url(#s)" opacity=".5" transform="translate(0 16)">{BAR.format('fill="#1b0f58"')}</g></g></g>
<g clip-path="url(#c)"><g filter="url(#f)">{RING.format("url(#a)")}</g>{BAR.format('fill="url(#b)"')}{BAR.format('fill="none" stroke="url(#r)" stroke-width="10"')}</g>'''
    if light:
        s = s.replace('<stop offset=".55" stop-color="#e4e6ff" stop-opacity=".66"/><stop offset="1" stop-color="#c9ccff" stop-opacity=".74"/>', '<stop offset=".5" stop-color="#cfd2ff" stop-opacity=".8"/><stop offset="1" stop-color="#9fa5fb" stop-opacity=".82"/>')
        s += f'<rect x="{BX + 1.5}" y="{BY + 1.5}" width="{BW - 3}" height="{BH - 3}" rx="{BH/2 - 1.5}" fill="none" stroke="#5a55c8" stroke-opacity=".45" stroke-width="3"/>'
    return s


def word(text, size, weight=800, track=-14):
    """Text as an SVG path in Figtree, so the logo needs no font."""
    f = instantiateVariableFont(TTFont(root / "assets/fonts/Figtree.ttf"), {"wght": weight}); gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    pen, x, k = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip(".")), 0, size / upm
    for ch in text:
        g = gs[cmap[ord(ch)]]; g.draw(TransformPen(pen, (k, 0, 0, -k, x * k, 0))); x += g.width + track
    return pen.getCommands(), (x - track) * k


def svg(w, h, inner): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h}" width="{w:g}" height="{h}" role="img"><title>Glassly</title>{inner}</svg>'


if __name__ == "__main__":
    # The mark is the first letter: ring as tall as a capital, "lassly" on the same baseline
    TOP, X = 50, 545
    d, w = word("lassly", 690)
    W, H = round(X + w + 6), 712
    for n, fill in (("", "#fff"), ("-light", "#15162b")):      # "-light" = for light backgrounds
        (out / f"glassly-logo{n}.svg").write_text(svg(W, H, f'<g transform="translate(4 {TOP})">{symbol(n == "-light")}</g><path transform="translate({X} {TOP + 502})" d="{d}" fill="{fill}"/>'))
    (out / "glassly-symbol.svg").write_text(svg(520, 520, f'<g transform="translate(4 4)">{symbol()}</g>'))

    # App icon: the same shapes through the glass renderer, in the three looks Apple uses (default, dark, tinted)
    st = Studio(1024, 1024); G = lambda s: f'<g transform="translate(222 222) scale(1.133)">{s}</g>'
    ring, bar = st.mask(G(RING.format("#fff"))), st.mask(G(BAR.format("")))
    sq = [(math.cos(a / 720 * math.tau), math.sin(a / 720 * math.tau)) for a in range(720)]
    squircle = st.mask('<path d="M' + "L".join(f"{512 + 512 * math.copysign(abs(c) ** .4, c):.1f} {512 + 512 * math.copysign(abs(s) ** .4, s):.1f}" for c, s in sq) + 'Z"/>')

    def icon(back, ring_kw, bar_kw):
        img = glass(st.svg(back, False)[..., :3], ring, soft=10, bevel=46, bend=40, **ring_kw)
        return image(glass(img, bar, soft=9, bevel=42, bend=44, **bar_kw))
    lin = lambda *s: '<defs><linearGradient id="b" x2=".75" y2="1">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in s) + '</linearGradient><filter id="q"><feGaussianBlur stdDeviation="90"/></filter></defs><rect width="1024" height="1024" fill="url(#b)"/>'
    aurora = '<g filter="url(#q)"><circle cx="150" cy="170" r="250" fill="#5fe9ff" opacity=".8"/><circle cx="900" cy="880" r="300" fill="#ff78b4" opacity=".85"/><circle cx="860" cy="160" r="220" fill="#8f7dff" opacity=".7"/></g>'
    looks = {"": icon(lin((0, "#4bbcf5"), (.45, "#5a5cf0"), (1, "#c24fd6")) + aurora, dict(tint=("#ffffff", "#f3e9ff"), a=.46), dict(tint=("#ffffff", "#ffffff"), a=.8, shadow=.42)),
             "-dark": icon(lin((0, "#1a2140"), (1, "#0a0b17")), dict(tint=("#58d6ff", "#b052f0"), a=.86), dict(tint=("#ffffff", "#dcdcff"), a=.62, shadow=.5)),
             "-tinted": icon(lin((0, "#3a3a44"), (1, "#0e0e12")), dict(tint=("#ffffff", "#a8a8b8"), a=.5), dict(tint=("#ffffff", "#f0f0f5"), a=.8, shadow=.5))}
    alpha = Image.fromarray((squircle * 255).astype("uint8")).resize((1024, 1024), Image.LANCZOS)
    for n, im in looks.items():
        im.save(out / f"glassly-icon{n}-full.png"); im = im.copy(); im.putalpha(alpha); im.save(out / f"glassly-icon{n}.png")
    for n in ("logo", "logo-light", "symbol"):
        s = (out / f"glassly-{n}.svg").read_text(); pw, ph = (W, H) if "logo" in n else (520, 520)
        st.p.set_viewport_size({"width": pw, "height": ph}); st.p.set_content(f'<body style="margin:0;background:transparent">{s}'); st.p.screenshot(path=str(out / f"glassly-{n}.png"), omit_background=True)
    st.close()
