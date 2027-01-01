"""Draws the library covers (SVG).   Usage: python tools/build_covers.py <output folder>
The theme: a red circle that plays a different role in every picture.
Afterwards turn each SVG into a 1280x720 WebP in assets/covers and run build_theme.py."""
import math, os, random, sys

RED = "#e50914"
W, H = 1280, 720
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)

def rect(x, y, w, h, f, extra=""): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" {extra}/>'
def circ(x, y, r, f, extra=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {extra}/>'
def path(d, f="none", extra=""): return f'<path d="{d}" fill="{f}" {extra}/>'
def poly(pts, f, extra=""): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{f}" {extra}/>'
def g(inner, extra=""): return f"<g {extra}>{inner}</g>"
def vgrad(i, *stops): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + "</linearGradient>"
def glow(x, y, r, c, o=.55):
    i = f"gl{int(x)}{int(y)}{int(r)}{c[1:]}"
    return f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' + circ(x, y, r, f"url(#{i})")
def sun(x, y, r): return glow(x, y, r * 2.1, "#ff2a1f", .5) + circ(x, y, r, "url(#sun)")
def stars(rng, n, y1, c="#fff"): return "".join(circ(rng.uniform(0, W), rng.uniform(0, y1), rng.choice([.9, 1.2, 1.8]), c, f'opacity="{rng.uniform(.25, .9):.2f}"') for _ in range(n))
def ridge(rng, y, amp, step, f, x0=-20):
    pts = [(x0, H + 5)]; x = x0
    while x < W + step: pts.append((x, y + rng.uniform(-amp, amp))); x += step * rng.uniform(.6, 1.4)
    return poly(pts + [(W + 20, H + 5)], f)

def save(name, body, shade="#0b0b0d", left=.9):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>
{vgrad("sun", (0, "#ff3b30"), (.55, RED), (1, "#b00610"))}
<linearGradient id="fl"><stop offset="0" stop-color="{shade}" stop-opacity="{left}"/><stop offset=".28" stop-color="{shade}" stop-opacity="{left*.62:.2f}"/><stop offset=".6" stop-color="{shade}" stop-opacity="0"/></linearGradient>
<linearGradient id="fb" x1="0" y1="0" x2="0" y2="1"><stop offset=".5" stop-color="{shade}" stop-opacity="0"/><stop offset=".82" stop-color="{shade}" stop-opacity=".66"/><stop offset="1" stop-color="{shade}" stop-opacity=".92"/></linearGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  .55 0 0 0 -.2"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="14"/></filter></defs>
{body}
<rect width="{W}" height="{H}" fill="url(#fl)"/><rect width="{W}" height="{H}" fill="url(#fb)"/>
<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".22" style="mix-blend-mode:overlay"/></svg>'''
    open(f"{OUT}/{name}.svg", "w").write(svg)

# ── Movies: a drive-in in the desert ────────────────────────────────────────────
def movies():
    r = random.Random(3)
    b = vgrad("sky", (0, "#170b26"), (.5, "#5b1c3d"), (.8, "#d4572f"), (1, "#f0a04b")) + rect(0, 0, W, 560, "url(#sky)") + stars(r, 110, 300)
    b += poly([(0, 470), (60, 470), (90, 395), (230, 390), (262, 470), (420, 478), (440, 430), (520, 428), (545, 482), (1040, 480), (1075, 375), (1215, 370), (1240, 440), (1280, 445), (1280, 720), (0, 720)], "#6d2338")
    b += ridge(r, 505, 9, 90, "#43162c")
    b += glow(850, 300, 470, "#ffd9a8", .38)
    for x in (640, 840, 1040): b += rect(x - 7, 420, 14, 130, "#150a16")
    b += path("M640 540L840 440L1040 540", "none", 'stroke="#150a16" stroke-width="8"')
    b += rect(562, 88, 576, 346, "#150a16", 'rx="6"') + '<clipPath id="scr"><rect x="576" y="102" width="548" height="318"/></clipPath>'
    s = vgrad("film", (0, "#ffe9c9"), (1, "#ffc27a")) + rect(576, 102, 548, 318, "url(#film)") + circ(850, 285, 118, "url(#sun)")
    s += path("M560 345C650 300 720 330 800 340S980 300 1140 350V430H560Z", "#a8343a") + path("M560 385C700 350 840 372 930 366S1080 362 1140 380V430H560Z", "#4a1428")
    # rider on the screen
    s += g(path("M-46 0L-40 -30C-44 -42 -38 -50 -26 -50L22 -52L40 -76L48 -80L50 -74L62 -62L58 -55L46 -58L36 -36L38 0L31 0L27 -28L-22 -26L-34 -14L-38 0Z", "#1c0a18") + path("M-14 -48L-10 -84C-8 -94 8 -94 10 -84L14 -48Z", "#1c0a18") + circ(0, -98, 9, "#1c0a18") + path("M-20 -102Q0 -96 20 -102L10 -106L7 -117H-7L-10 -106Z", "#1c0a18") + path("M-46 -48Q-62 -40 -58 -14L-52 -16Q-52 -34 -42 -40Z", "#1c0a18"), 'transform="translate(850 372) scale(.92)"')
    b += g(s, 'clip-path="url(#scr)"') + rect(0, 535, W, 185, "#1d0d1b") + poly([(600, 535), (1100, 535), (1240, 600), (470, 600)], "#ffb877", 'opacity=".17"')
    car = "M-62 0C-64 -18 -58 -24 -44 -27L-30 -48C-27 -53 -22 -54 -16 -54H16C22 -54 27 -53 30 -48L44 -27C58 -24 64 -18 62 0Z"
    for y, sc, xs in ((598, .72, range(470, 1290, 116)), (668, 1.12, range(520, 1340, 182))):
        for x in xs:
            b += g(path(car, "#0c0610") + path("M-33 -28L-22 -47H22L33 -28Z", "#e8894a", 'opacity=".5"') + rect(-56, -19, 15, 7, RED, 'rx="3"') + rect(41, -19, 15, 7, RED, 'rx="3"') + rect(-50, -3, 16, 12, "#0c0610") + rect(34, -3, 16, 12, "#0c0610"), f'transform="translate({x} {y}) scale({sc})"')
    save("movies", b, "#0e0712")

# ── Shows: a house with an episode behind every window ───────────────────────
def shows():
    r = random.Random(11)
    b = vgrad("sky", (0, "#071226"), (1, "#1f4a72")) + rect(0, 0, W, H, "url(#sky)") + stars(r, 120, 420) + sun(985, 190, 165)
    x = -10
    while x < W:
        w = r.randint(50, 110); h = r.randint(190, 360); b += rect(x, H - h, w + 1, h, "#0f2a47")
        for _ in range(7): b += rect(x + r.randint(8, w - 14), H - h + r.randint(14, 170), 6, 9, "#f6c667", 'opacity=".45"')
        x += w
    # house
    b += rect(560, 176, 560, 560, "#0a1626") + rect(544, 160, 592, 22, "#060e1a")
    b += g(rect(-34, -92, 68, 58, "#060e1a") + poly([(-40, -92), (0, -122), (40, -92)], "#060e1a") + "".join(rect(t, -36, 6, 40, "#060e1a") for t in (-30, -3, 24)), 'transform="translate(650 160) scale(1.15)"')
    b += path("M1060 160V84M1036 98H1084M1044 114H1076", "none", 'stroke="#060e1a" stroke-width="6"')
    D = "#14101c"
    def person(x=60, s=1): return g(circ(0, -58, 13, D) + path("M-24 0C-24 -30 -18 -42 0 -42S24 -30 24 0Z", D), f'transform="translate({x} 98) scale({s})"')
    scenes = [
        ("#ffcf6b", person(44) + person(84, .92)),                                                                  # couple
        ("#7fd6c2", path("M22 98V60H98V98H88V76H32V98Z", D) + path("M48 60C44 46 50 40 56 40L58 32L64 38L70 32L72 40C78 46 78 54 76 60Z", D) + path("M76 58Q92 54 86 38", "none", f'stroke="{D}" stroke-width="5"')),  # Katze
        ("#ff8a5c", person(60) + path("M34 42H86L76 38L72 20H48L44 38Z", D)),                                        # detective
        ("#9db4ff", path("M36 98V52A24 24 0 0 1 84 52V98L76 90L68 98L60 90L52 98L44 90Z", "#f3f5ff") + circ(52, 54, 4, D) + circ(68, 54, 4, D)),  # ghost
        ("#ffd98a", path("M60 98V60", "none", f'stroke="{D}" stroke-width="5"') + path("M60 64C40 62 32 44 34 30C50 34 60 46 60 64C62 42 74 30 90 30C90 50 78 62 60 64Z", "#2f7d5b") + path("M46 98L42 76H78L74 98Z", RED)),  # Pflanze
        ("#c58bff", person(40, .9) + rect(70, 56, 36, 26, D) + rect(73, 59, 30, 20, "#d9f3ff") + rect(84, 82, 8, 16, D)),     # TV
        ("#8ee0ff", path("M50 98L56 66V40H52V34H72V40H68V66L84 98Z", "#eafcff") + path("M54 90L60 70H66L77 90Z", "#45c46b") + circ(64, 24, 4, "#eafcff") + circ(74, 14, 6, "#eafcff")),  # lab
        ("#ffb36b", path("M60 98V74M44 98H76", "none", f'stroke="{D}" stroke-width="5"') + path("M36 74L46 34H74L84 74Z", RED) + path("M10 98H32V60H10Z", D)),  # lamp
        ("#ff9fb0", path("M30 98V46L60 22L90 46V98Z", D, 'opacity=".18"') + person(60, 1.1) + path("M42 30L48 12L56 24L60 8L64 24L72 12L78 30Z", "#f5b62e")),  # crown
    ]
    i = 0
    for row in range(3):
        for c in range(4):
            x, y = 592 + c * 128, 208 + row * 138
            if (row, c) in ((0, 3), (1, 0), (2, 2)): b += rect(x, y, 112, 106, "#13263d")
            else:
                col, sc = scenes[i]; i += 1
                b += glow(x + 56, y + 53, 105, col, .28) + f'<clipPath id="w{i}"><rect width="120" height="98" /></clipPath>'
                b += g(rect(0, 0, 120, 114, col) + g(sc, f'clip-path="url(#w{i})"') + rect(0, 98, 120, 16, D), f'transform="translate({x} {y}) scale(.933)"')
            b += rect(x - 6, y + 104, 124, 8, "#1b3450")
    save("shows", b, "#060c16")

# ── Anime: a torii in front of the rising sun ──────────────────────────────────
def anime():
    r = random.Random(8)
    b = vgrad("sky", (0, "#2b1a5e"), (.45, "#a83279"), (.8, "#ff8f8a"), (1, "#ffd3a8")) + rect(0, 0, W, H, "url(#sky)") + stars(r, 60, 200) + sun(850, 250, 215)
    cloud = "M0 0H230A18 18 0 0 0 230 -36H190A22 22 0 0 0 150 -62H96A24 24 0 0 0 56 -36H0A18 18 0 0 0 0 0Z"
    for x, y, s, o in ((990, 210, 1.1, .85), (560, 265, .85, .7), (1080, 330, .8, .55), (420, 150, .7, .35)): b += path(cloud, "#ffe3dc", f'transform="translate({x} {y}) scale({s})" opacity="{o}"')
    b += path("M330 570C520 520 680 340 776 214Q800 200 850 202T924 214C1020 340 1180 520 1370 570V720H330Z", "#4b2a78")
    b += path("M776 214Q800 200 850 202T924 214L978 282L944 270L922 318L892 272L868 330L844 276L814 322L796 272L758 300L722 284Z", "#fff1ee")
    b += ridge(r, 545, 16, 60, "#371f5f") + ridge(r, 598, 10, 50, "#23123f")
    T = "#c4122a"; K = "#1a0b2b"
    b += g(rect(-150, -250, 26, 262, T) + rect(124, -250, 26, 262, T) + rect(-154, -14, 34, 26, K) + rect(120, -14, 34, 26, K) + rect(-182, -214, 364, 22, T) + rect(-13, -262, 26, 50, T)
           + path("M-226 -300Q0 -262 226 -300L216 -262Q0 -240 -216 -262Z", T) + path("M-236 -318Q0 -276 236 -318L226 -296Q0 -258 -226 -296Z", K), 'transform="translate(850 644) scale(.8)"')
    # figure with a waving scarf
    b += g(path("M-18 0L-20 -52L-28 -96Q-28 -116 -8 -118H8Q28 -116 28 -96L20 -52L22 0H6L1 -48L-4 0Z", K) + circ(0, -134, 17, K) + path("M-20 -130L-27 -146L-16 -144L-20 -162L-6 -152L0 -168L7 -152L21 -160L16 -144L27 -142L19 -128Z", K)
           + path("M-14 -120Q0 -110 15 -120L17 -110Q0 -102 -15 -110Z", RED) + path("M-12 -116C-48 -130 -66 -98 -112 -118C-90 -92 -60 -84 -12 -106Z", RED) + path("M30 -128L-36 -46", "none", f'stroke="{K}" stroke-width="6"'), 'transform="translate(850 644) scale(.86)"')
    b += path("M560 720C640 630 760 636 850 640S1060 634 1290 690V720Z", K)
    b += path("M1290 60C1190 70 1130 110 1040 96M1180 82C1160 120 1120 140 1090 146M1290 120C1240 130 1210 160 1180 190", "none", 'stroke="#2a1234" stroke-width="9" stroke-linecap="round"')
    for cx, cy, n in ((1060, 98, 9), (1110, 138, 9), (1150, 80, 10), (1200, 90, 10), (1195, 178, 9), (1240, 125, 10), (1265, 65, 10)):
        for _ in range(n): b += circ(cx + r.gauss(0, 24), cy + r.gauss(0, 17), r.uniform(7, 14), r.choice(["#ffc2d6", "#ff9dbd", "#ffe0ea"]))
    for _ in range(34):
        x, y = r.uniform(430, 1270), r.uniform(150, 620); b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="7" ry="3.6" fill="#ffc8da" transform="rotate({r.randint(0, 180)} {x:.0f} {y:.0f})" opacity=".9"/>'
    save("anime", b, "#140a22")

# ── Collections: shelves with a red film reel ───────────────────────────────────
def collections():
    r = random.Random(21)
    b = vgrad("wall", (0, "#2a1740"), (1, "#150b22")) + rect(0, 0, W, H, "url(#wall)") + glow(850, 260, 560, "#a04bd0", .35)
    cols = ["#f2b134", "#2f9c95", "#e8e0d0", "#d1495b", "#3d5a98", "#ef7d3b", "#6d4a9c", "#1f2a44", "#8fc0a9"]
    def spines(x, x1, base, hmin, hmax):
        o = ""
        while x < x1:
            w, h, c = r.randint(24, 46), r.randint(hmin, hmax), r.choice(cols); lt = r.choice(["#ffffff", "#14101c"])
            o += rect(x, base - h, w, h, c) + rect(x, base - h, 4, h, "#fff", 'opacity=".22"') + rect(x + w - 4, base - h, 4, h, "#000", 'opacity=".25"')
            k = r.randint(0, 3); cx = x + w / 2
            if k == 0: o += rect(x, base - h + 18, w, 9, lt, 'opacity=".75"') + rect(x, base - h + 32, w, 4, lt, 'opacity=".75"')
            elif k == 1: o += circ(cx, base - h + 30, w * .27, lt, 'opacity=".8"')
            elif k == 2: o += rect(cx - 4, base - h + 20, 8, h * .5, lt, 'opacity=".7"')
            else: o += poly([(cx, base - h + 18), (cx + w * .3, base - h + 40), (cx - w * .3, base - h + 40)], lt, 'opacity=".75"')
            o += rect(x + 7, base - 24, w - 14, 7, lt, 'opacity=".5"'); x += w + 2
        return o
    def board(y): return rect(380, y, 900, 20, "#8a5636") + rect(380, y, 900, 5, "#c98a58") + rect(380, y + 20, 900, 22, "#000", 'opacity=".32"')
    b += spines(470, 1275, 196, 130, 172) + board(196)
    b += spines(430, 655, 498, 190, 244) + spines(1068, 1275, 498, 190, 244)
    b += board(498) + spines(470, 1275, 735, 140, 172)
    cx, cy, R = 862, 342, 156
    b += circ(cx + 12, cy + 10, R, "#000", 'opacity=".4" filter="url(#soft)"') + circ(cx, cy, R, "url(#sun)") + circ(cx, cy, R - 9, "none", 'stroke="#ff7a70" stroke-width="3" opacity=".7"')
    for i in range(5):
        a = math.radians(-90 + i * 72); b += circ(cx + 88 * math.cos(a), cy + 88 * math.sin(a), 39, "#1d0f2c") + circ(cx + 88 * math.cos(a), cy + 88 * math.sin(a), 39, "none", 'stroke="#8f0610" stroke-width="5"')
    b += circ(cx, cy, 24, "#8f0610") + circ(cx, cy, 11, "#1d0f2c")
    save("collections", b, "#0d0716")

# ── Live TV: an old TV set on air ────────────────────────────────────
def livetv():
    b = vgrad("bg", (0, "#06343a"), (1, "#0d5a5a")) + rect(0, 0, W, H, "url(#bg)")
    for i in range(1, 9): b += circ(860, 96, 70 + i * 78, "none", f'stroke="#5fe0cf" stroke-width="5" opacity="{.42 - i * .042:.3f}"')
    b += path("M860 158L740 30M860 158L985 22", "none", 'stroke="#d8d2c0" stroke-width="8" stroke-linecap="round"') + circ(740, 30, 12, RED) + circ(985, 22, 12, RED) + path("M800 166A60 44 0 0 1 920 166Z", "#2a1a12")
    b += path("M640 560L612 690M1080 560L1108 690", "none", 'stroke="#2a1a12" stroke-width="20" stroke-linecap="round"')
    b += vgrad("wood", (0, "#c9763c"), (1, "#8a4522")) + rect(556, 160, 608, 412, "url(#wood)", 'rx="38"') + rect(570, 174, 580, 384, "#5e2c15", 'rx="28"')
    b += '<clipPath id="crt"><path d="M604 214Q602 200 620 198Q790 186 960 198Q978 200 978 214Q990 366 978 518Q977 532 960 534Q790 546 620 534Q603 532 604 518Q592 366 604 214Z"/></clipPath>'
    s = "".join(rect(590 + i * 57, 180, 58, 370, c) for i, c in enumerate(["#f1ede2", "#f3c93f", "#45c6c9", "#4fb857", "#c84fb0", "#e9743a", "#3a59c0"]))
    s += rect(590, 462, 400, 90, "#151a22") + "".join(rect(590 + i * 66, 462, 33, 24, "#f1ede2") for i in range(7))
    s += circ(791, 350, 124, "#151a22") + circ(791, 350, 112, "url(#sun)") + path("M758 296L846 350L758 404Z", "#fff")
    s += "".join(rect(590, y, 400, 2, "#000", 'opacity=".16"') for y in range(184, 550, 6)) + path("M600 190H780L690 545H590Z", "#fff", 'opacity=".08"')
    b += g(s, 'clip-path="url(#crt)"')
    for y, a in ((246, 35), (334, -50)): b += circ(1070, y, 33, "#2a1a12") + circ(1070, y, 26, "#e9dcc0") + rect(1067, y - 24, 6, 22, "#2a1a12", f'transform="rotate({a} 1070 {y})"')
    b += "".join(rect(1032, y, 76, 7, "#2a1a12", 'rx="3"') for y in range(402, 500, 16)) + circ(1070, 522, 8, RED)
    save("live-tv", b, "#041a1d")

# ── Books: a world rises from the pages ─────────────────────────────────
def books():
    r = random.Random(5)
    b = vgrad("bg", (0, "#14202e"), (.6, "#2f5560"), (1, "#c79a5b")) + rect(0, 0, W, H, "url(#bg)") + stars(r, 110, 360, "#ffe9b8") + sun(868, 220, 142) + glow(860, 560, 470, "#ffdf9a", .5)
    b += path("M560 520L660 380L700 420L790 290L850 380L890 340L985 440L1030 395L1160 520Z", "#3c6a70") + path("M790 290L828 347L806 340L788 358L768 334L752 346Z", "#fff4dc")
    b += path("M540 545C640 470 720 500 800 486S1010 470 1180 545Z", "#24474c")
    b += g(rect(-34, -70, 68, 80, "#142b31") + rect(-52, -96, 26, 106, "#142b31") + rect(26, -120, 26, 130, "#142b31") + poly([(-58, -96), (-39, -136), (-20, -96)], RED) + poly([(20, -120), (39, -166), (58, -120)], RED) + "".join(rect(x, -70 - 9, 11, 10, "#142b31") for x in (-26, -6, 14)) + rect(-44, -78, 9, 15, "#ffd77a") + rect(34, -100, 9, 15, "#ffd77a") + path("M-11 10V-18A11 11 0 0 1 11 -18V10Z", "#ffd77a"), 'transform="translate(905 484) scale(.95)"')
    for _ in range(36):
        x = r.choice([r.uniform(560, 790), r.uniform(1000, 1160)]); y = 556 - 26 * math.sin((x - 540) / 640 * math.pi) + r.uniform(-4, 8); h = r.uniform(38, 74)
        b += poly([(x, y - h), (x + h * .26, y), (x - h * .26, y)], r.choice(["#12312f", "#1b4640", "#0e2627"]))
    b += path("M860 610C780 552 620 540 470 582L452 690C620 650 780 660 860 712C940 660 1100 650 1268 690L1250 582C1100 540 940 552 860 610Z", "#5a1a1d")
    b += path("M860 596C780 536 630 524 486 566L470 668C630 632 780 642 860 694Z", "#fff3d9") + path("M860 596C940 536 1090 524 1234 566L1250 668C1090 632 940 642 860 694Z", "#f3dfb8") + path("M860 596V694", "none", 'stroke="#c9a873" stroke-width="5"')
    for i in range(4):
        y = 582 + i * 20
        b += path(f"M{512 - i*3} {y}C640 {y-32} 760 {y-26} 832 {y+20}", "none", 'stroke="#b99b6b" stroke-width="4" opacity=".7"') + path(f"M{1208 + i*3} {y}C1080 {y-32} 960 {y-26} 888 {y+20}", "none", 'stroke="#a88a58" stroke-width="4" opacity=".7"')
    for x, y, s in ((700, 200, 1), (745, 165, .7), (1040, 180, .9), (1090, 225, .65)): b += path("M-26 -8Q-10 -16 0 0Q10 -16 26 -8", "none", f'stroke="#fff1cf" stroke-width="5" stroke-linecap="round" transform="translate({x} {y}) scale({s})"')
    save("books", b, "#0b1218")

# ── Manga: ink, speed lines, a sword stroke ───────────────────────────
def manga():
    r = random.Random(14); K = "#111114"; P = "#f2eee6"
    b = rect(0, 0, W, H, K)
    def panel(i, pts, inner): return f'<clipPath id="p{i}">{poly(pts, "#000")}</clipPath>' + g(poly(pts, P) + inner, f'clip-path="url(#p{i})"') + poly(pts, "none", f'stroke="{K}" stroke-width="7"')
    cx, cy = 850, 300; lines = ""
    for i in range(150):
        a = i / 150 * math.tau + r.uniform(-.012, .012); w = r.uniform(.003, .013); q = r.uniform(205, 300)
        lines += poly([(cx + q * math.cos(a), cy + q * math.sin(a)), (cx + 1000 * math.cos(a - w), cy + 1000 * math.sin(a - w)), (cx + 1000 * math.cos(a + w), cy + 1000 * math.sin(a + w))], K)
    hero = (path("M-24 0L-62 196H-14L8 92L46 196H96L40 0Z", K) + path("M-46 -116Q-52 -140 -14 -146H18Q50 -140 46 -112L40 14H-34Z", K) + circ(2, -176, 30, K)
            + path("M-30 -166L-50 -184L-32 -188L-44 -212L-18 -204L-12 -230L6 -208L28 -228L28 -202L52 -204L36 -184L50 -170L30 -162Z", K)
            + path("M40 -130L104 -98L122 -112L134 -96L104 -66L32 -92Z", K) + path("M-40 -128L-6 -76L106 -84L108 -66L-14 -50L-58 -104Z", K)
            + path("M104 -100L124 -82L-150 168L-158 162Z", "#fff", f'stroke="{K}" stroke-width="5" transform="rotate(180 114 -90)"')
            + path("M-36 6H40V22H-38Z", RED) + path("M-34 10C-80 0 -98 34 -140 22C-112 54 -74 50 -32 24Z", RED) + path("M-10 -180L20 -176L-4 -170Z", "#fff"))
    b += panel(1, [(570, -20), (1120, -20), (1035, 590), (510, 590)], lines + circ(cx, cy, 200, RED) + g(hero, 'transform="translate(810 420) scale(1.02)"'))
    dots = "".join(circ(1040 + i * 15 + (j % 2) * 7.5, j * 13, max(.5, 6.2 - j * .24), K) for i in range(20) for j in range(25))
    eye = path("M1108 190Q1190 110 1300 168L1300 196Q1194 150 1122 206Z", K) + circ(1216, 196, 46, K) + circ(1216, 196, 30, RED) + circ(1216, 196, 13, K) + circ(1232, 176, 11, "#fff") + path("M1130 226Q1200 262 1300 240", "none", f'stroke="{K}" stroke-width="7"') + path("M1106 112L1300 70V100Z", K)
    b += panel(2, [(1142, -20), (1300, -20), (1300, 300), (1097, 300)], dots + rect(1080, 128, 230, 126, P, 'opacity=".92"') + eye)
    sl = "".join(rect(1030, 322 + i * 9 + r.uniform(-2, 2), 270, r.uniform(1, 5), K) for i in range(32))
    b += panel(3, [(1095, 318), (1300, 318), (1300, 590), (1057, 590)], sl + path("M1040 520L1300 372L1300 392L1050 540Z", "#fff", f'stroke="{K}" stroke-width="4"') + path("M1060 560L1300 420V426Z", RED))
    b += panel(4, [(505, 608), (1300, 608), (1300, 740), (492, 740)], "".join(path(f"M{x} 740Q{x+12} {690+r.randint(-22,10)} {x+r.randint(8,34)} {640+r.randint(-14,24)}Q{x+22} 690 {x+18} 740Z", K) for x in range(390, 1300, 15)))
    save("manga", b, "#0d0d10")

# ── Comics: cape, skyline, halftone dots ───────────────────────────────────
def comics():
    r = random.Random(2); K = "#101425"
    b = rect(0, 0, W, H, "#1b6fd1")
    for i in range(32):
        if i % 2: a, c = i / 32 * math.tau, math.tau / 32; b += poly([(850, 300), (850 + 1200 * math.cos(a), 300 + 1200 * math.sin(a)), (850 + 1200 * math.cos(a + c), 300 + 1200 * math.sin(a + c))], "#2f8bef")
    for i in range(70):
        for j in range(34):
            x, y = i * 19 + (j % 2) * 9.5, j * 17; d = math.hypot(x - 850, y - 300); s = (d - 330) / 90
            if s > .6: b += circ(x, y, min(s, 6.5), "#0d4aa0", 'opacity=".75"')
    star = [(850 + q * math.cos(i / 32 * math.tau), 300 + q * .94 * math.sin(i / 32 * math.tau)) for i in range(32) for q in [(330 + r.randint(-16, 26)) if i % 2 else 248]]
    b += poly([(x + 10, y + 12) for x, y in star], K) + poly(star, "#ffd22e", f'stroke="{K}" stroke-width="9" stroke-linejoin="round"') + circ(850, 300, 196, RED, f'stroke="{K}" stroke-width="8"')
    b += "".join(circ(x, y, 3 + (y - 300) / 46, "#a3060f") for i in range(24) for j in range(13) for x, y in [(660 + i * 17 + (j % 2) * 8.5, 300 + j * 15)] if math.hypot(x - 850, y - 300) < 184)
    x = 400
    while x < W:
        w, h = r.randint(58, 118), r.randint(90, 215)
        if 720 < x + w and x < 960: h = min(h, 120)
        b += rect(x, H - h - 40, w, h + 60, "#232b55", f'stroke="{K}" stroke-width="6"')
        for wy in range(H - h - 22, H, 26):
            for wx in range(int(x) + 13, int(x + w) - 15, 20):
                if r.random() < .55: b += rect(wx, wy, 9, 13, "#ffd22e")
        x += w
    b += rect(740, 508, 230, 230, "#171c38", f'stroke="{K}" stroke-width="6"') + rect(722, 494, 266, 24, "#2f3970", f'stroke="{K}" stroke-width="6"')
    hero = (path("M-34 -206C-60 -150 -74 -60 -196 -8C-150 -6 -134 6 -118 14C-96 2 -84 6 -66 18C-50 4 -34 4 -20 12L40 -60L36 -206Z", "#7a0410", f'stroke="{K}" stroke-width="6" stroke-linejoin="round"')
            + path("M-32 -98L-46 0H-10L2 -70L16 0H52L34 -98Z", K) + path("M-58 -196Q-30 -214 0 -212Q32 -214 60 -196L34 -92H-32Z", "#1a2c6b", f'stroke="{K}" stroke-width="6"')
            + path("M-56 -198L-88 -142L-52 -98L-36 -110L-60 -142L-36 -172Z", "#1a2c6b", f'stroke="{K}" stroke-width="5"') + path("M58 -198L90 -142L54 -98L38 -110L62 -142L38 -172Z", "#1a2c6b", f'stroke="{K}" stroke-width="5"')
            + rect(-34, -102, 69, 13, "#ffd22e") + circ(1, -238, 25, "#1a2c6b", f'stroke="{K}" stroke-width="5"') + path("M-20 -232Q1 -206 22 -232L16 -216Q1 -204 -14 -216Z", "#f0b58c") + path("M-16 -242L-3 -237L-15 -234ZM18 -242L5 -237L17 -234Z", "#fff") + path("M0 -184L8 -168L26 -166L13 -154L16 -136L0 -145L-16 -136L-13 -154L-26 -166L-8 -168Z", "#ffd22e"))
    b += g(hero, 'transform="translate(856 494) scale(1.06)"')
    save("comics", b, "#0a1024")

# ── Music: a record with a red label ─────────────────────────────────────
def music():
    r = random.Random(9); cx, cy = 850, 318
    b = vgrad("bg", (0, "#3b0f4f"), (1, "#c2366b")) + rect(0, 0, W, H, "url(#bg)")
    for i in range(60):
        h = 60 + 250 * abs(math.sin(i * .37) * math.cos(i * .13)) + r.uniform(0, 70)
        b += rect(i * 22 + 4, H - h, 15, h, "#ff8a5c", 'opacity=".55" rx="4"')
    b += glow(cx, cy, 480, "#ffb36b", .5) + circ(cx + 12, cy + 18, 268, "#000", 'opacity=".45" filter="url(#soft)"') + circ(cx, cy, 268, "#121016")
    for q in range(112, 262, 6): b += circ(cx, cy, q, "none", f'stroke="#fff" stroke-width="1.6" opacity="{.16 if q % 36 else .34}"')
    for a in (-38, 142): b += g(path("M0 0L266 -46A270 270 0 0 1 266 46Z", "#fff", 'opacity=".13"') + path("M0 0L268 -18A270 270 0 0 1 268 18Z", "#fff", 'opacity=".16"'), f'transform="translate({cx} {cy}) rotate({a})"')
    b += circ(cx, cy, 102, "url(#sun)") + circ(cx, cy, 84, "none", 'stroke="#ffd0b8" stroke-width="3" opacity=".7"') + rect(cx - 46, cy - 52, 92, 9, "#ffe3d3", 'rx="4"') + rect(cx - 30, cy - 36, 60, 6, "#ffe3d3", 'rx="3" opacity=".8"') + rect(cx - 38, cy + 36, 76, 6, "#ffe3d3", 'rx="3" opacity=".8"') + circ(cx, cy, 11, "#121016")
    b += path("M1180 92L1168 330L1008 462", "none", 'stroke="#000" stroke-width="18" opacity=".35" transform="translate(10 14)" stroke-linejoin="round"') + path("M1180 92L1168 330L1008 462", "none", 'stroke="#efe6dc" stroke-width="15" stroke-linejoin="round"')
    b += circ(1180, 92, 46, "#2a1434") + circ(1180, 92, 30, "#efe6dc") + circ(1180, 92, 10, "#2a1434") + rect(-34, -17, 68, 34, "#2a1434", 'rx="6" transform="translate(1000 469) rotate(-39.5)"') + rect(1164, 24, 32, 34, "#2a1434", 'rx="5"')
    save("music", b, "#17081f")

# ── Music videos: stage, microphone, crowd ──────────────────────────────────
def musicvideos():
    r = random.Random(33); K = "#0c0618"
    b = vgrad("bg", (0, "#140a3a"), (1, "#5a1fa8")) + rect(0, 0, W, H, "url(#bg)")
    for x, a, c in ((480, -30, "#43d9ff"), (640, -10, "#ff5fc4"), (1060, 14, "#43d9ff"), (1220, 34, "#ff5fc4"), (850, 24, "#ffe27a"), (850, -24, "#ffe27a")):
        t = math.tan(math.radians(a)) * 800
        i = f"bm{x}{a+50}"; b += vgrad(i, (0, c), (1, "#5a1fa8")) + poly([(x - 14, 34), (x + 14, 34), (x - t + 110, 760), (x - t - 110, 760)], f"url(#{i})", 'opacity=".42" style="mix-blend-mode:screen"')
    b += sun(850, 310, 200)
    b += rect(380, 14, 900, 10, K) + rect(380, 50, 900, 10, K) + path("M380 55" + "".join(f"L{380 + i * 30} {19 if i % 2 else 55}" for i in range(31)), "none", f'stroke="{K}" stroke-width="6"')
    for x in (480, 640, 850, 1060, 1220): b += rect(x - 20, 56, 40, 34, K, 'rx="6"') + circ(x, 92, 13, "#fff6d8") + glow(x, 92, 60, "#fff6d8", .7)
    # microphone
    b += path("M780 640L868 268", "none", f'stroke="{K}" stroke-width="15" stroke-linecap="round"')
    m = vgrad("mic", (0, "#f4f1ff"), (1, "#8d86ad")) + path("M-30 34L-17 196Q0 208 17 196L30 34Z", "#1b1230") + rect(-46, 18, 92, 24, "#d9d3ee", 'rx="8"') + path("M-50 20V-22A50 54 0 0 1 50 -22V20Z", "url(#mic)")
    m += '<clipPath id="mc"><path d="M-50 20V-22A50 54 0 0 1 50 -22V20Z"/></clipPath>' + g("".join(path(f"M{i*13-130} 30L{i*13-10} -90M{i*13-130} -90L{i*13-10} 30", "none", 'stroke="#4b426e" stroke-width="3"') for i in range(20)), 'clip-path="url(#mc)"') + rect(-50, -34, 100, 9, "#4b426e") + rect(-14, 74, 28, 12, RED, 'rx="5"')
    b += g(m, 'transform="translate(872 262) rotate(20) scale(1.08)"')
    for _ in range(70): x, y = r.uniform(430, 1270), r.uniform(100, 560); b += rect(x, y, 12, 6, r.choice(["#ffe27a", "#43d9ff", "#ff5fc4", "#fff"]), f'transform="rotate({r.randint(0, 180)} {x:.0f} {y:.0f})" opacity=".85"')
    hand = "M-13 90L-11 14C-20 4 -20 -6 -17 -14L-12 -44Q-7 -49 -4 -44L-5 -16L-2 -16L0 -18L4 -16L8 -44Q12 -49 16 -43L14 -10C16 2 12 10 9 16L13 90Z"
    for x, y, s, a in ((560, 600, 1.15, -10), (700, 625, .95, 8), (1000, 606, 1.1, -6), (1130, 585, 1.25, 11), (1235, 620, 1, -8), (455, 630, .9, 9)): b += path(hand, K, f'transform="translate({x} {y}) rotate({a}) scale({s})"')
    for x in range(390, 1300, 62): y = 676 + r.randint(-14, 12); b += circ(x, y, 27, K) + path(f"M{x-48} 740Q{x-44} {y+24} {x} {y+20}Q{x+44} {y+24} {x+48} 740Z", K)
    save("music-videos", b, "#0a0618")

# ── Playlists: a mixtape with loose tape ────────────────────────────────
def playlists():
    K = "#1d1410"; C = "#f4e6c8"
    b = vgrad("bg", (0, "#8a4a12"), (1, "#d98a1f")) + rect(0, 0, W, H, "url(#bg)")
    # retro stripes that curve through the picture
    for i, c in enumerate(["#5c2b12", "#a8401c", "#e0682a", "#f2a93b", "#f7d489"]):
        o = i * 34; b += path(f"M-40 {640 - o}H{420 - o * .2:.0f}C{760 - o} {640 - o} {700 - o} {150 - o} {1060 - o * .2:.0f} {150 - o}H1320", "none", f'stroke="{c}" stroke-width="34"')
    b += sun(858, 316, 238)
    # tape
    tape = "M742 470C700 600 800 640 850 590S800 500 760 560S900 690 1010 610S1120 560 1300 640"
    b += path(tape, "none", f'stroke="{K}" stroke-width="15" stroke-linecap="round"') + path(tape, "none", 'stroke="#7a4a2c" stroke-width="5" stroke-linecap="round"')
    t = rect(-252, -148, 520, 326, "#000", 'rx="26" opacity=".4" filter="url(#soft)"')
    t += rect(-260, -163, 520, 326, "#2b2f3a", 'rx="24"') + rect(-236, -163, 472, 5, "#565d6e", 'rx="2.5"')
    t += "".join(circ(x, y, 8, "#12141a") + rect(x - 5, y - 1.5, 10, 3, "#6d7485") for x in (-238, 238) for y in (-141, 141))
    t += rect(-222, -132, 444, 212, C, 'rx="12"') + rect(-222, 38, 444, 14, RED) + rect(-222, 52, 444, 14, "#e0682a") + path("M-222 66H222V68A12 12 0 0 1 210 80H-210A12 12 0 0 1 -222 68Z", "#f2a93b")
    # track list on the label
    for i, w in enumerate((250, 196)):
        y = -110 + i * 28
        t += poly([(-200, y - 8), (-186, y), (-200, y + 8)], RED) + rect(-174, y - 4, w, 8, K, 'rx="4" opacity=".75"') + rect(160, y - 4, 38, 8, K, 'rx="4" opacity=".4"')
    # window with spools
    t += rect(-150, -52, 300, 80, K, 'rx="40"') + rect(-56, -38, 112, 52, "#3a2a22", 'rx="6"') + path("M-56 -32A52 52 0 0 1 -56 8ZM56 -28A36 36 0 0 0 56 4Z", "#7a4a2c")
    for x, a in ((-104, 10), (104, 40)):
        t += circ(x, -12, 31, C) + circ(x, -12, 19, K) + "".join(rect(-3.5, -19, 7, 9, C, f'transform="translate({x} -12) rotate({a + k * 60})"') for k in range(6))
    t += path("M-168 163L-146 100H146L168 163Z", "#20232c") + "".join(circ(x, y, r, "#0d0e12") for x, y, r in ((-104, 138, 11), (104, 138, 11), (-52, 130, 7), (52, 130, 7)))
    t += path("M-236 -163H-70L-190 163H-260V-139A24 24 0 0 1 -236 -163Z", "#fff", 'opacity=".06"')
    b += g(t, 'transform="translate(862 322) rotate(-9) scale(.95)"')
    save("playlists", b, "#1a0d06")

for f in (movies, shows, anime, collections, livetv, books, manga, comics, music, musicvideos, playlists): f()
