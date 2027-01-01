"""Builds theme/glassly.css, theme/glassly-no-covers.css and theme/extras/*.css from theme/src/*.css plus fonts, logo and covers.   Usage: python tools/build_theme.py
Needs: pillow"""
import base64, io, pathlib, re
from urllib.parse import quote
from PIL import Image

VERSION = "1.3.2"
root = pathlib.Path(__file__).resolve().parent.parent
b64 = lambda data: base64.b64encode(data).decode()
font = lambda name: f'url("data:font/woff2;base64,{b64((root / "theme/fonts" / name).read_bytes())}") format("woff2")'


def lens(edge=20, scale=34):
    """Refraction lens as a data: URL. Map: red = horizontal, green = vertical, 50 % = no displacement.
    There is no viewBox on purpose, so the edge has the same width whatever the size of the element."""
    stops = lambda c, a, b: "".join(f'<stop offset="{i/5}" stop-color="rgb({",".join(str(round(v)) if k == c else "0" for k in range(3))})"/>'
                                    for i in range(6) for v in [128 + (a - 128) * (1 - i / 5) ** 2 if a != 128 else 128 + (b - 128) * (i / 5) ** 2])
    grad = lambda n, c, a, b, d: f'<linearGradient id="{n}" {d}>{stops(c, a, b)}</linearGradient>'
    v = 'x2="0" y2="1"'
    chart = (f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%"><defs>{grad("l",0,255,128,"")}{grad("r",0,128,0,"")}{grad("t",1,255,128,v)}{grad("b",1,128,0,v)}</defs>'
             f'<rect width="100%" height="100%" fill="#800000"/><rect width="{edge}" height="100%" fill="url(#l)"/><svg x="100%" overflow="visible"><rect x="-{edge}" width="{edge}" height="100%" fill="url(#r)"/></svg>'
             f'<g style="mix-blend-mode:screen"><rect width="100%" height="100%" fill="#008000"/><rect width="100%" height="{edge}" fill="url(#t)"/><svg y="100%" overflow="visible"><rect y="-{edge}" width="100%" height="{edge}" fill="url(#b)"/></svg></g></svg>')
    filt = (f'<svg xmlns="http://www.w3.org/2000/svg"><filter id="g" x="0" y="0" width="1" height="1" color-interpolation-filters="sRGB"><feImage href="data:image/svg+xml,{quote(chart)}" preserveAspectRatio="none" result="m"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="m" scale="{scale}" xChannelSelector="R" yChannelSelector="G"/></filter></svg>')
    return "data:image/svg+xml," + quote(filt)


def logo(name):
    svg = (root / f"assets/logo/{name}.svg").read_text().strip()
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
    svg = re.sub(r"\s*\n\s*", "", svg).replace('"', "'")
    for a, b in (("%", "%25"), ("#", "%23"), ("<", "%3C"), (">", "%3E")): svg = svg.replace(a, b)
    return f'url("data:image/svg+xml,{svg}")', w / h


def logo_css():
    (dark, ratio), (light, _) = logo("glassly-logo"), logo("glassly-logo-light")
    button = ".MuiAppBar-root .MuiStack-root > .MuiButton-root:has(.MuiButton-startIcon > img)"
    return f'''/* ══ 21. LOGO ════════════════════════════════════════════════════════════
   Use your own: set --gls-logo and --gls-logo-ratio (width / height) after the theme */
:root {{
    --gls-logo-height: 2.1em;
    --gls-logo-ratio: {ratio:.4f};
    --gls-logo-auto: {dark};
    --gls-logo: var(--gls-logo-auto);
}}
/* Light theme: dark lettering */
:root[data-theme="light"] {{
    --gls-logo-auto: {light};
}}
/* Classic header (legacy layouts) */
.headerLeft .pageTitleWithDefaultLogo {{
    display: block;
    flex-shrink: 0;
    width: auto;
    height: var(--gls-logo-height);
    aspect-ratio: var(--gls-logo-ratio);
    background: var(--gls-logo) center / contain no-repeat !important;
}}
/* TV: Jellyfin clips the header at 55 px, which would cut off the bottom of the logo */
.layout-tv .skinHeader {{
    contain: layout style;
}}
/* Jellyfin 12 header */
{button} {{
    font-size: 0 !important;
}}
{button} .MuiButton-startIcon {{
    display: none;
}}
{button}::before {{
    content: "";
    height: var(--gls-logo-size);
    aspect-ratio: var(--gls-logo-ratio);
    background: var(--gls-logo) center / contain no-repeat;
}}
'''


LIB = ".card:is([data-type=CollectionFolder], [data-type=UserView])"
TYPES = "movies tvshows boxsets livetv books music musicvideos playlists".split()
ALL = LIB + ":is(" + ", ".join(f"[data-collectiontype={t}]" for t in TYPES) + ")"
by_type = lambda t: f"{LIB}[data-collectiontype={t}]"
by_name = lambda t, word, prefix: f"{by_type(t)}:is([data-path*={word} i], [data-prefix={prefix} i])"   # recognised by path or library name
COVERS = [("movies", [by_type("movies")]), ("shows", [by_type("tvshows")]), ("anime", [by_name("tvshows", "anime", "ANI"), by_name("movies", "anime", "ANI")]),
          ("collections", [by_type("boxsets")]), ("live-tv", [by_type("livetv")]), ("books", [by_type("books")]), ("manga", [by_name("books", "manga", "MAN")]),
          ("comics", [by_name("books", "comic", "COM")]), ("music", [by_type("music")]), ("music-videos", [by_type("musicvideos")]), ("playlists", [by_type("playlists")])]


