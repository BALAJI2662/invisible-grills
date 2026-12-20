"""Builds the website into the  website/  folder.

Run:  python build.py
Edit business details in site.config.json and page text in content.py, then run again.
"""
import json, os, re, shutil, subprocess, html
from datetime import date
from pathlib import Path

from content import SERVICES, HERO, TRUST, WHY, STEPS, FAQS, ABOUT, PHOTO_CAPTIONS, AREA_INFO

ROOT = Path(__file__).parent
OUT = ROOT / "website"
IMG_SRC = ROOT / "images"
CFG = json.loads((ROOT / "site.config.json").read_text(encoding="utf-8"))

e = lambda s: html.escape(str(s), quote=True)
digits = lambda s: re.sub(r"[^0-9]", "", s or "")
slugify = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

CITY = CFG["city"]
AREAS = CFG.get("areas", [])
PHONE_TEL = "+" + digits(CFG["phone"]) if CFG.get("phone") else ""
WA_NUM = digits(CFG.get("whatsapp") or CFG.get("phone"))
DOMAIN = CFG["domain"].rstrip("/")


PRICE = CFG.get("price_from", "")


def fill(s):
    price_line = f"Prices start from {PRICE} per sq ft. " if PRICE else ""
    team = (f"Jogendra Invisible Grills is a new company, but our installers are not new: the team has {CFG['years_experience']} years of hands-on experience and {CFG['installations_done']} installations behind it. " if CFG.get("years_experience") and CFG.get("installations_done") else "")
    return s.replace("{team_line}", team).replace("{city}", CITY).replace("{areas}", ", ".join(AREAS[:6])).replace("{price_line}", price_line)


def wa_link(text="Hi, I need a quote for invisible grills."):
    from urllib.parse import quote
    return f"https://wa.me/{WA_NUM}?text={quote(text)}"


# ------------------------------------------------------------------ icons
ICONS = {
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "wa": '<path d="M3 21l1.7-4.9A9 9 0 1 1 8 19.6z"/><path d="M9 9c0 3.3 2.7 6 6 6l1.2-1.3-2-1.1-.9.8a4.5 4.5 0 0 1-2.7-2.7l.8-.9-1.1-2z"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "child": '<circle cx="12" cy="5" r="2.5"/><path d="M12 8v7m0 0-3 6m3-6 3 6M7 11l5-2 5 2"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "ruler": '<path d="M21.3 8.7 8.7 21.3a1 1 0 0 1-1.4 0l-4.6-4.6a1 1 0 0 1 0-1.4L15.3 2.7a1 1 0 0 1 1.4 0l4.6 4.6a1 1 0 0 1 0 1.4z"/><path d="m7.5 10.5 2 2m1-5 2 2m1-5 2 2m-10 4 2 2"/>',
    "arrow": '<path d="M5 12h14m-6-6 6 6-6 6"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "play": '<path d="m6 3 14 9-14 9z"/>',
    "insta": '<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".5"/>',
    "fb": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
    "yt": '<path d="M22.5 6.4a2.8 2.8 0 0 0-2-2C18.9 4 12 4 12 4s-6.9 0-8.5.4a2.8 2.8 0 0 0-2 2A29 29 0 0 0 1 12a29 29 0 0 0 .5 5.6 2.8 2.8 0 0 0 2 2C5.1 20 12 20 12 20s6.9 0 8.5-.4a2.8 2.8 0 0 0 2-2A29 29 0 0 0 23 12a29 29 0 0 0-.5-5.6z"/><path d="m10 15 5-3-5-3z"/>',
}


def icon(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


LOGO_MARK = ('<svg viewBox="0 0 112 112" aria-hidden="true" fill="none" stroke-linecap="round">'
             '<path d="M28 88V44a28 28 0 0 1 56 0v44" stroke="#f0a81c" stroke-width="7"/>'
             '<path d="M40 88V34M49 88V27M56 88V24M63 88V27M72 88V34" stroke="#f0a81c" stroke-width="3.5"/>'
             '<path d="M20 88h72" stroke="#fff" stroke-width="7"/></svg>')

# ------------------------------------------------------------------ media
IMG = {}  # name -> (w, h) of the 1600 version


def build_images():
    from PIL import Image, ImageOps
    out = OUT / "img"
    out.mkdir(parents=True, exist_ok=True)
    for src in sorted(IMG_SRC.glob("*.jpg")):
        name = src.stem
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        for w in (800, 1600):
            dst = out / f"{name}-{w}.webp"
            r = min(1, w / im.width)
            size = (round(im.width * r), round(im.height * r))
            if not dst.exists():
                im.resize(size, Image.LANCZOS).save(dst, "WEBP", quality=78, method=6)
        r = min(1, 1600 / im.width)
        IMG[name] = (round(im.width * r), round(im.height * r))
    # marketing posters (made by src/posters/edit_posters.py)
    for name, widths in (("poster-wide", (800, 1600)), ("poster-square", (600, 1200))):
        src = ROOT / "src/posters" / f"{name}.jpg"
        im = Image.open(src).convert("RGB")
        for w in widths:
            dst = out / f"{name}-{w}.webp"
            if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
                r = min(1, w / im.width)
                im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
        IMG[name] = im.size
    # social share image 1200x630: the wide poster (name, phone, child safety) on brand navy
    og = out / "og-image.jpg"
    poster = ROOT / "src/posters/poster-wide.jpg"
    if not og.exists() or og.stat().st_mtime < poster.stat().st_mtime:
        im = Image.open(poster).convert("RGB")
        im = im.resize((round(im.width * 630 / im.height), 630), Image.LANCZOS)
        canvas = Image.new("RGB", (1200, 630), (6, 22, 70))
        canvas.paste(im, ((1200 - im.width) // 2, 0))
        canvas.save(og, "JPEG", quality=85)


VIDEOS = {
    "strength-test": "scale=960:-2",
    "explainer-technician": "scale=464:-2",
    "explainer-night-balcony": "scale=464:-2",
    "walkthrough-curved-balcony": "scale=464:-2",
    "walkthrough-open-view": "scale=960:-2",
    "walkthrough-pool-view": "scale=960:-2",
}


def build_videos():
    out = OUT / "video"
    out.mkdir(parents=True, exist_ok=True)
    for name, vf in VIDEOS.items():
        src = IMG_SRC / "videos" / f"{name}.mp4"
        mp4, poster = out / f"{name}.mp4", out / f"{name}.jpg"
        if not mp4.exists():
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", vf, "-c:v", "libx264", "-crf", "28",
                            "-preset", "slow", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(mp4)], check=True)
        if not poster.exists():
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2", "-i", str(src), "-vf", vf, "-frames:v", "1",
                            "-q:v", "4", str(poster)], check=True)


def img(name, alt, base, sizes="(max-width: 600px) 100vw, 50vw", lazy=True, cls=""):
    w, h = IMG[name]
    attrs = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{base}img/{name}-800.webp" srcset="{base}img/{name}-800.webp 800w, {base}img/{name}-1600.webp 1600w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" {attrs}>')


