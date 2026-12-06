import numpy as np
from PIL import Image, ImageDraw
def transparent(path, thresh=14):
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    mx = a.max(axis=2)
    alpha = np.clip((mx - thresh) / (255 - thresh), 0, 1)
    rgb = np.where(alpha[..., None] > 0.004, np.clip(a / np.maximum(mx[..., None], 1) * 255, 0, 255), 0)
    out = np.dstack([rgb, alpha * 255]).astype(np.uint8)
    im = Image.fromarray(out, "RGBA")
    bbox = Image.fromarray((alpha > 0.08).astype(np.uint8) * 255).getbbox()
    return im.crop(bbox)
logo = transparent("logo-original.png"); icon = transparent("icon-original.png")
print("logo", logo.size, "icon", icon.size)
def fit(im, h=None, w=None):
    if h: w = round(im.size[0] * h / im.size[1])
    else: h = round(im.size[1] * w / im.size[0])
    return im.resize((w, h), Image.LANCZOS)
img="/home/claude/goldtally/src/assets/img/"; st="/home/claude/goldtally/src/static/"
L = fit(logo, h=112); L.save(img+"logo.png", optimize=True); L.save(img+"logo.webp", quality=90, method=6)
I = fit(icon, w=256); I.save(img+"icon.png", optimize=True); I.save(img+"icon.webp", quality=90, method=6)
fit(logo, w=1200).save(img+"logo-large.png", optimize=True)
def tile(size, radius_ratio=0.22, pad=0.16):
    bg = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(bg)
    r = int(size * radius_ratio)
    d.rounded_rectangle([0, 0, size - 1, size - 1], r, fill=(15, 14, 12, 255)) if r else d.rectangle([0,0,size,size], fill=(15,14,12,255))
    inner = int(size * (1 - 2 * pad))
    ic = icon.copy(); ic.thumbnail((inner, inner), Image.LANCZOS)
    bg.alpha_composite(ic, ((size - ic.size[0]) // 2, (size - ic.size[1]) // 2))
    return bg
tile(32, .22, .1).save(st+"favicon-32.png"); tile(16, .2, .06).save(st+"favicon-16.png")
tile(48,.22,.1).save(st+"favicon.ico", sizes=[(16,16),(32,32),(48,48)])
tile(180, 0, .16).convert("RGB").save(st+"apple-touch-icon.png")
tile(512, 0, .18).convert("RGB").save(st+"icon-512.png"); tile(192, 0, .18).convert("RGB").save(st+"icon-192.png")
tile(512, 0, .18).convert("RGB").save(img+"logo-512.png")
import os
for f in ["logo.png","logo.webp","icon.png","icon.webp"]: print(f, os.path.getsize(img+f))
