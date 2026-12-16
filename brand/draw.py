"""Draws the Selani Dev brand: developer icon (512) and Play header
(4096x2304, one per language), plus the YouTube channel banner (2048x1152, one per language)
and video watermark (150x150, round).

python3 brand/draw.py brand
"""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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

TAGLINES = {
    'pt': 'Apps simples, feitos com cuidado',
    'en': 'Simple apps, made with care',
    'es': 'Apps sencillas, hechas con cuidado',
}


def youtube_banner(tagline, k):
    """2048x1152. Mark and name sit in the area every device shows (1235x338,
    centred); TVs and desktops also show the starry sky around it."""
    W, H = 2048, 1152
    head = glow_bg(W, H, W / 2, H * 0.5, H * 0.75)
    stars(head, 220, 7, 3.5, avoid=lambda x, y: abs(x - W / 2) < 680 and abs(y - H / 2) < 200)
    s = 560 * k
    title_f = ImageFont.truetype(F % 'Semibold', round(300 * k))
    tag_f = ImageFont.truetype(F % 'Regular', round(120 * k))
    # Same layout as the Play header, scaled by k: mark, then the text.
    left = -980 * k - 0.66 * s * math.cos(math.radians(20)) - 0.1 * s
    right = -552 * k + max(title_f.getlength('Selani Dev'), tag_f.getlength(tagline))
    x0 = W / 2 - (left + right) / 2   # the Play header's W/2, recentred
    cy = H / 2
    mark(head, x0 - 980 * k, cy, s)
    d = ImageDraw.Draw(head)
    d.text((x0 - 560 * k, cy - 70 * k), 'Selani Dev', font=title_f, fill=(238, 232, 218), anchor='lm')
    d.text((x0 - 552 * k, cy + 170 * k), tagline, font=tag_f, fill=MIST, anchor='lm')
    return head, (x0 + left, x0 + right)


def watermark(icon, size=150):
    """The profile picture, round: transparent outside the circle."""
    big = icon.convert('RGBA').resize((size * 4, size * 4), Image.LANCZOS)
    m = Image.new('L', big.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, big.width - 1, big.height - 1], fill=255)
    big.putalpha(m)
    return big.resize((size, size), Image.LANCZOS)


if __name__ == '__main__':
    OUT = sys.argv[1]
    # Icon, drawn at 4x and scaled down.
    S = 2048
    icon = glow_bg(S, S, S / 2, S / 2, S * 0.55)
    stars(icon, 90, 3, 7, avoid=lambda x, y: math.hypot(x - S / 2, y - S / 2) < S * 0.42)
    mark(icon, S / 2, S / 2, S * 0.62)
    icon.resize((512, 512), Image.LANCZOS).save(f'{OUT}/selani-icon-512.png')

    # Header 4096x2304: Play crops the sides on phones, so the content is centred.
    # One per language (pt is the layout the others are centred against).
    W, H = 4096, 2304
    title_f = ImageFont.truetype(F % 'Semibold', 300)
    tag_f = ImageFont.truetype(F % 'Regular', 120)
    width = lambda t: max(title_f.getlength('Selani Dev'), tag_f.getlength(t))
    for lang, tagline in TAGLINES.items():
        dx = (width(TAGLINES['pt']) - width(tagline)) / 2
        head = glow_bg(W, H, W / 2, H * 0.47, H * 0.75)
        stars(head, 900, 7, 6, avoid=lambda x, y: abs(x - W / 2) < 1150 and abs(y - H * 0.5) < 520)
        mark(head, W / 2 - 980 + dx, H * 0.47, 560)
        d = ImageDraw.Draw(head)
        d.text((W / 2 - 560 + dx, H * 0.47 - 70), 'Selani Dev', font=title_f, fill=(238, 232, 218), anchor='lm')
        d.text((W / 2 - 552 + dx, H * 0.47 + 170), tagline, font=tag_f, fill=MIST, anchor='lm')
        head.save(f'{OUT}/selani-header-4096x2304-{lang}.jpg', quality=88, optimize=True)

    # YouTube: the same scale for every language, fitted to the widest.
    k = 1.0
    while True:
        spans = {lang: youtube_banner(t, k)[1] for lang, t in TAGLINES.items()}
        if all(r - l <= 1235 - 60 for l, r in spans.values()):
            break
        k -= 0.01
    for lang, t in TAGLINES.items():
        img, (l, r) = youtube_banner(t, k)
        assert (2048 - 1235) / 2 <= l and r <= (2048 + 1235) / 2, (lang, l, r)
        img.save(f'{OUT}/youtube-banner-2048x1152-{lang}.png', optimize=True)
    watermark(Image.open(f'{OUT}/selani-icon-512.png')).save(f'{OUT}/youtube-marca-dagua-150.png', optimize=True)
    print('ok', round(k, 2))
