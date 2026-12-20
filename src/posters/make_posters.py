"""Draw the Jogendra ad posters from scratch (no MSN artwork).
Run: python src/posters/make_posters.py
Writes src/posters/poster-wide.jpg (1600x900) and poster-square.jpg (1254x1254),
which build.py turns into the site's poster images and the share (og) image.
Uses the new Jogendra logo mark (src/logo-icon-512.png) and real job photos."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
CFG = json.loads((ROOT / "site.config.json").read_text(encoding="utf-8"))

NAVY = (10, 31, 68)
NAVY_2 = (13, 46, 102)
BLUE = (31, 122, 255)
GOLD = (255, 196, 61)
WHITE = (255, 255, 255)
SOFT = (200, 216, 240)
GREEN = (37, 211, 102)

BOLD = "C:/Windows/Fonts/segoeuib.ttf"
SEMI = "C:/Windows/Fonts/seguisb.ttf"
REG = "C:/Windows/Fonts/segoeui.ttf"
BLACK = "C:/Windows/Fonts/seguibl.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype(BOLD, size)


PHONE = CFG["phone"].replace("+91", "").strip()
PRICE = CFG.get("price_from", "")
CITY = CFG.get("city", "Bangalore")
MARK = Image.open(ROOT / "src/logo-icon-512.png").convert("RGBA")


def vgradient(w, h, top, bottom):
    g = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        g.putpixel((0, y), tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return g.resize((w, h))


def photo(name, w, h, focus=(0.5, 0.5)):
    im = ImageOps.exif_transpose(Image.open(ROOT / "images" / f"{name}.jpg")).convert("RGB")
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=focus)


def tick(d, x, y, s, color=GOLD):
    d.line([(x, y + s * .55), (x + s * .38, y + s * .9), (x + s, y + s * .1)], fill=color, width=max(3, int(s * .16)), joint="curve")


def phone_icon(d, cx, cy, r, color):
    # handset glyph from Segoe UI Symbol, centred on (cx, cy)
    f = ImageFont.truetype("C:/Windows/Fonts/seguisym.ttf", int(r * 2.2))
    g = "\u2706"
    bx = f.getbbox(g)
    d.text((cx - (bx[0] + bx[2]) / 2, cy - (bx[1] + bx[3]) / 2), g, font=f, fill=color)


def brand(img, x, y, mark_size, name_size):
    m = MARK.resize((mark_size, mark_size), Image.LANCZOS)
    img.paste(m, (x, y), m)
    d = ImageDraw.Draw(img)
    f1, f2 = font(BLACK, name_size), font(SEMI, int(name_size * .42))
    tx = x + mark_size + int(mark_size * .22)
    top, bottom = f1.getbbox("JOGENDRA")[1], f1.getbbox("JOGENDRA")[3]
    name_h = bottom - top
    sub_h = f2.getbbox("I")[3] - f2.getbbox("I")[1]
    gap = int(name_size * .22)
    y0 = y + (mark_size - name_h - gap - sub_h) / 2
    d.text((tx, y0 - top), "JOGENDRA", font=f1, fill=WHITE)
    d.text((tx + 4, y0 + name_h + gap - f2.getbbox("I")[1]), "I N V I S I B L E   G R I L L S", font=f2, fill=SOFT)


def pill(d, box, fill, radius=None):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=radius or (y1 - y0) // 2, fill=fill)


def ticks_block(d, x, y, items, size, gap):
    f = font(SEMI, size)
    for i, t in enumerate(items):
        yy = y + i * gap
        tick(d, x, yy + size * .25, size * .8)
        d.text((x + size * 1.25, yy), t, font=f, fill=WHITE)


def call_button(d, box, label_size):
    x0, y0, x1, y1 = box
    pill(d, (x0, y0 + 8, x1, y1 + 8), (120, 12, 12))      # shadow
    pill(d, box, (229, 40, 40))
    h = y1 - y0
    phone_icon(d, x0 + h * .58, y0 + h / 2, h * .24, WHITE)
    f = font(BLACK, label_size)
    bx = f.getbbox(PHONE)
    tw = bx[2] - bx[0]
    left = x0 + h * .95
    d.text((left + (x1 - h * .3 - left - tw) / 2 - bx[0], y0 + (h - (bx[1] + bx[3])) / 2), PHONE, font=f, fill=WHITE)


TICKS = ["316 stainless steel cables", "Child & pet safe", "Free site visit & quote"]


def wide():
    W, H = 1600, 900
    img = vgradient(W, H, NAVY_2, NAVY).convert("RGBA")
    # real photo on the right, with a slanted edge
    ph = photo("invisible-grill-highrise-city-view", 820, H, (0.5, 0.45)).convert("RGBA")
    mask = Image.new("L", (820, H), 0)
    ImageDraw.Draw(mask).polygon([(170, 0), (820, 0), (820, H), (0, H)], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(1))
    img.paste(ph, (W - 820, 0), mask)
    d = ImageDraw.Draw(img)
    d.line([(W - 820 + 170, 0), (W - 820, H)], fill=GOLD, width=10)

    brand(img, 70, 60, 120, 76)
    d = ImageDraw.Draw(img)
    d.text((70, 250), "Child Safety First.", font=font(BLACK, 78), fill=WHITE)
    d.text((70, 345), "Keep Your View.", font=font(BLACK, 78), fill=GOLD)
    ticks_block(d, 74, 470, TICKS, 38, 62)
    if PRICE:
        f = font(BOLD, 34)
        label = f"From {PRICE} / sq ft"
        tw = d.textlength(label, font=f)
        pill(d, (70, 672, 70 + tw + 56, 726), (255, 255, 255, 30))
        d.rounded_rectangle((70, 672, 70 + tw + 56, 726), radius=27, outline=GOLD, width=3)
        d.text((98, 676), label, font=f, fill=GOLD)
    call_button(d, (70, 758, 640, 858), 58)
    # city tag on the photo
    f = font(BOLD, 34)
    tag = f"{CITY}, Karnataka"
    tw = d.textlength(tag, font=f)
    pill(d, (W - tw - 110, H - 96, W - 40, H - 40), (10, 31, 68, 220))
    d.ellipse((W - tw - 92, H - 80, W - tw - 68, H - 56), fill=GOLD)
    d.text((W - tw - 58, H - 92), tag, font=f, fill=WHITE)
    img.convert("RGB").save(HERE / "poster-wide.jpg", quality=90)


def square():
    S = 1254
    img = Image.new("RGBA", (S, S), NAVY)
    ph_h = 640
    img.paste(photo("hero-invisible-grill-skyline-view", S, ph_h, (0.5, 0.5)), (0, 0))
    # fade photo into navy
    fade = vgradient(S, 220, (0, 0, 0), (255, 255, 255)).convert("L")
    img.paste(vgradient(S, 220, NAVY, NAVY), (0, ph_h - 220), fade)
    img.paste(vgradient(S, S - ph_h, NAVY, (6, 20, 46)), (0, ph_h))
    d = ImageDraw.Draw(img)
    # brand chip on the photo
    pill(d, (40, 40, 600, 190), (10, 31, 68, 215), radius=36)
    brand(img, 62, 58, 114, 70)
    d = ImageDraw.Draw(img)

    f = font(BLACK, 84)
    for i, (t, c) in enumerate((("Child Safety First.", WHITE), ("Keep Your View.", GOLD))):
        tw = d.textlength(t, font=f)
        d.text(((S - tw) / 2, 560 + i * 104), t, font=f, fill=c)
    # ticks in one centred row of three
    f = font(SEMI, 34)
    items = ["316 stainless steel", "Child & pet safe", "Free site visit"]
    widths = [d.textlength(t, font=f) + 52 for t in items]
    gap = 46
    x = (S - sum(widths) - gap * 2) / 2
    for t, w in zip(items, widths):
        tick(d, x, 812, 30)
        d.text((x + 44, 800), t, font=f, fill=WHITE)
        x += w + gap
    if PRICE:
        f = font(BOLD, 40)
        label = f"From {PRICE} / sq ft  ·  {CITY}"
        tw = d.textlength(label, font=f)
        d.text(((S - tw) / 2, 885), label, font=f, fill=SOFT)
    call_button(d, ((S - 760) / 2, 990, (S + 760) / 2, 1110), 70)
    f = font(SEMI, 32)
    t = "Call or WhatsApp for a free quote"
    d.text(((S - d.textlength(t, font=f)) / 2, 1150), t, font=f, fill=SOFT)
    img.convert("RGB").save(HERE / "poster-square.jpg", quality=90)


if __name__ == "__main__":
    wide()
    square()
    print("Wrote poster-wide.jpg and poster-square.jpg")
