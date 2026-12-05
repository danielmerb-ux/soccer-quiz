"""Regenerate the app icons in ../icons. Requires Pillow: pip install pillow"""
import os
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), '..', 'icons')


def icon(size, maskable=False, name=None):
    S = size * 4  # draw large, then shrink for smooth edges
    im = Image.new('RGB', (S, S), '#2f7fd6' if maskable else '#e6f2d9')
    d = ImageDraw.Draw(im)
    pad = int(S * (0.18 if maskable else 0.06))  # maskable icons need a safe zone
    x0, y0, x1, y1 = pad, pad + int(S * 0.08), S - pad, S - pad - int(S * 0.08)
    d.rounded_rectangle([x0, y0, x1, y1], radius=int(S * 0.04), fill='#4f9a3a',
                        outline='#d9f0c4', width=max(4, S // 90))
    cx, cy, lw = (x0 + x1) // 2, (y0 + y1) // 2, max(3, S // 110)
    d.line([cx, y0, cx, y1], fill='#d9f0c4', width=lw)
    cr = int((y1 - y0) * 0.16)
    d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], outline='#d9f0c4', width=lw)
    w, h = x1 - x0, y1 - y0

    def dot(fx, fy, col, rad=0.055):
        rr, x, y = int(S * rad), x0 + int(w * fx), y0 + int(h * fy)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col, outline='white', width=max(3, S // 140))

    for fx, fy in [(0.22, 0.25), (0.22, 0.75), (0.62, 0.5)]:
        dot(fx, fy, '#2f7fd6')  # blue team in a triangle
    for fx, fy in [(0.45, 0.36), (0.8, 0.7)]:
        dot(fx, fy, '#e0703f', 0.045)  # orange defenders
    bx, by, br = x0 + int(w * 0.62) + int(S * 0.075), y0 + int(h * 0.5) + int(S * 0.02), int(S * 0.028)
    d.ellipse([bx - br, by - br, bx + br, by + br], fill='white', outline='#222', width=max(2, S // 200))
    im.resize((size, size), Image.LANCZOS).save(os.path.join(OUT, name))


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    icon(192, name='icon-192.png')
    icon(512, name='icon-512.png')
    icon(512, True, 'maskable-512.png')
    icon(180, name='apple-touch-icon.png')
    icon(32, name='favicon-32.png')