# ------------------------------------------------------------------ shared parts
def tracking_head():
    s = ""
    for key, meta in (("google_site_verification", "google-site-verification"), ("bing_site_verification", "msvalidate.01"),
                      ("facebook_domain_verification", "facebook-domain-verification")):
        if CFG.get(key): s += f'<meta name="{meta}" content="{e(CFG[key])}">\n'
    if CFG.get("gtm_id"):
        s += f"""<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{CFG['gtm_id']}');</script>\n"""
    elif CFG.get("google_ads_id"):
        gid = CFG["google_ads_id"]
        s += f"""<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{gid}');</script>\n"""
    if CFG.get("meta_pixel_id"):
        pid = CFG["meta_pixel_id"]
        s += f"""<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','{pid}');fbq('track','PageView');</script>\n"""
    return s


def tracking_body():
    if CFG.get("gtm_id"):
        return f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={CFG["gtm_id"]}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n'
    return ""


def business_schema():
    s = {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "@id": DOMAIN + "/#business",
        "name": CFG["business_name"],
        "description": f"Invisible grills for balconies, windows and duct areas in {CITY}.",
        "url": DOMAIN + "/",
        "image": DOMAIN + "/img/og-image.jpg",
        "logo": DOMAIN + "/img/logo-icon-512.png",
        "telephone": PHONE_TEL,
        "priceRange": f"From {PRICE} per sq ft" if PRICE else "₹₹",
        "address": {"@type": "PostalAddress", "addressLocality": CITY, "addressRegion": CFG.get("state", ""), "addressCountry": "IN"},
        "areaServed": [{"@type": "City", "name": CITY}] + [{"@type": "Place", "name": f"{a}, {CITY}"} for a in AREAS],
    }
    if CFG.get("email"): s["email"] = CFG["email"]
    if CFG.get("address"): s["address"]["streetAddress"] = CFG["address"]
    if CFG.get("hours_schema"): s["openingHours"] = CFG["hours_schema"]
    if CFG.get("map_link"): s["hasMap"] = CFG["map_link"]
    same = [v for v in CFG.get("social", {}).values() if v]
    if same: s["sameAs"] = same
    return s


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": fill(q), "acceptedAnswer": {"@type": "Answer", "text": fill(a)}} for q, a in faqs]}


def crumb_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(items)]}


def header(base, active):
    svc_links = "".join(f'<a href="{base}services/{s["slug"]}/">{e(s["nav"])}</a>' for s in SERVICES)
    cur = lambda k: ' aria-current="page"' if active == k else ""
    topbar = f"""<div class="topbar"><div class="wrap">
<span>{icon("pin")} Invisible grills across {e(CITY)}</span>
<span>{icon("clock")} {e(CFG.get("hours",""))} &nbsp;·&nbsp; <a href="tel:{PHONE_TEL}" data-loc="topbar">{icon("phone")} {e(CFG["phone"])}</a></span>
</div></div>"""
    return f"""{topbar}
<header class="header"><div class="wrap">
<a class="logo" href="{base}" aria-label="{e(CFG['business_name'])} home"><img class="logo-shield" src="{base}img/logo-shield-192.png" width="183" height="192" alt="" fetchpriority="high"><span class="logo-text"><b>JOGENDRA</b><small>Invisible Grills</small></span></a>
<nav class="nav" id="nav" aria-label="Main">
<a href="{base}"{cur('home')}>Home</a>
<div class="dd"><button type="button" aria-expanded="false" aria-haspopup="true">Services {icon("chev")}</button><div class="dd-menu">{svc_links}<a href="{base}services/"><b>View all services</b></a></div></div>
<a href="{base}projects/"{cur('projects')}>Projects</a>
<a href="{base}gallery/"{cur('gallery')}>Gallery</a>
<a href="{base}about/"{cur('about')}>About</a>
<a href="{base}contact/"{cur('contact')}>Contact</a>
</nav>
<div class="actions">
<a class="btn btn-call header-call" href="tel:{PHONE_TEL}" data-loc="header">{icon("phone")} <span>Call</span> <span class="num">{e(CFG['phone'])}</span></a>
<a class="icon-call" href="tel:{PHONE_TEL}" data-loc="header" aria-label="Call us">{icon("phone")}</a>
<button class="burger" type="button" aria-controls="nav" aria-expanded="false" aria-label="Open menu">{icon("menu")}</button>
</div>
</div></header>"""


def insta_handle():
    u = CFG.get("social", {}).get("instagram", "")
    return "@" + u.rstrip("/").rsplit("/", 1)[-1] if u else ""


def insta_li():
    u = CFG.get("social", {}).get("instagram", "")
    if not u: return ""
    return f'<li><a href="{e(u)}" target="_blank" rel="noopener" data-loc="footer" aria-label="Instagram {e(insta_handle())}">{icon("insta")} Instagram</a></li>'


def footer(base):
    soc = CFG.get("social", {})
    social = "".join(f'<a href="{e(soc[k])}" target="_blank" rel="noopener" aria-label="{lbl}">{icon(ic)}</a>'
                     for k, ic, lbl in (("instagram", "insta", "Instagram"), ("facebook", "fb", "Facebook"), ("youtube", "yt", "YouTube")) if soc.get(k))
    social = f'<div class="social">{social}</div>' if social else ""
    svc = "".join(f'<li><a href="{base}services/{s["slug"]}/">{e(s["nav"])}</a></li>' for s in SERVICES)
    areas = "".join(f'<li><a href="{base}invisible-grills-in-{slugify(a)}/">{e(a)}</a></li>' for a in AREAS[:8])
    email = f'<li><a href="mailto:{e(CFG["email"])}" data-loc="footer">{icon("mail")} {e(CFG["email"])}</a></li>' if CFG.get("email") else ""
    addr = f'<li>{icon("pin")} {e(CFG["address"])}</li>' if CFG.get("address") else f'<li>{icon("pin")} {e(CITY)}, {e(CFG.get("state",""))}</li>'
    return f"""<footer class="footer"><div class="wrap">
<div class="cols">
<div><a class="logo" href="{base}" aria-label="{e(CFG['business_name'])} home"><img class="logo-shield" src="{base}img/logo-shield-192.png" width="183" height="192" alt="" loading="lazy"><span class="logo-text"><b>JOGENDRA</b><small>Invisible Grills</small></span></a>
<p style="margin-top:16px">Invisible grills for balconies, windows and duct areas in {e(CITY)}. Safe for kids and pets, without losing your view.</p></div>
<div><h4>Company</h4><ul><li><a href="{base}about/">About Us</a></li><li><a href="{base}projects/">Projects</a></li><li><a href="{base}gallery/">Gallery</a></li><li><a href="{base}services/">All Services</a></li><li><a href="{base}contact/">Contact</a></li></ul></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Areas</h4><ul>{areas}</ul></div>
<div><h4>Contact</h4><ul class="f-contact">
<li><a href="tel:{PHONE_TEL}" data-loc="footer">{icon("phone")} {e(CFG['phone'])}</a></li>
<li><a href="{wa_link()}" target="_blank" rel="noopener" data-loc="footer">{icon("wa")} WhatsApp us</a></li>
{insta_li()}{email}{addr}
<li>{icon("clock")} {e(CFG.get('hours',''))}</li>
</ul></div>
</div>
<div class="footer-bottom">© <span data-year>{date.today().year}</span> {e(CFG['business_name'])}. All rights reserved. · <a href="{base}about/">About</a> · <a href="{base}contact/">Contact</a> · <a href="{base}privacy-policy/">Privacy Policy</a></div>
</div></footer>
<div class="float-stack">
<a class="fl fl-call" href="tel:{PHONE_TEL}" data-loc="float" aria-label="Call us">{icon("phone")}</a>
<a class="fl fl-wa" href="{wa_link()}" target="_blank" rel="noopener" data-loc="float" aria-label="Chat on WhatsApp">{icon("wa")}</a>
{f'<a class="fl fl-mail" href="mailto:{e(CFG["email"])}" data-loc="float" aria-label="Email us">{icon("mail")}</a>' if CFG.get("email") else ""}
</div>
<div class="mbar"><a class="m-call" href="tel:{PHONE_TEL}" data-loc="mobile_bar">{icon("phone")} Call Now</a><a class="m-wa" href="{wa_link()}" target="_blank" rel="noopener" data-loc="mobile_bar">{icon("wa")} WhatsApp</a></div>"""


