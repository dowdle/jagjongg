#!/usr/bin/env python3
"""Pictures for the two PDFs, at print size: the turtle, the logo, all tiles, all boards, the screens."""
import re, sys, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
IMG = HERE / 'img'
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / 'jagmahjongg/tools'))
import mkart
K = 8                                                    # print pixels for each pixel of the game


def cartoon(w, h, draw):
    big = Image.new('RGBA', (w * K * 2, h * K * 2))
    draw(ImageDraw.Draw(big), K * 2)
    return big.resize((w * K, h * K), Image.LANCZOS)


mkart.cartoon = cartoon
faces = list(mkart.originals().values())
W, H = faces[31].size                                    # the white dragon: a blue frame, as in the game
ImageDraw.Draw(faces[31]).rectangle((W * .14, H * .1, W * .86, H * .9), outline=(24, 64, 184, 255), width=W // 18)
ImageDraw.Draw(faces[31]).rectangle((W * .24, H * .18, W * .76, H * .82), outline=(24, 64, 184, 255), width=W // 40)


def tile(face, w=18, h=24, side=3, k=K, paper=(252, 249, 234)):
    """One tile with its thickness, k pixels for each pixel of the game."""
    im = Image.new('RGBA', ((w + side) * k, (h + side) * k))
    d = ImageDraw.Draw(im)
    r = 2 * k
    for i in range(side * k, 0, -1):
        c = (92, 112, 52) if i > side * k * 2 // 3 else (196, 172, 124)
        d.rounded_rectangle((i, i, w * k + i - 1, h * k + i - 1), r, fill=c, outline=tuple(v * 3 // 4 for v in c))
    d.rounded_rectangle((0, 0, w * k - 1, h * k - 1), r, fill=paper, outline=(120, 96, 60), width=max(1, k // 4))
    f = face.copy()
    f.thumbnail(((w - 3) * k, (h - 3) * k), Image.LANCZOS)
    im.alpha_composite(f, ((w * k - f.width) // 2, (h * k - f.height) // 2))
    return im


def turtle():
    im = Image.new('RGBA', (240 * K, 176 * K))
    p = mkart.turtle_parts()
    at = lambda n, x, y: im.alpha_composite(p[n], ((x - 56) * K, (y - 36) * K))
    for n, x, y in (('tail', 62, 115), ('hind', 92, 52), ('hind2', 92, 162), ('front', 172, 38), ('front2', 172, 160), ('head', 224, 94)):
        at(n, x, y)
    row = ((0, 0, 2, 6), (0, 2, 0, 8), (0, 4, 0, 8), (0, 6, 2, 6), (1, 1, 4, 4), (1, 3, 2, 6), (1, 5, 4, 4), (2, 2, 4, 4), (2, 4, 4, 4), (3, 3, 6, 2))
    rnd = random.Random(7)
    for z, y, x0, n in row:
        for i in range(n):
            x = 88 + (x0 + i * 2) * 9 - z * 3 - 56
            shade = Image.new('RGBA', im.size)
            box = ((x + 4) * K, (74 + y * 12 - z * 3 - 36 + 4) * K)
            ImageDraw.Draw(shade).rounded_rectangle((*box, box[0] + 20 * K, box[1] + 26 * K), 2 * K, fill=(0, 0, 0, 70))
            im.alpha_composite(shade)
            im.alpha_composite(tile(faces[rnd.randrange(42)]), (x * K, (74 + y * 12 - z * 3 - 36) * K))
    return im


def logo():
    k = 8
    w, h = 250 * k, 70 * k
    font = ImageFont.truetype('/usr/share/fonts/google-noto/NotoSerif-SemiCondensedBold.ttf', 50 * k)
    mask = Image.new('L', (w, h))
    ImageDraw.Draw(mask).text((w // 2, h // 2 - 6 * k), 'JagJongg', font=font, fill=255, anchor='mm')
    fat = Image.new('L', (w, h))
    ImageDraw.Draw(fat).text((w // 2, h // 2 - 6 * k), 'JagJongg', font=font, fill=255, anchor='mm', stroke_width=2 * k + 3, stroke_fill=255)
    out = Image.new('RGBA', (w, h))
    out.paste((0, 0, 0, 255), (4 * k, 4 * k), fat.crop((0, 0, w - 4 * k, h - 4 * k)))
    out.paste((120, 24, 16, 255), (0, 0), fat)
    top, bottom = mask.getbbox()[1], mask.getbbox()[3]
    grad = Image.new('RGBA', (w, h))
    d = ImageDraw.Draw(grad)
    for y in range(h):
        t = abs(max(0, min(1, (y - top) / (bottom - top))) - .45) / .55
        d.line((0, y, w, y), fill=(255, int(245 - 105 * t), int(150 - 140 * t), 255))
    out.paste(grad, (0, 0), mask)
    return out.crop(out.getbbox())


def boards():
    s = (ROOT / 'jagmahjongg/layouts.c').read_text()
    heads = re.findall(r'\{ "([^"]+)", (\d+), (\d+),', s)
    cells = [tuple(map(int, t)) for t in re.findall(r'\{\s*(\d+),\s*(\d+),\s*(\d+)\s*\}', s[s.index('layout_tiles['):])]
    out = []
    for name, first, count in heads:
        t = cells[int(first):int(first) + int(count)]
        assert len(t) == int(count), name
        px = [(9 * x - 3 * z, 12 * y - 3 * z, z) for x, y, z in t]
        x0, y0 = min(p[0] for p in px), min(p[1] for p in px)
        x1, y1 = max(p[0] for p in px) + 21, max(p[1] for p in px) + 27
        top = max(p[2] for p in px)
        g = ''.join(f'<path d="M{x+18} {y}l3 3v24h-18l-3 -3z" fill="#5d4c30"/><rect x="{x}" y="{y}" width="18" height="24" '
                    f'fill="hsl(44 {40+8*z}% {72+z*22/max(1,top):.0f}%)" stroke="#6b5737" stroke-width="1.4"/>' for x, y, z in px)
        out.append((name, int(count), f'<svg viewBox="{x0-1} {y0-1} {x1-x0+2} {y1-y0+2}">{g}</svg>'))
    return out


if __name__ == '__main__':
    IMG.mkdir(exist_ok=True)
    t = turtle(); t.save(IMG / 'turtle.png')
    grey = Image.new('RGBA', t.size, (0, 0, 0, 0)); grey.paste((110, 110, 110, 255), (0, 0), t.getchannel('A'))
    grey.resize((960, 704)).save(IMG / 'shadow.png')
    logo().save(IMG / 'logo.png')
    for i, f in enumerate(faces):
        paper = (255, 220, 226) if 34 <= i < 38 else (208, 230, 255) if i >= 38 else (252, 249, 234)      # as in the game
        tile(f, k=6, paper=paper).save(IMG / f'tile-{i:02}.png')
    for f in sorted((ROOT / 'media/screens').glob('*.png')):      # three times as large, sharp pixels
        Image.open(f).convert('RGB').resize((960, 720), Image.NEAREST).save(IMG / f'screen-{f.name}', optimize=True)
    print(len(boards()), 'boards')
