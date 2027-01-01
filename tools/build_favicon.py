"""Builds assets/favicon from the app icon.   Usage: python tools/build_favicon.py   (run build_logo.py first)"""
import base64, io, pathlib
from PIL import Image
root = pathlib.Path(__file__).resolve().parent.parent; out = root / "assets/favicon"; out.mkdir(parents=True, exist_ok=True)
icon, full = (Image.open(root / f"assets/logo/glassly-icon{n}.png") for n in ("", "-full"))
size = lambda im, s: im.resize((s, s), Image.LANCZOS)
def url(im): b = io.BytesIO(); im.save(b, "PNG", optimize=True); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
icon.save(out / "favicon.ico", sizes=[(s, s) for s in (16, 32, 48, 64)])
for s in (72, 114, 144, 180, 512): size(full, s).save(out / f"touchicon{s}.png", optimize=True)
(out / "glassly-favicon.js").write_text(f'''// Glassly favicon, for the "JavaScript Injector" plugin
(() => {{
  const icons = {{
    "icon": "{url(size(icon, 64))}",
    "apple-touch-icon": "{url(size(full, 180))}",
  }};
  document.querySelectorAll('link[rel~="icon"], link[rel="apple-touch-icon"]').forEach((l) => l.remove());
  for (const [rel, href] of Object.entries(icons)) {{
    const link = document.createElement("link");
    link.rel = rel;
    link.type = "image/png";
    link.href = href;
    document.head.append(link);
  }}
}})();
''')