def page(path, title, desc, body, active="", schemas=(), noindex=False, og_img="img/og-image.jpg"):
    depth = path.strip("/").count("/") + 1 if path.strip("/") else 0
    base = "../" * depth
    url = DOMAIN + path
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>\n' for s in [business_schema(), *schemas])
    site_js = json.dumps({"whatsapp": WA_NUM, "base": base, "formEndpoint": CFG.get("form_endpoint", "")})
    robots = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    doc = f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(CFG['business_name'])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/{og_img}">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e1726">
<link rel="icon" href="{base}img/logo-icon.png?v=2" type="image/png">
<link rel="apple-touch-icon" href="{base}img/logo-icon-512.png?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap"></noscript>
<link rel="stylesheet" href="{base}css/style.css">
{tracking_head()}{ld}</head>
<body>
{tracking_body()}<a class="skip" href="#main">Skip to content</a>
{header(base, active)}
<main id="main">
{body}
</main>
{footer(base)}
<script>window.SITE={site_js};</script>
<script src="{base}js/main.js" defer></script>
</body>
</html>
"""
    doc = doc.replace("__BASE__", base)
    dst = OUT / path.strip("/") / "index.html" if path.strip("/") else OUT / "index.html"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(doc, encoding="utf-8")
    return base


def base_for(path):
    return "../" * (path.strip("/").count("/") + 1) if path.strip("/") else ""


# ------------------------------------------------------------------ reusable sections
def quote_form(loc, compact=False):
    area_opts = "".join(f"<option>{e(a)}</option>" for a in AREAS) + '<option value="__other">Other area (type below)</option>'
    type_opts = "".join(f"<option>{e(s['nav'])}</option>" for s in SERVICES)
    extra = "" if compact else f"""<div><label for="type-{loc}">What do you want covered?</label><select id="type-{loc}" name="type">{type_opts}</select></div>
<div><label for="msg-{loc}">Details (optional)</label><textarea id="msg-{loc}" name="message" rows="3" placeholder="e.g. 2 balconies, 12th floor"></textarea></div>"""
    return f"""<form class="form" data-quote="{loc}" novalidate>
<div class="row2"><div><label for="name-{loc}">Your name</label><input id="name-{loc}" name="name" autocomplete="name" required></div>
<div><label for="phone-{loc}">Mobile number</label><input id="phone-{loc}" name="phone" type="tel" inputmode="numeric" autocomplete="tel" placeholder="10-digit number" required></div></div>
<div><label for="area-{loc}">Your area</label><select id="area-{loc}" name="area"><option value="">Select your area</option>{area_opts}</select>
<input class="area-other" id="area-other-{loc}" name="area_other" placeholder="Type your area, e.g. Banashankari" aria-label="Your area" hidden></div>
{extra}
<p class="form-error" role="alert"></p>
<button class="btn btn-call btn-block" type="submit">Get Free Quote {icon("arrow")}</button>
<p class="form-note">We reply quickly on WhatsApp. No spam. <a href="__BASE__privacy-policy/">Privacy policy</a></p>
</form>"""


def cta_band():
    return f"""<section class="section-sm"><div class="wrap"><div class="cta-band reveal">
<div><h2>Want a safe balcony this week?</h2><p>Call now for a free site visit in {e(CITY)}.</p></div>
<div class="btn-row"><a class="btn btn-call" href="tel:{PHONE_TEL}" data-loc="cta_band">{icon("phone")} Call {e(CFG['phone'])}</a>
<a class="btn btn-wa" href="{wa_link()}" target="_blank" rel="noopener" data-loc="cta_band">{icon("wa")} WhatsApp</a></div>
</div></div></section>"""


def services_grid(base, exclude=None, limit=None):
    cards = ""
    shown = 0
    for s in SERVICES:
        if s["slug"] == exclude: continue
        if limit and shown >= limit: break
        shown += 1
        cards += f"""<a class="card reveal" href="{base}services/{s['slug']}/">
<div class="card-img">{img(s['img'], s['alt'], base, "(max-width: 600px) 100vw, 33vw")}</div>
<div class="card-body"><h3>{e(s['name'])}</h3><p>{e(s['card'])}</p><span class="card-link">View details {icon("arrow")}</span></div></a>"""
    return f'<div class="grid-3">{cards}</div>'


def faq_block(faqs):
    return '<div class="faq">' + "".join(
        f'<details class="reveal"><summary>{e(fill(q))}</summary><p>{e(fill(a))}</p></details>' for q, a in faqs) + "</div>"


def areas_block(base):
    chips = "".join(f'<a href="{base}invisible-grills-in-{slugify(a)}/">{e(a)}</a>' for a in AREAS)
    return f"""<section class="section-sm"><div class="wrap center">
<span class="eyebrow">Areas we serve</span><h2>Invisible Grills Across {e(CITY)}</h2>
<p class="lead" style="margin-bottom:28px">Our team visits homes in these areas and nearby. Don't see yours? Call us.</p>
<div class="chips">{chips}</div></div></section>"""


def reviews_block():
    rv = CFG.get("reviews") or []
    if not rv: return ""
    cards = "".join(f"""<blockquote class="review reveal"><div class="stars">★★★★★</div><p>“{e(r.get('text',''))}”</p>
<footer>{e(r.get('name',''))}<small>{e(r.get('area',''))}</small></footer></blockquote>""" for r in rv)
    return f"""<section class="section bg-soft"><div class="wrap"><div class="head center"><span class="eyebrow">Reviews</span>
