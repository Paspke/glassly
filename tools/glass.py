"""Glass renderer: puts glass layers of any shape on top of a picture.
Each layer refracts what is behind it (displacement along the curved edge), blurs and tints it,
and gets a light edge and a shadow. Chromium renders the masks from SVG shapes."""
import io
import numpy as np
from PIL import Image
from scipy import ndimage as nd

SS = 2  # supersampling


class Studio:
    """Keeps a browser open and turns SVG content into pictures (w×h, times SS)."""
    def __init__(self, w, h):
        from playwright.sync_api import sync_playwright
        self.w, self.h = w, h
        self.pw = sync_playwright().start(); self.b = self.pw.chromium.launch()
        self.p = self.b.new_page(viewport={"width": w, "height": h}, device_scale_factor=SS)
    def svg(self, inner, transparent=True):
        self.p.set_content(f'<body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" style="display:block">{inner}</svg>')
        return np.asarray(Image.open(io.BytesIO(self.p.screenshot(omit_background=transparent))).convert("RGBA")).astype(np.float32) / 255
    def mask(self, shape): return self.svg(f'<g fill="#fff" stroke="none">{shape}</g>')[..., 3]
    def close(self): self.b.close(); self.pw.stop()


def rgb(c): return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
def blur(a, s): return nd.gaussian_filter(a, (s, s, 0) if a.ndim == 3 else s, mode="nearest") if s > 0 else a


def glass(img, m, **kw):
    """Like _glass, but only computes the area around the shape."""
    r, c = np.where(m.max(1) > 0)[0], np.where(m.max(0) > 0)[0]; pad = 84 * SS
    w = np.s_[max(0, r[0] - pad):r[-1] + pad, max(0, c[0] - pad):c[-1] + pad]
    img = img.copy(); img[w] = _glass(img[w], m[w], **kw); return img


def _glass(img, m, tint=("#ffffff", "#ffffff"), a=.16, soft=6, bevel=26, bend=34, rim=1.0, shadow=.34, sat=1.25, light=(-.55, -.83), lift=.05):
    """img: HxWx3, m: mask. tint: colour top/bottom, a: opacity, soft: frosting, bevel: width of the curved edge, bend: refraction (px)."""
    bevel, bend, soft = bevel * SS, bend * SS, soft * SS
    H, W = m.shape
    o = 14 * SS; sh = blur(np.pad(m, ((o, 0), (0, 0)))[:m.shape[0]], 17 * SS)[..., None]                       # drop shadow
    out = img * (1 - shadow * sh * (1 - m[..., None]))
    d = nd.distance_transform_edt(m > .5); d = nd.gaussian_filter(d, 1.2 * SS)
    gy, gx = np.gradient(nd.gaussian_filter(np.minimum(d, bevel * 1.15), 3 * SS))
    n = np.hypot(gx, gy) + 1e-4; nx, ny = -gx / np.maximum(n, .25), -gy / np.maximum(n, .25)   # outward normal
    t = np.clip(d / bevel, 0, 1); k = (1 - t) ** 2.2                                   # curvature: strong at the edge, flat inside
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    back = blur(img, soft)
    px, py = xx - nx * k * bend * 1.6, yy - ny * k * bend * 1.6
    s = np.stack([nd.map_coordinates(back[..., c], [py + ny * k * (c - 1) * 2.2 * SS, px + nx * k * (c - 1) * 2.2 * SS], order=1, mode="nearest") for c in range(3)], -1)
    g = s.mean(-1, keepdims=True); s = np.clip(g + (s - g) * sat, 0, 1.2)
    ys = np.where(m.max(1) > .5)[0]; y0, y1 = (ys[0], ys[-1]) if len(ys) else (0, 1)
    v = np.clip((yy - y0) / max(1, y1 - y0), 0, 1)[..., None]
    col = rgb(tint[0]) * (1 - v) + rgb(tint[1]) * v
    s = s * (1 - a) + col * a + lift * (1 - v)
    L = nx * light[0] + ny * light[1]
    edge = np.exp(-d / (1.5 * SS)); halo = np.exp(-d / (9 * SS))
    spec = edge * (np.clip(L, 0, 1) ** 1.3 * 1.0 + np.clip(-L, 0, 1) ** 1.8 * .62 + .12) + halo * (np.clip(L, 0, 1) ** 2 * .3 + np.clip(-L, 0, 1) ** 3 * .2)
    s = s + (1 - np.clip(s, 0, 1)) * np.clip(spec * rim, 0, 1)[..., None]
    M = m[..., None]
    return np.clip(out * (1 - M) + np.clip(s, 0, 1) * M, 0, 1)


def over(img, rgba): a = rgba[..., 3:]; return img * (1 - a) + rgba[..., :3] * a
def image(img, size=None):
    im = Image.fromarray((np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)); h, w = img.shape[:2]
    return im.resize(size or (w // SS, h // SS), Image.LANCZOS)
