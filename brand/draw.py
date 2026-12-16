"""Draws the Selani Dev developer icon (512) and Play header (4096x2304)."""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1]
NIGHT = (11, 16, 32); SURF = (28, 37, 64); GOLD = (233, 196, 106); MIST = (154, 166, 194)
F = '/usr/share/fonts/truetype/open-sans/OpenSans-%s.ttf'

def glow_bg(w, h, cx, cy, r, inner=SURF, outer=NIGHT):
    img = Image.new('RGB', (w, h), outer)
    g = Image.new('L', (w, h), 0)
    ImageDraw.Draw(g).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    g = g.filter(ImageFilter.GaussianBlur(r * 0.45))
    return Image.composite(Image.new('RGB', (w, h), inner), img, g)

def stars(img, n, seed, maxr, avoid=None):
    rnd = random.Random(seed); d = ImageDraw.Draw(img); w, h = img.size
    for _ in range(n):
        x, y = rnd.random() * w, rnd.random() * h
        if avoid and avoid(x, y): continue
        r = rnd.random() ** 3 * maxr + maxr * 0.15
        a = int(60 + rnd.random() * 120)
        c = tuple(int(NIGHT[i] + (MIST[i] - NIGHT[i]) * a / 255) for i in range(3))
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)

def ring_layer(size, a, b, width, tilt_deg, color, front_only=False):
    """An ellipse outline, rotated; optionally only its front (lower) half."""
    lay = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    c = size / 2
    ImageDraw.Draw(lay).ellipse([c - a, c - b, c + a, c + b], outline=color, width=width)
    if front_only:
        m = Image.new('L', (size, size), 0)
        ImageDraw.Draw(m).rectangle([0, c, size, size], fill=255)
        lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', (size, size), 0), m))
    return lay.rotate(tilt_deg, resample=Image.BICUBIC)

def mark(img, cx, cy, s):
    """Gold "S" circled by a tilted orbit with a small planet."""
    size = int(s * 1.6)
    a, b, tilt = s * 0.66, s * 0.19, 20
    w = max(2, int(s * 0.04))
    ox, oy = int(cx - size / 2), int(cy - size / 2)
    img.paste(ring_layer(size, a, b, w, tilt, GOLD + (255,)), (ox, oy), ring_layer(size, a, b, w, tilt, GOLD + (255,)))
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(F % 'Semibold', int(s * 0.95))
    d.text((cx, cy + s * 0.02), 'S', font=font, fill=GOLD, anchor='mm',
           stroke_width=int(s * 0.012), stroke_fill=NIGHT)
    # Front of the orbit over the letter, with a thin gap in the night colour.
    gap = ring_layer(size, a, b, int(w * 2.2), tilt, NIGHT + (255,), front_only=True)
    # Only where it crosses the letter, so no dark line shows on the sky.
    letter = Image.new('L', (size, size), 0)
    ImageDraw.Draw(letter).text((cx - ox, cy - oy + s * 0.02), 'S', font=font, fill=255, anchor='mm')
    letter = letter.filter(ImageFilter.MaxFilter(9))
    gap.putalpha(Image.composite(gap.getchannel('A'), Image.new('L', (size, size), 0), letter))
    img.paste(gap, (ox, oy), gap)
    front = ring_layer(size, a, b, w, tilt, GOLD + (255,), front_only=True)
    img.paste(front, (ox, oy), front)
    # Planet on the orbit (upper right, behind the letter's reach).
    t = math.radians(-35)
    x, y = a * math.cos(t), b * math.sin(t)
    r = math.radians(-tilt)
    px, py = cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)
    pr = s * 0.05
    d.ellipse([px - pr * 1.5, py - pr * 1.5, px + pr * 1.5, py + pr * 1.5], fill=NIGHT)
    d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(202, 212, 228))

# Icon, drawn at 4x and scaled down.
S = 2048
icon = glow_bg(S, S, S / 2, S / 2, S * 0.55)
stars(icon, 90, 3, 7, avoid=lambda x, y: math.hypot(x - S / 2, y - S / 2) < S * 0.42)
mark(icon, S / 2, S / 2, S * 0.62)
icon.resize((512, 512), Image.LANCZOS).save(f'{OUT}/selani-icon-512.png')

# Header 4096x2304: Play crops the sides on phones, so the content is centred.
W, H = 4096, 2304
head = glow_bg(W, H, W / 2, H * 0.47, H * 0.75)
stars(head, 900, 7, 6, avoid=lambda x, y: abs(x - W / 2) < 1150 and abs(y - H * 0.5) < 520)
mark(head, W / 2 - 980, H * 0.47, 560)
d = ImageDraw.Draw(head)
d.text((W / 2 - 560, H * 0.47 - 70), 'Selani Dev', font=ImageFont.truetype(F % 'Semibold', 300), fill=(238, 232, 218), anchor='lm')
d.text((W / 2 - 552, H * 0.47 + 170), 'Apps simples, feitos com cuidado', font=ImageFont.truetype(F % 'Regular', 120), fill=MIST, anchor='lm')
head.save(f'{OUT}/selani-header-4096x2304.jpg', quality=88, optimize=True)
print('ok')