<h2>What Our Customers Say</h2></div><div class="grid-3">{cards}</div></div></section>"""


def specs_table():
    rows = "".join(f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in CFG.get("specs", []))
    if PRICE: rows += f"<tr><td>Starting price</td><td>From {e(PRICE)} per sq ft</td></tr>"
    if CFG.get("warranty"): rows += f"<tr><td>Warranty</td><td>{e(CFG['warranty'])}</td></tr>"
    return f'<table class="spec">{rows}</table>'


def page_head(base, title, sub, crumbs, bg):
    cr = ' <span>/</span> '.join(f'<a href="{base}{u.lstrip("/")}">{e(n)}</a>' if i < len(crumbs) - 1 else e(n)
                                 for i, (n, u) in enumerate(crumbs))
    return f"""<section class="page-head"><div class="bgimg">{img(bg, "", base, "100vw", lazy=False)}</div><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb">{cr}</nav>
<h1>{title}</h1><p>{sub}</p>
<div class="btn-row"><a class="btn btn-call" href="tel:{PHONE_TEL}" data-loc="page_head">{icon("phone")} Call Now</a>
<a class="btn btn-wa" href="{wa_link()}" target="_blank" rel="noopener" data-loc="page_head">{icon("wa")} WhatsApp Quote</a></div>
</div></section>"""


def video(name, label, tag="", portrait=False, autoplay=False):
    cls = "video-box video-portrait" if portrait else "video-box"
    if autoplay:
        v = f'<video data-autoplay data-name="{name}" muted loop playsinline preload="none" poster="{{b}}video/{name}.jpg" controls><source src="{{b}}video/{name}.mp4" type="video/mp4"></video>'
    else:
        v = f'<video data-name="{name}" controls playsinline preload="none" poster="{{b}}video/{name}.jpg"><source src="{{b}}video/{name}.mp4" type="video/mp4"></video>'
    t = f'<span class="video-tag">{e(tag)}</span>' if tag else ""
    return f'<div class="{cls}" aria-label="{e(label)}">{v}{t}</div>'


# ------------------------------------------------------------------ pages
def stats_band():
    items = [(CFG.get("installations_done"), "Installs by Our Team"), (CFG.get("years_experience"), "Years Team Experience"),
             (f"{len(AREAS)}+", "Areas Served"), ("24/7", "Always Available")]
    cells = "".join(f'<div class="sb-item"><b data-count="{e(v)}">{e(v)}</b><span>{e(l)}</span></div>' for v, l in items if v)
    return f'<section class="stats-band"><div class="wrap">{cells}</div></section>'


FEATURES = [("shield", "316 Stainless Steel", "Marine grade cables that do not rust, even near the sea or in rain."),
            ("eye", "Clear, Open View", "Thin cables you barely notice. Your balcony never feels like a cage."),
            ("child", "Child & Pet Safe", "Small cable gap and strong tension keep kids and pets in."),
            ("ruler", "Free Site Visit", "We measure, suggest the right spacing and give a clear price.")]


def features_cards():
    return "".join(f'<div class="feat reveal"><span class="ic">{icon(i)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in FEATURES)


def story_block(b, heading=True):
    paras = "".join(f"<p>{e(fill(p))}</p>" for p in ABOUT)
    yrs = CFG.get("years_experience")
    badge = f'<div class="exp-badge"><b>{e(yrs)}</b><span>Years Team Experience</span></div>' if yrs else ""
    return f"""<section class="section"><div class="wrap grid-2">
<div class="reveal story-img">{img("invisible-grill-curved-balcony-wide", "Curved balcony fully covered with invisible grill", b, "(max-width: 991px) 100vw, 50vw")}{badge}</div>
<div class="reveal"><span class="eyebrow">Our Story</span><h2>Safety Without <span class="hl">Compromise</span></h2>{paras}
<div class="btn-row"><a class="btn btn-call" href="tel:{PHONE_TEL}" data-loc="story">{icon("phone")} Call {e(CFG['phone'])}</a></div></div>
</div></section>"""


PROJECTS = [("invisible-grill-highrise-city-view", "High-Rise Balcony", "Apartment, high floor"),
            ("invisible-grill-curved-balcony-wide", "Curved Balcony", "Apartment, wide curved balcony"),
            ("invisible-grill-curved-balcony-sunset", "Corner Balcony", "Apartment, open city view"),
            ("invisible-grill-night-premium", "Premium Balcony", "Apartment with wooden ceiling"),
            ("invisible-grill-apartment-balcony", "Family Balcony", "Apartment, child-safe spacing"),
            ("invisible-grill-window-duct", "Window & Duct", "Apartment window and duct area"),
            ("invisible-grill-independent-house", "Independent House", "House balcony and sit-out"),
            ("invisible-grill-horizontal-cables", "Horizontal Grill", "Horizontal cable layout"),
            ("invisible-grill-with-cloth-hanger", "Balcony with Cloth Hanger", "Grill plus ceiling cloth hanger")]


def build_projects():
    path = "/projects/"; b = base_for(path)
    crumbs = [("Home", "/"), ("Projects", path)]
    cards = "".join(f"""<a class="card reveal" href="{b}img/{n}-1600.webp" data-lightbox><div class="card-img">{img(n, f"{t}: invisible grill project in {CITY}", b, "(max-width: 600px) 100vw, 33vw")}</div>
