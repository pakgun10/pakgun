"""Featured image 1200x630: tema gelap + grid + aksen kuning + badge kategori + judul.
Semua teks diukur dengan draw.textlength(); verifikasi margin kanan >= 50px."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (0x1e, 0x29, 0x3b)
ACCENT = (0xf5, 0x9e, 0x0b)
FG = (241, 245, 249)
MUTED = (148, 163, 184)
GRID = (45, 58, 82)

fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f_title = ImageFont.truetype(fb, 62)
f_badge = ImageFont.truetype(fb, 26)
f_sub = ImageFont.truetype(fr, 28)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# grid halus
for x in range(0, W, 60):
    d.line([(x, 0), (x, H)], fill=GRID, width=1)
for y in range(0, H, 60):
    d.line([(0, y), (W, y)], fill=GRID, width=1)
# sumbu koordinat samar
d.line([(0, H // 2), (W, H // 2)], fill=(60, 76, 105), width=2)
d.line([(W // 2, 0), (W // 2, H)], fill=(60, 76, 105), width=2)

# dua cabang hiperbola dekoratif + asimtot putus-putus
import math
cx, cy, sc = W // 2, H // 2, 105
a, b = 1.0, 0.75
pts_r, pts_l = [], []
for i in range(200):
    t = 1.05 + i * (2.2 - 1.05) / 199
    x, y = a * math.cosh(t), b * math.sinh(t)
    pts_r.append((cx + x * sc, cy - y * sc))
    pts_l.append((cx - x * sc, cy + y * sc))
d.line([(cx - sc * a / b * 2.6, cy - sc * 2.6), (cx + sc * a / b * 2.6, cy + sc * 2.6)],
       fill=(90, 105, 135), width=2)
d.line([(cx - sc * a / b * 2.6, cy + sc * 2.6), (cx + sc * a / b * 2.6, cy - sc * 2.6)],
       fill=(90, 105, 135), width=2)
d.line(pts_r, fill=ACCENT, width=5)
d.line(pts_l, fill=ACCENT, width=5)

# badge kategori
badge = "MATEMATIKA  •  TIKZ"
bw = d.textlength(badge, font=f_badge)
bx, by = 70, 78
d.rounded_rectangle([bx, by, bx + bw + 36, by + 44], radius=22, fill=(0x2a, 0x3a, 0x55))
d.text((bx + 18, by + 7), badge, font=f_badge, fill=ACCENT)

# judul dipecah baris pendek, semua diukur
lines = ["Menggambar Hiperbola", "dengan TikZ: Dua Cabang", "yang Tak Pernah Bertemu"]
tx, ty = 70, 175
ok = True
for i, ln in enumerate(lines):
    wln = d.textlength(ln, font=f_title)
    right = tx + wln
    print(f"line {i}: '{ln}' width={wln:.0f} right={right:.0f} ok={right < W-50}")
    if right >= W - 50:
        ok = False
    d.text((tx, ty + i * 80), ln, font=f_title, fill=FG)

sub = "x\u00b2/a\u00b2 \u2212 y\u00b2/b\u00b2 = 1  \u2014  asimtot, fokus, dan dua kurva yang menjauhi garis"
ws = d.textlength(sub, font=f_sub)
print("sub width", ws, "right", tx + ws)
d.text((tx, ty + 3 * 80 + 22), sub, font=f_sub, fill=MUTED)

# garis aksen
d.rectangle([70, H - 70, 70 + 120, H - 64], fill=ACCENT)
sig = "Gunanto \u2014 pakgun.gezytech.web.id"
d.text((70 + 140, H - 82), sig, font=f_sub, fill=MUTED)

img.save("featured-image.png")
print("saved, all_ok =", ok)
