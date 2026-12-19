# Jogendra Invisible Grills – Website

Fast, mobile-first static website for an invisible grills business in Bangalore.
Built for phone calls: sticky Call / WhatsApp bar, quote form, SEO pages per service and area,
and click tracking ready for Google Ads and Meta Ads.

## Folders

| Path | What it is |
|---|---|
| `website/` | **The finished site.** Plain HTML, CSS, JS and images. This is what gets hosted. |
| `site.config.json` | Business details: name, phone, email, hours, areas, tracking IDs |
| `content.py` | Page text: services, FAQ, about |
| `build.py` | Builds every page into `website/` |
| `src/` | Source CSS, JS, logo and posters |
| `images/` | Original photos |

## Change something

1. Edit `site.config.json` or `content.py`
2. Run `python build.py` (needs Python 3 and Pillow: `pip install pillow`)
3. Commit the updated `website/` folder

## Hosting

`website/` works on any static host (Cloudflare Pages, Netlify, GitHub Pages).
Set the publish / output directory to `website`. No build command is needed.