<div class="card-body"><span class="tag">{icon("pin")} {e(CITY)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div></a>""" for n, t, d in PROJECTS if n in IMG)
    body = f"""{page_head(b, "Our Projects", f"Invisible grill installations we have completed across {e(CITY)}.", crumbs, "invisible-grill-highrise-city-view")}
<section class="section bg-soft"><div class="wrap"><div class="head center"><span class="eyebrow">Completed work</span><h2>Recent Projects</h2>
<p class="lead">Real photos from homes we have secured. Tap a project to see the photo bigger.</p></div>
<div class="grid-3">{cards}</div></div></section>
{stats_band()}
{cta_band()}"""
    page(path, f"Invisible Grill Projects in {CITY} | {CFG['short_name']}",
         f"See completed invisible grill projects in {CITY}: high-rise balconies, curved balconies, windows, ducts and independent houses.",
         body, "projects", [crumb_schema(crumbs)])


def promo(b, loc, square_only=False):
    """Clickable poster: tap to call. Wide poster on desktop, square poster on phones."""
    alt = f"{CFG['business_name']}: child safety invisible grills for balcony in {CITY}. Call {CFG['phone']}"
    sq = (f'<img src="{b}img/poster-square-1200.webp" srcset="{b}img/poster-square-600.webp 600w, {b}img/poster-square-1200.webp 1200w" '
          f'sizes="(max-width: 991px) 100vw, 360px" width="1254" height="1254" alt="{e(alt)}" loading="lazy" decoding="async">')
    if square_only:
        return f'<a class="promo promo-sq" href="tel:{PHONE_TEL}" data-loc="{loc}">{sq}</a>'
    return (f'<a class="promo" href="tel:{PHONE_TEL}" data-loc="{loc}"><picture>'
            f'<source media="(max-width: 700px)" srcset="{b}img/poster-square-600.webp 600w, {b}img/poster-square-1200.webp 1200w" sizes="100vw" width="1254" height="1254">'
            f'<img src="{b}img/poster-wide-1600.webp" srcset="{b}img/poster-wide-800.webp 800w, {b}img/poster-wide-1600.webp 1600w" '
            f'sizes="(max-width: 1180px) 100vw, 1140px" width="1600" height="900" alt="{e(alt)}" loading="lazy" decoding="async"></picture></a>')


def build_home():
    b = ""
    ticks = "".join(f"<li>{icon('check')}<span>{e(t)}</span></li>" for t in HERO["ticks"])
    stats = ""
    st = [(CFG.get("years_experience"), "Years team experience"), (CFG.get("installations_done"), "Installs by our team"),
          (PRICE, "Per sq ft onwards")]
    st = [(v, l) for v, l in st if v]
    if st:
        stats = '<div class="stats">' + "".join(f'<div class="stat"><b>{e(v)}</b><span>{l}</span></div>' for v, l in st) + "</div>"
    trust = "".join(f'<div class="trust-item"><span class="ic">{icon(i)}</span><div>{e(t)}<small>{e(s)}</small></div></div>' for i, t, s in TRUST)
    why_rows = "".join(f'<tr><td>{e(a)}</td><td class="us">{e(u)}</td><td>{e(t)}</td></tr>' for a, u, t in WHY)
    steps = "".join(f'<div class="step reveal"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in STEPS)
    gal = ["invisible-grill-curved-balcony-sunset", "invisible-grill-night-premium", "invisible-grill-apartment-balcony",
           "invisible-grill-independent-house-closeup", "invisible-grill-cable-detail", "invisible-grill-curved-balcony-wide",
           "invisible-grill-horizontal-cables", "invisible-grill-highrise-city-view"]
    gallery = "".join(f'<a href="img/{g}-1600.webp" data-lightbox class="reveal">{img(g, PHOTO_CAPTIONS.get(g, "Invisible grill installation"), b, "(max-width: 600px) 50vw, 25vw")}</a>' for g in gal)

    body = f"""
<section class="hero">
<div class="hero-bg slider">{img("hero-invisible-grill-skyline-view", "Balcony with invisible grill and open city skyline view", b, "100vw", lazy=False, cls="slide on")}{"".join(img(n, PHOTO_CAPTIONS.get(n, ""), b, "100vw", cls="slide") for n in ("invisible-grill-curved-balcony-sunset", "invisible-grill-highrise-city-view", "invisible-grill-night-premium"))}</div>
<div class="wrap">
<div>
<span class="badge">{icon("shield")} Experienced team · {e(CFG.get("installations_done") or "")} installs in {e(CITY)}</span>
<h1>{HERO['h1']}</h1>
<p class="hero-sub">{e(HERO['sub'])}</p>
<ul class="ticks">{ticks}</ul>
<div class="btn-row"><a class="btn btn-call" href="tel:{PHONE_TEL}" data-loc="hero">{icon("phone")} Call Now</a>
<a class="btn btn-wa" href="{wa_link()}" target="_blank" rel="noopener" data-loc="hero">{icon("wa")} WhatsApp Quote</a></div>
{stats}
</div>
<div class="quote-card hero-form"><h2>Get a Free Quote</h2><p>Tell us where you are. We'll call you back.</p>{quote_form("hero", compact=True)}</div>
</div>
</section>

<section class="section about-intro"><div class="wrap grid-2">
<div class="reveal"><span class="eyebrow">About {e(CFG['short_name'])}</span><h2>Keep Your Family Safe <span class="hl">Without Losing the View</span></h2>
<p>{e(fill(ABOUT[0]))}</p>
<div class="btn-row"><a class="btn btn-outline" href="about/">Learn More About Us {icon("arrow")}</a></div></div>
<div class="feat-grid">{features_cards()}</div>
</div></section>
{stats_band()}

<section class="section bg-soft"><div class="wrap">
<div class="head center"><span class="eyebrow">Our Services</span><h2>Invisible Grills for Every Opening</h2>
<p class="lead">Balconies, windows, duct areas and full houses. Every grill is made to measure for your space.</p></div>
{services_grid(b)}
</div></section>

<section class="section-sm promo-band"><div class="wrap">{promo(b, "poster-home")}</div></section>

<section class="section bg-dark"><div class="wrap grid-2">
<div class="reveal video-box">{img("invisible-grill-cable-detail", "Close-up of tensioned stainless steel invisible grill cables", b, "(max-width: 991px) 100vw, 50vw")}<span class="video-tag">Built strong</span><span class="float-badge">{icon("shield")} Premium 316 Grade</span></div>
<div class="reveal"><span class="eyebrow">Strength you can trust</span>
<h2>Thin Enough to Disappear.<br><span class="hl">Strong Enough to Trust.</span></h2>
<p>People ask us: “Will such thin cables really hold?” Yes. Each stainless steel cable is fixed in strong aluminium tracks and pulled tight, so the grill stays firm when children lean or push on it.</p>
<ul class="ticks">{"".join(f"<li>{icon('check')}<span>{t}</span></li>" for t in ["316 grade stainless steel cables", "Each cable tensioned by hand", "Fixed in strong aluminium tracks"])}</ul>
<div class="btn-row"><a class="btn btn-call" href="tel:{PHONE_TEL}" data-loc="strength">{icon("phone")} Call for Free Visit</a></div>
</div>
</div></section>

<section class="section"><div class="wrap">
<div class="head center"><span class="eyebrow">Why Invisible Grills</span><h2>Invisible Grills vs Old Iron Grills</h2>
<p class="lead">Same safety, without the cage. Here's why families in {e(CITY)} are switching.</p></div>
<div class="table-scroll reveal"><table class="compare"><thead><tr><th></th><th class="us">Invisible Grills</th><th>Iron Grills</th></tr></thead><tbody>{why_rows}</tbody></table></div>
</div></section>

{story_block(b)}

<section class="section bg-soft"><div class="wrap">
<div class="head center"><span class="eyebrow">How it works</span><h2>From Call to Safe Balcony in 4 Steps</h2></div>
<div class="steps">{steps}</div>
<div class="center" style="margin-top:36px"><a class="btn btn-call" href="tel:{PHONE_TEL}" data-loc="steps">{icon("phone")} Start with a Call</a></div>
</div></section>

<section class="section"><div class="wrap">
<div class="head center"><span class="eyebrow">Our Work</span><h2>Recent Installations</h2>
<p class="lead">Real photos from homes we have secured. Tap any photo to see it bigger.</p></div>
<div class="gallery">{gallery}</div>
<div class="center" style="margin-top:32px"><a class="btn btn-outline" href="gallery/">See full gallery {icon("arrow")}</a></div>
</div></section>

<section class="section bg-soft"><div class="wrap grid-2">
<div class="reveal"><span class="eyebrow">Quick quote on WhatsApp</span><h2>Send Us a Photo of Your Balcony</h2>
<p>Not sure what will work for your balcony, window or duct? Take a photo and send it on WhatsApp. We'll tell you the best option and a rough idea of the cost.</p>
<p>Then we visit as early as possible to measure and give you the exact price.</p>
<div class="btn-row"><a class="btn btn-wa" href="{wa_link('Hi, I want to send a photo of my balcony for a quote.')}" target="_blank" rel="noopener" data-loc="photo_quote">{icon("wa")} Send Balcony Photo</a>
<a class="btn btn-call" href="tel:{PHONE_TEL}" data-loc="photo_quote">{icon("phone")} Call Now</a></div></div>
<div class="reveal video-box">{img("invisible-grill-night-premium", "Premium balcony with invisible grill and wooden ceiling at night", b, "(max-width: 991px) 100vw, 50vw")}</div>
</div></section>

{reviews_block()}

<section class="section"><div class="wrap">
<div class="head center"><span class="eyebrow">FAQ</span><h2>Common Questions</h2></div>
{faq_block(FAQS)}
</div></section>

{areas_block(b)}

<section class="section bg-soft" id="quote"><div class="wrap">
<div class="head center"><span class="eyebrow">Free Quote</span><h2>Get Your Free Site Visit</h2>
<p class="lead">Share your details. We'll call you back and fix a time to visit.</p></div>
<div class="contact-grid">
<div class="panel reveal">{quote_form("home")}</div>
{contact_card()}
</div></div></section>
"""
    page("/", f"Invisible Grills in {CITY} | Balcony & Window Safety | {CFG['short_name']}",
         f"Invisible grills for balconies and windows in {CITY}. Child and pet safe, 316 stainless steel, no blocked view. Free site visit. Call {CFG['phone']}.",
         body, "home", [faq_schema(FAQS)])


def contact_card():
    email = f'<li><span class="ic">{icon("mail")}</span><div><b>Email</b><a href="mailto:{e(CFG["email"])}" data-loc="contact_card">{e(CFG["email"])}</a></div></li>' if CFG.get("email") else ""
    addr = f'<li><span class="ic">{icon("pin")}</span><div><b>Address</b>{e(CFG["address"])}</div></li>' if CFG.get("address") else ""
    iu = CFG.get("social", {}).get("instagram", "")
    insta_card = f'<li><span class="ic">{icon("insta")}</span><div><b>Instagram</b><a href="{e(iu)}" target="_blank" rel="noopener">{e(insta_handle())}</a></div></li>' if iu else ""
    return f"""<div class="panel panel-dark reveal"><h3>Talk to us directly</h3><p>Fastest way to get a quote: call or send a balcony photo on WhatsApp.</p>
<ul class="c-list">
<li><span class="ic">{icon("phone")}</span><div><b>Call</b><a href="tel:{PHONE_TEL}" data-loc="contact_card">{e(CFG['phone'])}</a></div></li>
<li><span class="ic">{icon("wa")}</span><div><b>WhatsApp</b><a href="{wa_link()}" target="_blank" rel="noopener" data-loc="contact_card">{e(CFG.get('whatsapp') or CFG['phone'])}</a></div></li>
{email}{insta_card}{addr}
<li><span class="ic">{icon("clock")}</span><div><b>Working hours</b>{e(CFG.get('hours',''))}</div></li>
<li><span class="ic">{icon("pin")}</span><div><b>Service areas</b>{e(", ".join(AREAS[:6]))} and all of {e(CITY)}</div></li>
</ul>
<div class="btn-row"><a class="btn btn-call btn-block" href="tel:{PHONE_TEL}" data-loc="contact_card">{icon("phone")} Call Now</a>
<a class="btn btn-wa btn-block" href="{wa_link()}" target="_blank" rel="noopener" data-loc="contact_card">{icon("wa")} WhatsApp Us</a></div></div>"""


def build_service(s):
    path = f"/services/{s['slug']}/"
    b = base_for(path)
    ben = "".join(f"<li>{icon('check')}<span>{e(x)}</span></li>" for x in s["benefits"])
    ideal = "".join(f"<li>{icon('check')}<span>{e(x)}</span></li>" for x in s["ideal"])
    intro = "".join(f"<p>{e(fill(p))}</p>" for p in s["intro"])
    faqs = s["faqs"] + FAQS[3:5]
    crumbs = [("Home", "/"), ("Services", "/services/"), (s["name"], path)]
    body = f"""
{page_head(b, e(s['name']) + f' in {e(CITY)}', e(s['card']), crumbs, s['img'])}
<section class="section"><div class="wrap svc-layout">
<article class="prose">
<h2>Why choose {e(s['name'].lower())}?</h2>
{intro}
{img(s['img'], s['alt'], b, "(max-width: 991px) 100vw, 700px")}
<h2>What you get</h2><ul>{ben}</ul>
<h2>Best for</h2><ul>{ideal}</ul>
<h2>How it works</h2>
<p>Call or WhatsApp us → free site visit and measurement → clear quote → clean installation by our trained team.</p>
<h2>Questions</h2>
{faq_block(faqs)}
</article>
<aside class="svc-side">
<div class="panel"><h3>Get a Free Quote</h3>{quote_form("svc", compact=True)}</div>
{promo(b, "poster-svc", square_only=True) if s['slug'] in ("invisible-grills-for-balcony", "invisible-grills-for-high-rise-apartments") else ""}
<div class="panel"><h3>Specifications</h3>{specs_table()}</div>
</aside>
</div></section>
{cta_band()}
<section class="section bg-soft"><div class="wrap"><div class="head center"><span class="eyebrow">More services</span><h2>Other Invisible Grill Services</h2></div>
{services_grid(b, exclude=s['slug'], limit=3)}
<div class="center" style="margin-top:28px"><a class="btn btn-outline" href="{b}services/">View All Services {icon("arrow")}</a></div></div></section>
"""
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": "Invisible grill installation",
                  "provider": {"@id": DOMAIN + "/#business"}, "areaServed": {"@type": "City", "name": CITY},
                  "description": fill(s["meta_desc"]), "url": DOMAIN + path}
    page(path, fill(s["meta_title"]), fill(s["meta_desc"]), body, "services",
         [svc_schema, faq_schema(faqs), crumb_schema(crumbs)], og_img=f"img/{s['img']}-1600.webp")


def build_services_index():
    path = "/services/"; b = base_for(path)
    crumbs = [("Home", "/"), ("Services", path)]
    body = f"""{page_head(b, f"Invisible Grill Services in {e(CITY)}", "Balconies, windows, duct areas, high-rise flats and independent houses. Every grill is made to measure.", crumbs, "invisible-grill-curved-balcony-wide")}
<section class="section bg-soft"><div class="wrap">{services_grid(b)}</div></section>
<section class="section"><div class="wrap"><div class="head center"><span class="eyebrow">Specifications</span><h2>What We Use</h2></div>
<div class="panel" style="max-width:620px;margin:0 auto">{specs_table()}</div></div></section>
{cta_band()}"""
    page(path, f"Invisible Grill Services in {CITY} | {CFG['short_name']}",
         f"All invisible grill services in {CITY}: balcony, window, duct area, high-rise and villa grills. Free site visit. Call {CFG['phone']}.",
         body, "services", [crumb_schema(crumbs)])


def build_gallery():
    path = "/gallery/"; b = base_for(path)
    crumbs = [("Home", "/"), ("Gallery", path)]
    names = sorted(n for n in IMG if n not in ("window-safety-net-with-grill",) and not n.startswith("poster-"))
    names.remove("hero-invisible-grill-skyline-view"); names.insert(0, "hero-invisible-grill-skyline-view")
    items = ""
    for n in names:
        w, h = IMG[n]
        cls = ' class="wide reveal"' if w > h else ' class="reveal"'
        cap = PHOTO_CAPTIONS.get(n, "Invisible grill installation")
        items += f'<a href="{b}img/{n}-1600.webp" data-lightbox{cls}>{img(n, cap, b, "(max-width: 600px) 50vw, 25vw")}<span class="cap">{e(cap)}</span></a>'
    body = f"""{page_head(b, "Our Work: Photo Gallery", f"Real invisible grill installations from homes across {e(CITY)}.", crumbs, "invisible-grill-curved-balcony-sunset")}
<section class="section"><div class="wrap"><div class="head center"><span class="eyebrow">Photos</span><h2>Installation Gallery</h2><p class="lead">Tap any photo to see it bigger.</p></div>
<div class="prose center" style="max-width:760px;margin:0 auto 28px"><p>These are invisible grills we have fitted on balconies, windows, duct areas and utility areas in apartments and independent houses across {e(CITY)}. Every grill uses 316 grade stainless steel cables in an aluminium track, set at a child and pet safe gap, so the view, light and breeze stay open. Want the same for your home? Call or WhatsApp us for a free site visit and quote.</p></div>
<div class="gallery">{items}</div></div></section>
{cta_band()}"""
    page(path, f"Invisible Grills Photos | {CITY} Installations",
         f"See real invisible grill installations in {CITY}: balconies, windows, high-rise flats and independent houses.",
         body, "gallery", [crumb_schema(crumbs)])


def build_about():
    path = "/about/"; b = base_for(path)
    crumbs = [("Home", "/"), ("About", path)]
    paras = "".join(f"<p>{e(fill(p))}</p>" for p in ABOUT)
    steps = "".join(f'<div class="step reveal"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in STEPS)
    body = f"""{page_head(b, f"About {e(CFG['short_name'])}", f"Invisible grill specialists in {e(CITY)}.", crumbs, "invisible-grill-night-premium")}
<section class="section"><div class="wrap grid-2">
<div class="reveal"><span class="eyebrow">Who we are</span><h2>One Product. Done Right.</h2>{paras}
<a class="btn btn-call" href="tel:{PHONE_TEL}" data-loc="about">{icon("phone")} Call {e(CFG['phone'])}</a></div>
<div class="reveal">{img("invisible-grill-curved-balcony-wide", "Curved balcony fully covered with invisible grill", b, "(max-width: 991px) 100vw, 50vw", cls="")}</div>
</div></section>
<section class="section bg-soft"><div class="wrap"><div class="head center"><span class="eyebrow">Why us</span><h2>What Sets Us Apart</h2></div><div class="feat-grid feat-4">{features_cards()}</div></div></section>
{stats_band()}
<section class="section"><div class="wrap"><div class="head center"><span class="eyebrow">How we work</span><h2>Our Process</h2></div><div class="steps">{steps}</div></div></section>
{reviews_block()}
{cta_band()}"""
    page(path, f"About Us | Invisible Grill Specialists in {CITY}",
         f"{CFG['business_name']}: invisible grill specialists in {CITY}. Free site visit, clear pricing, clean installation.", body, "about", [crumb_schema(crumbs)])


def build_contact():
    path = "/contact/"; b = base_for(path)
    crumbs = [("Home", "/"), ("Contact", path)]
    body = f"""{page_head(b, "Contact Us", f"Call, WhatsApp or fill the form for a free site visit anywhere in {e(CITY)}.", crumbs, "invisible-grill-highrise-city-view")}
<section class="section bg-soft"><div class="wrap contact-grid">
<div class="panel reveal"><h2 style="font-size:1.5rem">Request a Free Quote</h2>{quote_form("contact")}</div>
{contact_card()}
</div></section>
{areas_block(b)}"""
    page(path, f"Contact | Invisible Grills {CITY} | Call {CFG['phone']}",
         f"Contact us for invisible grills in {CITY}. Call {CFG['phone']} or WhatsApp for a free site visit and quote.", body, "contact", [crumb_schema(crumbs)])


def build_thanks():
    path = "/thank-you/"; b = base_for(path)
    body = f"""<section class="section"><div class="wrap center" style="max-width:640px">
<span class="eyebrow">Request received</span><h1>Thank you<span id="leadName"></span>!</h1>
<p class="lead">We're opening WhatsApp so you can send us your details. If it doesn't open, tap the button below.</p>
<div class="btn-row" style="justify-content:center;margin-top:24px"><a id="waContinue" class="btn btn-wa" href="{wa_link()}" data-loc="thank_you">{icon("wa")} Open WhatsApp</a>
<a class="btn btn-call" href="tel:{PHONE_TEL}" data-loc="thank_you">{icon("phone")} Or Call Now</a></div>
<p style="margin-top:28px"><a href="{b}">← Back to home</a></p></div></section>"""
    page(path, f"Thank You | {CFG['short_name']}", "Thank you for your request.", body, "", noindex=True)


def build_privacy():
    path = "/privacy-policy/"; b = base_for(path)
    crumbs = [("Home", "/"), ("Privacy Policy", path)]
    name, email, phone = CFG["business_name"], CFG.get("email", ""), CFG["phone"]
    updated = "20 December 2026"
    secs = [
        ("Who we are", f"{name} installs invisible grills in {CITY}, {CFG.get('state', 'Karnataka')}. This page explains what information we collect on {DOMAIN.replace('https://', '')} and how we use it."),
        ("What we collect", "When you fill in our quote form, we collect your name, mobile number, area and any details you choose to type, such as the number of balconies. When you call, WhatsApp or email us, we receive your phone number, WhatsApp name or email address and your message. We do not ask for payment details on this website."),
        ("How the quote form works", "When you press \"Get Free Quote\", your details open in WhatsApp as a message to us. Nothing is sent until you press send in WhatsApp. WhatsApp's own privacy policy applies to messages sent there."),
        ("How we use your information", "Only to reply to you: to call or message you back, plan a site visit, give you a quote and complete your installation. We do not sell, rent or trade your details, and we do not add you to marketing lists without asking."),
        ("Website measurement and advertising", "We may use Google Analytics, Google Ads and the Meta (Facebook and Instagram) Pixel to understand how visitors use the site and to see which of our ads lead to calls or enquiries. These services may set cookies and receive information such as the pages you visit, the device and browser you use, and whether you tapped a call or WhatsApp button. They do not receive your form details. You can limit ad personalisation in your Google account (adssettings.google.com) and in Facebook's ad settings, and you can block or delete cookies in your browser."),
        ("How long we keep it", "We keep enquiry details only as long as we need them to serve you, handle any warranty or service request, and meet legal or tax requirements."),
        ("Your choices", "You can ask us to see, correct or delete the details we hold about you, or to stop contacting you, at any time. Contact us using the details below and we will respond within a reasonable time."),
        ("Children", "This website is meant for adults arranging work on their homes. We do not knowingly collect information from children."),
        ("Changes to this policy", f"If we change how we handle information, we will update this page and the date below. Last updated: {updated}."),
    ]
    contact = f'<p>Phone / WhatsApp: <a href="tel:{PHONE_TEL}">{e(phone)}</a>' + (f'<br>Email: <a href="mailto:{e(email)}">{e(email)}</a>' if email else "") + "</p>"
    body = f"""{page_head(b, "Privacy Policy", f"How {e(name)} handles your information.", crumbs, "invisible-grill-cable-detail")}
<section class="section"><div class="wrap"><article class="prose" style="max-width:760px;margin:0 auto">
{"".join(f"<h2>{e(h)}</h2><p>{e(t)}</p>" for h, t in secs)}
<h2>Contact us</h2>{contact}
</article></div></section>"""
    page(path, f"Privacy Policy | {CFG['short_name']}", f"Privacy policy for {name}: what we collect through our website, calls and WhatsApp, and how we use it.",
         body, "", [crumb_schema(crumbs)])


def build_area(a):
    slug = slugify(a)
    path = f"/invisible-grills-in-{slug}/"; b = base_for(path)
    crumbs = [("Home", "/"), (f"Invisible Grills in {a}", path)]
    info = AREA_INFO.get(a)
    if info:
        links = [x for x in info["links"] if x in AREAS]
        intro = f"<p>{e(info['intro'])}</p><p>{e(info['homes'])}</p>"
        tips = f"""<h2>Tips for homes in {e(a)}</h2>
<ul>{"".join(f"<li>{icon('check')}<span>{e(t)}</span></li>" for t in info["tips"])}</ul>"""
        first_faq = [info["faq"]]
        meta = info["meta"]
        near_html = (f'<p style="margin-top:24px">We also visit homes in {e(info["near"])}.'
                     + (" Nearby area pages: " + ", ".join(f'<a href="{b}invisible-grills-in-{slugify(x)}/">Invisible grills in {e(x)}</a>' for x in links) + "." if links else "")
                     + "</p>")
    else:
        intro = f"<p>Living in an apartment or independent house in {e(a)}? Our team installs invisible grills on balconies, windows and duct areas across {e(a)}. You keep the view, light and breeze, and your children and pets stay safe.</p>"
        tips = ""; first_faq = []
        meta = f"Invisible grills in {a}, {CITY} for balconies and windows. Child and pet safe, no blocked view. Free site visit. Call {CFG['phone']}."
        near_html = f'<p style="margin-top:24px">We also serve nearby areas: {e(", ".join([x for x in AREAS if x != a][:6]))}.</p>'
    faqs = [*first_faq,
            (f"How soon can you visit my home in {a}?", "As early as possible. Call or WhatsApp us and we'll fix the earliest time that suits you."),
            *FAQS[1:4]]
    body = f"""{page_head(b, f"Invisible Grills in {e(a)}, {e(CITY)}", f"Child and pet safe balconies and windows for homes in {e(a)}. Free site visit and quote.", crumbs, "invisible-grill-balcony-cloudy")}
<section class="section"><div class="wrap svc-layout">
<article class="prose">
<h2>Invisible grill installation in {e(a)}</h2>
{intro}
<p>Every job starts with a free site visit. We measure, show you cable samples and give you a clear price. Then our trained team installs and tensions every cable.</p>
{tips}
<h2>Services in {e(a)}</h2>
<ul>{"".join(f'<li>{icon("check")}<span><a href="{b}services/{s["slug"]}/">{e(s["name"])}</a></span></li>' for s in SERVICES)}</ul>
<h2>Questions from {e(a)} homeowners</h2>
{faq_block(faqs)}
{near_html}
</article>
<aside class="svc-side"><div class="panel"><h3>Free Quote in {e(a)}</h3>{quote_form("area", compact=True)}</div>
<div class="panel"><h3>Specifications</h3>{specs_table()}</div></aside>
</div></section>
{cta_band()}"""
    page(path, f"Invisible Grills in {a}, {CITY} | {CFG['short_name']}", meta,
         body, "", [faq_schema(faqs), crumb_schema(crumbs)])


# ------------------------------------------------------------------ static files
def build_static():
    (OUT / "css").mkdir(parents=True, exist_ok=True)
    (OUT / "js").mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / "src/css/style.css", OUT / "css/style.css")
    shutil.copy(ROOT / "src/js/main.js", OUT / "js/main.js")
    for f in ("logo.png", "logo-icon.png", "logo-icon-512.png", "logo-shield-192.png"): shutil.copy(ROOT / "src" / f, OUT / "img" / f)
    # /favicon.ico: browsers and Google ask for it even when the page links a PNG icon
    from PIL import Image
    Image.open(ROOT / "src/logo-icon-512.png").save(OUT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    urls = ["/", "/services/", *[f"/services/{s['slug']}/" for s in SERVICES], "/projects/", "/gallery/", "/about/", "/contact/", "/privacy-policy/",
            *[f"/invisible-grills-in-{slugify(a)}/" for a in AREAS]]
    today = date.today().isoformat()
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    (OUT / "sitemap.xml").write_text(sm, encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    (OUT / "404.html").write_text(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page not found</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/css/style.css"></head>
<body><section class="section"><div class="wrap center"><h1>Page not found</h1><p class="lead">Call us for invisible grills in {e(CITY)}.</p>
<div class="btn-row" style="justify-content:center"><a class="btn btn-call" href="tel:{PHONE_TEL}">Call {e(CFG['phone'])}</a><a class="btn btn-outline" href="/">Go to home page</a></div></div></section></body></html>""", encoding="utf-8")


