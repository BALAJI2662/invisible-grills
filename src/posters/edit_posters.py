"""Rebrand the two marketing posters: MSN -> Jogendra, phone -> site phone.
Run:  python src/posters/edit_posters.py   (writes poster-wide.jpg and poster-square.jpg)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).parent
F = "C:/Windows/Fonts/"
PHONE = "9032079547"
NAME = "Jogendra"


def fill_rows(im, box, sample_x):
    """Paint box with each row's colour taken from column sample_x (keeps vertical gradients)."""
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(im)
    for y in range(y0, y1):
        d.line((x0, y, x1, y), fill=im.getpixel((sample_x, y)))


def fill_interp(im, box, lx, rx, left_color=None):
    """Paint box blending each row from column lx to column rx (keeps both gradients)."""
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        a, b = left_color or im.getpixel((lx, y)), im.getpixel((rx, y))
        for x in range(x0, x1):
            t = (x - lx) / (rx - lx)
            im.putpixel((x, y), tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)))


def fill_cols(im, box, top_rows, bottom_rows):
    """Paint box blending each column from the background above to the background below.
    Dark pixels (letters, buildings) are skipped, and the patch is softened so no streaks show."""
    x0, y0, x1, y1 = box
    def bg(x, rows):
        px = [im.getpixel((x, y)) for y in rows]
        px = [c for c in px if sum(c) > 300 and c[0] >= c[2] - 6]
        return tuple(sorted(c[i] for c in px)[len(px) // 2] for i in range(3)) if px else None
    tops = [bg(x, top_rows) for x in range(x0, x1)]
    bots = [bg(x, bottom_rows) for x in range(x0, x1)]
    for arr in (tops, bots):
        last = next((c for c in arr if c), (254, 254, 253))
        for i, c in enumerate(arr):
            if c: last = c
            else: arr[i] = last
    ty, by = top_rows[-1], bottom_rows[0]
    for i, x in enumerate(range(x0, x1)):
        a, b = tops[i], bots[i]
        for y in range(y0, y1):
            k = (y - ty) / (by - ty)
            im.putpixel((x, y), tuple(int(a[j] + (b[j] - a[j]) * k) for j in range(3)))
    patch = im.crop(box).filter(ImageFilter.BoxBlur(6))
    im.paste(patch, box[:2])


def fit_font(path, text, max_w, max_h):
    size = max_h * 2
    while size > 8:
        f = ImageFont.truetype(path, size)
        l, t, r, b = f.getbbox(text)
        if r - l <= max_w and b - t <= max_h:
            return f
        size -= 1
    return ImageFont.truetype(path, 8)


def draw_center(im, box, text, font, fill, stroke=0, stroke_fill=None, shadow=None):
    x0, y0, x1, y1 = box
    l, t, r, b = font.getbbox(text, stroke_width=stroke)
    x = x0 + (x1 - x0 - (r - l)) / 2 - l
    y = y0 + (y1 - y0 - (b - t)) / 2 - t
    if shadow:
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).text((x + shadow[0], y + shadow[1]), text, font=font, fill=200, stroke_width=stroke, stroke_fill=200)
        sh = sh.filter(ImageFilter.GaussianBlur(shadow[2]))
        im.paste((0, 0, 0), (0, 0), sh)
    ImageDraw.Draw(im).text((x, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return x, y


def gradient_text(im, box, text, font, top, bottom, stroke, stroke_fill):
    """Chrome-style headline: silver outline, blue vertical gradient inside, soft shadow."""
    x0, y0, x1, y1 = box
    l, t, r, b = font.getbbox(text, stroke_width=stroke)
    x = x0 + (x1 - x0 - (r - l)) / 2 - l
    y = y0 + (y1 - y0 - (b - t)) / 2 - t
    sh = Image.new("L", im.size, 0)
    ImageDraw.Draw(sh).text((x + 4, y + 6), text, font=font, fill=220, stroke_width=stroke, stroke_fill=220)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(im).text((x, y), text, font=font, fill=stroke_fill, stroke_width=stroke, stroke_fill=stroke_fill)
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).text((x, y), text, font=font, fill=255)
    grad = Image.new("RGB", im.size)
    gd = ImageDraw.Draw(grad)
    ty, by = int(y + t), int(y + b)
    for yy in range(im.height):
        k = min(max((yy - ty) / max(by - ty, 1), 0), 1)
        gd.line((0, yy, im.width, yy), fill=tuple(int(top[i] + (bottom[i] - top[i]) * k) for i in range(3)))
    im.paste(grad, (0, 0), mask)
    # highlight line across the top third, like the original chrome letters
    hl = Image.new("L", im.size, 0)
    ImageDraw.Draw(hl).rectangle((0, ty, im.width, ty + (by - ty) * 0.35), fill=70)
    white = Image.new("RGB", im.size, (255, 255, 255))
    im.paste(white, (0, 0), Image.composite(hl, Image.new("L", im.size, 0), mask))


def wide():
    im = Image.open(HERE / "poster-wide-original.webp").convert("RGB")
    # 1. big "MSN" headline -> JOGENDRA (chrome blue)
    fill_interp(im, (368, 28, 1098, 200), 362, 1100)
    f = fit_font(F + "georgiaz.ttf", NAME.upper(), 700, 150)
    gradient_text(im, (370, 30, 1095, 198), NAME.upper(), f, (120, 185, 255), (10, 70, 220), 4, (235, 240, 250))
    # 2. yellow ribbon "MSN Invisible Grills"
    fill_rows(im, (572, 634, 1034, 692), 563)
    f = fit_font(F + "seguibli.ttf", f"{NAME} Invisible Grills", 455, 46)
    draw_center(im, (572, 634, 1034, 692), f"{NAME} Invisible Grills", f, (14, 24, 52))
    # 3. phone in the red pill
    fill_rows(im, (645, 762, 1108, 840), 638)
    f = fit_font(F + "seguibl.ttf", PHONE, 450, 66)
    draw_center(im, (645, 762, 1108, 840), PHONE, f, (255, 255, 255), shadow=(2, 3, 3))
    im.save(HERE / "poster-wide.jpg", quality=90, optimize=True)


def square():
    im = Image.open(HERE / "poster-square-original.webp").convert("RGB")
    # 1. logo word "MSN" -> JOGENDRA (navy, heavy sans)
    fill_cols(im, (204, 151, 492, 237), list(range(140, 149)), list(range(238, 242)))
    f = fit_font(F + "seguibl.ttf", NAME.upper(), 290, 66)
    draw_center(im, (203, 150, 496, 236), NAME.upper(), f, (13, 40, 104))
    # 2. headline typo "Childre" -> "Children"
    fill_rows(im, (40, 343, 560, 424), 566)
    f = fit_font(F + "seguibli.ttf", "Children Safety Grill", 505, 62)
    draw_center(im, (40, 343, 560, 424), "Children Safety Grill", f, (255, 232, 20))
    # 3. phone in the bottom navy bar
    fill_interp(im, (462, 1046, 918, 1124), 455, 925)
    f = fit_font(F + "seguibl.ttf", PHONE, 400, 58)
    draw_center(im, (470, 1048, 900, 1122), PHONE, f, (255, 255, 255))
    im.save(HERE / "poster-square.jpg", quality=90, optimize=True)


if __name__ == "__main__":
    wide()
    square()
    print("posters done")
