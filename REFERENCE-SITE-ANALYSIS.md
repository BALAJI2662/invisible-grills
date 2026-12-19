# Reference Site Analysis

Site: https://viratsafetynetsinvisiblegrills.com/
Checked: 19 Dec 2026, on desktop and mobile (375px)
Use: we copy the **structure** and fix its weak points. Our design, text and images will be our own.

---

## 1. Tech stack

| Item | What they use |
|---|---|
| Type | Plain static HTML pages (no WordPress) |
| CSS | Bootstrap 5.3.3 + their own `style.css` |
| Icons | Font Awesome 6.5.2 |
| Fonts | Plus Jakarta Sans (headings), Inter (body text) |
| JS | Bootstrap bundle + one `script.js` file |
| Colours | Navy `#0a1f44`, dark navy `#061533`, blue `#0d4dab`, bright blue `#1f7aff`, light grey-blue `#f4f7fb`, WhatsApp green `#25d366` |
| Style | Rounded cards (16px corners), soft shadows, blue gradients, fade-in on scroll |

## 2. Pages

- `index.html` (Home)
- `services.html` (all services grid)
- `services/<service-name>.html`, one page per service, about 20 pages
- `projects.html`
- `gallery.html`
- `about.html`
- `contact.html`

## 3. Header / menu (every page)

- Logo + name "Virat" + small tagline "SAFETY NETS & GRILLS"
- Menu: Home, **Safety Nets ▾**, **Bird Nets ▾**, **Other Services ▾**, Projects, Gallery, About, Contact, and a **Free Quote** button
- Dropdowns list the services and end with "View All Services"
- Header is see-through on the hero, turns white with a shadow on scroll
- Mobile: hamburger button opens the full menu in a white card

Services in the menus:
- Safety Nets: Balcony, Swimming Pool, Kids, Staircase, Terrace, Duct Area, Building Coverage, Window, Cricket Practice, Construction
- Bird Nets: Pigeon, Anti-Bird Spikes, Sparrow, Monkey
- Other: Invisible Grills, Mosquito Nets (some pages also show Glass Balcony Grills, Artificial Grass, False Ceiling, Industrial Nets)

## 4. Home page sections, top to bottom

1. **Hero**: full-screen background photo that changes every 5 seconds (4 photos) with a dark overlay
   - Badge "Trusted by 1180+ families"
   - H1 "Build Your Dream Balcony" (second part in blue)
   - One-line subtext
   - 3 tick pills (Family Safety, Modern Protection, Don't Lose the Breeze)
   - 2 buttons: Our Services, Contact Us
   - 3 small trust items: 12+ years, ISO materials, Pan-India
2. **About intro**: text on the left + "Learn More" button; 4 small feature cards on the right (316 steel, UV stabilised, trained installers, lifetime support)
3. **Stats band**: dark blue gradient, 4 numbers that count up on scroll (Projects, Years, Clients, Locations)
4. **Services grid**: "What We Do", about 20 cards, 3 per row. Each card has a photo, icon, category label, title, short text and "View Details". The first card (Invisible Grills) is highlighted in dark blue.
5. **Featured product**: Invisible Grills, image on the left with a floating "Premium Grade" badge; tick list on the right; WhatsApp quote button
6. **Why Choose Invisible Grills**: same layout again (repeats section 5)
7. **Our Story**: image + "12+ Years of Trust" badge + 3 paragraphs
8. **Gallery preview**: 6 photos in a grid + "View Full Gallery" button
9. **Quote form + contact card**:
   - Form: Name, Phone, Service (dropdown), Message, Send Request button, Call Now button
   - Dark blue card: Call, WhatsApp, Email, Service Areas, "Chat on WhatsApp" button
10. **Footer**: logo, short text, social icons; Company links; Services links; Contact details; copyright line

**Floating buttons (all pages, bottom right):** Call (blue), WhatsApp (green), Email (orange)

## 5. Inner page layouts

- **Service page**: hero with breadcrumb, H1, short text, WhatsApp Quote + Call Now buttons → "Why choose" text + Key Features ticks + Specifications table (material, mesh size, thickness, warranty) → blue banner "Need a free site visit?" + Book Free Visit → 3 related services → footer
- **Services page**: page header, all service cards, Why Choose block, final call-to-action
- **Projects**: 9 project cards (name + location) + stats band
- **Gallery**: page header, photo grid (no filters, no click-to-enlarge), call-to-action
- **About**: story, 4 "What sets us apart" cards, stats, call-to-action
- **Contact**: form (with optional email), contact card with working hours, list of service areas

## 6. Problems found (we will NOT repeat these)

**Lead-losing bugs**
- The quote form sends people to WhatsApp number **919876543210**, which is a dummy number, not their real one. Every form lead is lost.
- They use two different numbers (call 96866 75199, WhatsApp 95350 29211) with no explanation.
- Footer Facebook, Instagram and YouTube icons go nowhere (`#`).

**Broken things**
- On desktop the page scrolls sideways (content is wider than the screen) and the "About" menu item is cut off.
- On service pages the logo link points to `services/index.html`, which doesn't exist.
- A JavaScript error on every inner page (the hero slider code runs where there is no hero).
- `false-ceiling.html` shows "Cloth Hangers" content.
- The Contact page lists "Bangalore" with Chennai area names under it.
- The stats show different numbers in different places (1180+ vs 1812+ families).
- Menus are not the same on every page.

**SEO gaps**
- No `sitemap.xml` and no `robots.txt` (both 404)
- No structured data (LocalBusiness schema), so no rich results
- No canonical tags and no Open Graph tags (bad previews when shared on WhatsApp/Facebook)
- No location pages ("safety nets in [area]"), which is the biggest local SEO opportunity
- No FAQ section and no customer reviews
- The hero background is set from JavaScript, so it loads late (slow first screen)

**Ads and tracking gaps**
- No Google Analytics, Google Tag Manager, Google Ads tag or Meta Pixel. They cannot measure which calls came from ads.
- No call-click or WhatsApp-click tracking.
- No thank-you page to count form leads.

**Mobile UX gaps**
- Floating buttons cover text and the stats numbers.
- 20 service cards stacked one by one make a very long scroll.
- No sticky "Call Now / WhatsApp" bar at the bottom of the screen (this is the best layout for getting calls).

## 7. What our site will have (structure kept + improvements)

- Same page set: Home, Services, one page per service, Projects, Gallery, About, Contact
- **Plus area pages**: one page per area we serve (for SEO and ads landing pages)
- Same home section order, with the duplicate Invisible Grills section replaced by **Reviews** and **FAQ**
- **Sticky bottom bar on mobile**: Call Now + WhatsApp (replaces the floating bubbles on phones)
- Phone number visible in the header on every page
- Working quote form that goes to the real WhatsApp number, plus a thank-you page for tracking
- Gallery with filters and click-to-enlarge
- Fully responsive, with no sideways scroll at any screen width
- SEO: unique titles and descriptions, LocalBusiness + FAQ schema, sitemap.xml, robots.txt, canonical and Open Graph tags, image alt text, fast loading
- Tracking ready: Google Tag Manager slot, call / WhatsApp / form click events for Google Ads and Meta Pixel

## 8. Needed from you

- Images folder: put the images in `netbusiness/images/`. Name them by service if you can (e.g. `balcony-net-1.jpg`).
- Business name, logo, phone number, WhatsApp number, email, address, city, and the areas you serve
- Your list of services (which of the ones above you actually do)
- Years of experience, number of projects/customers (real numbers only), warranty you give
- Social media links (if any)