def make_preview(dst):
    """Copy of the site that works without a server: double-click index.html, or upload as a private preview link.
    Folder links like  services/  become  services/index.html ."""
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(OUT, dst)
    def fix(m):
        attr, h = m.group(1), m.group(2)
        if re.match(r"^(https?:|tel:|mailto:|#|data:)", h): return m.group(0)
        if h == "" or h.endswith("/"): h += "index.html"
        return f'{attr}="{h}"'
    for f in dst.rglob("*.html"):
        t = f.read_text(encoding="utf-8")
        t = re.sub(r'(href)="([^"]*)"', fix, t)
        t = t.replace('"formEndpoint"', '"preview": true, "formEndpoint"')
        t = t.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex,nofollow">')
        if f == dst / "index.html":
            t = t.replace("</title>", '</title>\n<meta name="claude:search" content="Preview of a business website for an invisible grills installer. '
                          'Visitors browse services, a photo gallery and areas served, and contact the business by call, WhatsApp or a quote form. '
                          'Dark navy and gold design with large balcony photos.">', 1)
        f.write_text(t, encoding="utf-8")
    zip_path = shutil.make_archive(str(dst), "zip", dst)
    print("Preview:", dst, "and", zip_path)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    print("Images..."); build_images()
    build_static()
    build_home(); build_services_index()
    for s in SERVICES: build_service(s)
    build_gallery(); build_projects(); build_about(); build_contact(); build_thanks(); build_privacy()
    for d in OUT.glob("invisible-grills-in-*"): shutil.rmtree(d)
    for a in AREAS: build_area(a)
    n = len(list(OUT.rglob("index.html")))
    print(f"Done: {n} pages in {OUT}")
    make_preview(ROOT / "Jogendra-Website-Preview")