def cover(name):
    buf = io.BytesIO(); Image.open(root / f"assets/covers/{name}.webp").convert("RGB").resize((960, 540), Image.LANCZOS).save(buf, "WEBP", quality=80, method=6)
    return "data:image/webp;base64," + b64(buf.getvalue())


def covers_css():
    css = f'''/* ══ 22. LIBRARY COVERS ══════════════════════════════════════════════════ */
{ALL} .cardScalable {{
    container-type: inline-size;
}}
{ALL} .cardImageContainer {{
    background-position: center !important;
    background-size: cover !important;
}}
{ALL} :is(.cardImageIcon, .blurhash-canvas, .cardText) {{
    display: none;
}}
/* Library name, bottom left */
{ALL} .cardImageContainer::after,
.layout-tv {ALL}::after {{
    content: attr(aria-label);
    position: absolute;
    left: 6cqw;
    bottom: 5.5cqw;
    max-width: 88cqw;
    overflow: hidden;
    color: #fff;
    font-family: var(--gls-font);
    font-size: 8.6cqw;
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.25;
    text-overflow: ellipsis;
    text-shadow: 0 2px 12px rgb(0 0 0 / 0.6);
    white-space: nowrap;
    pointer-events: none;
}}
/* TV layout: the card itself carries the name */
.layout-tv {ALL} {{
    position: relative;
    container-type: inline-size;
}}
.layout-tv {ALL}::after {{
    left: 9cqw;
    bottom: 9cqw;
    max-width: 82cqw;
    z-index: 1;
}}
/* Pictures. Use your own: --gls-cover-movies: url("…"); and so on */
'''
    for name, sel in COVERS:
        css += ",\n".join(s + " .cardImageContainer" for s in sel) + f' {{\n    background-image: var(--gls-cover-{name}, url("{cover(name)}")) !important;\n}}\n'
    return css


head = f'''/*!
 * Glassly {VERSION} – a glass theme for Jellyfin 12
 * MIT License. Built file, please edit theme/src instead.
 * Fonts: Figtree (SIL OFL 1.1), Material Icons Round (Apache 2.0)
 */
@font-face {{ font-family: "Figtree"; font-weight: 300 900; font-display: swap; src: {font("figtree.woff2")}; }}
@font-face {{ font-family: "Glassly Icons"; font-display: block; src: {font("icons.woff2")}; }}
'''
sources = "\n".join(p.read_text() for p in sorted((root / "theme/src").glob("*.css")))
body = sources.replace("@@LENS@@", lens())
css = head + body + "\n" + logo_css()


def rules(selector):
    """All declarations of a selector in theme/src, as {property: value}. Later ones win."""
    plain = re.sub(r"/\*.*?\*/", "", sources, flags=re.S)
    found = re.findall(r"(?:^|[,}])\s*" + re.escape(selector) + r"\s*(?:,[^{}]*)?\{([^{}]*)\}", plain, re.M)
    return dict(re.match(r"\s*([\w-]+)\s*:\s*(.*)", d, re.S).groups() for d in ";".join(found).split(";") if d.strip())


def colour_css(name, theme):
    """A dark colour world that no longer depends on the Jellyfin theme, as an extra for the Theme Switcher plugin.
    Where the user has Jellyfin's light theme, everything that only the light world changes goes back to its dark value."""
    line = lambda d: "\n".join(f"    {k}: {v};" for k, v in d.items())
    world = {**rules(":root"), **rules(f':root[data-theme="{theme}"]')}
    keys = rules(f':root[data-theme="{theme}"]').keys() | rules(':root[data-theme="dark"]').keys()
    dark = {k: world[k] for k in world if k in keys}
    back = {k: v for k, v in {**rules(":root"), **rules(":root[data-theme]")}.items() if k in rules(':root[data-theme="light"]') and k not in keys}
    back["--gls-logo-auto"] = logo("glassly-logo")[0]
    access = "\n".join(re.findall(r"^@media \(prefers-(?:reduced-transparency|contrast).*$", sources, re.M))
    return f"""/* Glassly {VERSION} extra: {name}. Built file. Load it after the theme. */
:root:root {{
{line(dark)}
    color-scheme: dark;
}}
:root[data-theme="light"] {{
{line(back)}
}}
{access}
"""


WORLDS = {"indigo": "dark", "ruby": "appletv", "deep-sea": "blueradiance", "neon-rain": "purplehaze", "amber": "wmc"}
files = {"glassly.css": css + "\n" + covers_css(), "glassly-no-covers.css": css,
         "extras/library-covers.css": f"/* Glassly {VERSION} extra: library covers, for glassly-no-covers.css. Built file. */\n" + covers_css(),
         "extras/no-refraction.css": f"/* Glassly {VERSION} extra: glass without refraction, for slow graphics hardware. Built file. */\n:root:root:root {{ --gls-lens: brightness(1); }}\n",
         **{f"extras/{name}.css": colour_css(name, theme) for name, theme in WORLDS.items()}}
(root / "theme/extras").mkdir(exist_ok=True)
for name, text in files.items():
    (root / "theme" / name).write_text(text); print(f"theme/{name}  {len(text.encode()) / 1024:.0f} KB")
