"""Draw the Jogendra logo mark (no MSN artwork). Run: python src/make_logo.py [A|B|C]
Writes src/logo-concepts.png (all concepts side by side) and, for the chosen
concept, the files build.py copies: logo-shield-192.png, logo-icon.png,
logo-icon-512.png, logo.png (mark + wordmark)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SRC = Path(__file__).parent
NAVY = (10, 31, 68)
BLUE_D = (13, 77, 171)
BLUE = (31, 122, 255)
WHITE = (255, 255, 255)
S = 2048  # draw big, shrink for smooth edges
FONT_BOLD = "C:/Windows/Fonts/segoeuib.ttf"


def gradient(size, top, bottom):
    w, h = size
    g = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / (h - 1)
        g.putpixel((0, y), tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return g.resize((w, h))


def fill_shape(img, mask, top=BLUE, bottom=BLUE_D):
    img.paste(gradient(img.size, top, bottom), (0, 0), mask)


def concept_a():
    """House badge with an open window strung with invisible-grill cables."""
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    m = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(m)
    # house: roof peak + body with rounded bottom corners
    d.polygon([(S * .5, S * .05), (S * .96, S * .44), (S * .04, S * .44)], fill=255)
    d.rounded_rectangle([S * .12, S * .38, S * .88, S * .95], radius=S * .08, fill=255)
    fill_shape(img, m)
    d = ImageDraw.Draw(img)
    # window frame
    x0, y0, x1, y1 = S * .27, S * .45, S * .73, S * .84
    d.rounded_rectangle([x0, y0, x1, y1], radius=S * .035, outline=WHITE, width=int(S * .045))
    # cables
    for i in range(1, 6):
        x = x0 + (x1 - x0) * i / 6
        d.line([(x, y0 + S * .02), (x, y1 - S * .02)], fill=WHITE, width=int(S * .014))
    # sill
    d.rounded_rectangle([S * .22, S * .83, S * .78, S * .875], radius=S * .02, fill=WHITE)
    return img


def concept_b():
    """J monogram in a rounded square, with cable lines beside it."""
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    m = Image.new("L", (S, S), 0)
    ImageDraw.Draw(m).rounded_rectangle([S * .04, S * .04, S * .96, S * .96], radius=S * .22, fill=255)
    fill_shape(img, m, BLUE, NAVY)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT_BOLD, int(S * .78))
    d.text((S * .40, S * .52), "J", font=f, fill=WHITE, anchor="mm")
    cw = S * .03  # cables: thin bars with round ends
    for x in (.64, .73, .82):
        d.rounded_rectangle([S * x - cw / 2, S * .2, S * x + cw / 2, S * .74], radius=cw / 2, fill=WHITE)
    return img


def concept_c():
    """Round badge: arched balcony opening with cables, base rail."""
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    m = Image.new("L", (S, S), 0)
    ImageDraw.Draw(m).ellipse([S * .03, S * .03, S * .97, S * .97], fill=255)
    fill_shape(img, m, BLUE, NAVY)
    d = ImageDraw.Draw(img)
    w = int(S * .05)
    cx, r, top, base = S * .5, S * .25, S * .47, S * .75
    d.arc([cx - r, top - r, cx + r, top + r], 180, 360, fill=WHITE, width=w)
    d.line([(cx - r + w / 2, top), (cx - r + w / 2, base)], fill=WHITE, width=w)
    d.line([(cx + r - w / 2, top), (cx + r - w / 2, base)], fill=WHITE, width=w)
    for i in range(1, 5):
        x = cx - r + 2 * r * i / 5
        dy = (r ** 2 - (x - cx) ** 2) ** .5
        d.line([(x, top - dy + w), (x, base)], fill=WHITE, width=int(S * .016))
    d.rounded_rectangle([S * .2, base, S * .8, base + S * .05], radius=S * .02, fill=WHITE)
    return img


CONCEPTS = {"A": concept_a, "B": concept_b, "C": concept_c}


def small(img, px):
    return img.resize((px, px), Image.LANCZOS)


def wordmark(mark, height=148):
    """Mark + JOGENDRA / INVISIBLE GRILLS, like the old logo.png."""
    h = height * 4
    big = Image.new("RGBA", (h * 5, h), (255, 255, 255, 255))
    big.paste(mark.resize((h, h), Image.LANCZOS), (0, 0), mark.resize((h, h), Image.LANCZOS))
    d = ImageDraw.Draw(big)
    d.text((h * 1.12, h * .42), "JOGENDRA", font=ImageFont.truetype(FONT_BOLD, int(h * .46)), fill=BLUE_D, anchor="lm")
    d.text((h * 1.14, h * .8), "I N V I S I B L E   G R I L L S", font=ImageFont.truetype(FONT_BOLD, int(h * .17)), fill=NAVY, anchor="lm")
    bbox = big.getbbox()
    big = big.crop((0, 0, int(d.textlength("JOGENDRA", font=ImageFont.truetype(FONT_BOLD, int(h * .46))) + h * 1.2), h))
    return big.resize((big.width // 4, height), Image.LANCZOS).convert("RGB")


def main():
    pick = (sys.argv[1] if len(sys.argv) > 1 else "").upper()
    marks = {k: f() for k, f in CONCEPTS.items()}
    # side-by-side sheet: large, and small sizes as they appear on the site
    sheet = Image.new("RGB", (3 * 520, 700), WHITE)
    d = ImageDraw.Draw(sheet)
    lbl = ImageFont.truetype(FONT_BOLD, 40)
    for i, (k, m) in enumerate(marks.items()):
        x = i * 520 + 60
        sheet.paste(small(m, 400), (x, 40), small(m, 400))
        sheet.paste(small(m, 52), (x, 500), small(m, 52))
        sheet.paste(small(m, 32), (x + 70, 510), small(m, 32))
        d.text((x + 200, 640), k, font=lbl, fill=NAVY, anchor="mm")
    sheet.save(SRC / "logo-concepts.png")
    if pick in marks:
        m = marks[pick]
        small(m, 192).save(SRC / "logo-shield-192.png")
        small(m, 512).save(SRC / "logo-icon-512.png")
        small(m, 64).save(SRC / "logo-icon.png")
        wordmark(m).save(SRC / "logo.png")
        print("Applied concept", pick)


if __name__ == "__main__":
    main()
