# Divyaprabha Foods — Master Log of Code, Theme & SEO Changes (`CHANGES.md`)

This document maintains a continuous, detailed record of all theme features, liquid modifications, CSS rules, SEO safeguards, and blog post updates applied to `divyaprabhafoods.com`. Refer to this document before generating new blog posts or theme updates.

---

## 🚨 1. Store Safeguard & Workspace Verification

- **Workspace Path**: Strictly `/Users/apple/Documents/Shopify Theme VS code/DivyaPrabha Food`
- **Target Shopify Store**: `divyaprabhafoods.com` (MyShopify Domain: `divyaprabhafoods.myshopify.com`)
- **Target Live Theme**: `Magic Checkout - ArhamFoods` (Theme ID: `#161791869142`)
- **Prohibition**: NEVER push, sync, publish, or execute Shopify CLI commands targeting *The Pickle Affair* (`pickleaffair.com`).

---

## 🎯 2. Core 9 Execution Rules & Growth Safeguards

1. **Target Environment Protocol**: Verify path `/Users/apple/Documents/Shopify Theme VS code/DivyaPrabha Food` and target theme `#161791869142` before running CLI commands.
2. **Word Count & Depth**: 1,200–1,500 words minimum per article, structured with clean H2/H3 subheadings, ingredient breakdowns, health angles, storage tips, and visual product cards.
3. **Title Tag Length**: Primary keyword first, strictly under 60 characters.
4. **FAQ Section**: 3–5 questions per post with embedded JSON-LD `FAQPage` schema.
5. **JSON-LD Structured Data**: Include valid `<script type="application/ld+json">` for `Article` / `BlogPosting` and `FAQPage` inside the HTML body.
6. **Product Link Rules**: Link directly to specific live product handles (`/products/mango-pickle-traditional-keri-achar-gujarati`, `/products/gor-keri-pickle-jaggery-mango-achar-gujarati`, `/products/chhundo-pickle-sweet-shredded-mango-achar-gujarati`, `/products/gunda-keri-pickle-lasode-ka-achar-gujarati`, `/products/katka-keri-pickle-homemade-gujarati-mango-achar`, `/products/sweet-mango-pickle-meethi-keri-achar-homemade`, `/products/chana-keri-methi-pickle-gujarati-methia-achar`). Never link to 0-item collections!
7. **Tag Taxonomy**: Assign strictly from the 5 core categories (`Heritage Recipes`, `Health & Spices`, `Buying Guides`, `Pickle Pairings`, `Artisanal Craft`).
8. **Authentic Store CDN Images & Product CTA Boxes**: Use real store CDN images (`SpecialMangoBig.webp`, `Gor_Keri_500g.webp`, `GundaKeriBig.webp`, `ChhundoBigFront.webp`, `Chana_Keri_Methi_Big.webp`, `KatkaKeriBigfront_jpg.webp`, `SweetmangoBigFront.webp`). Every blog post MUST target ONE specific product URL with an embedded CTA box featuring price, title, image, and buy button.
9. **100% Structural & Narrative Content Uniqueness (Zero Boilerplate & Zero Plagiarism)**: Every blog post (present and future) MUST be 100% unique in concept, angle, action calls, introductory hooks, and H2/H3 outline structure. Prohibit generic intro templates ("When culinary enthusiasts...") and formulaic subheadings ("1. What Makes Authentic [Product] Unique? 2. Baa's 45-Year...").
10. **Mandatory Grade A+ SEO Score (95–100/100 Points Target)**: Every new blog post generated or published MUST be pre-audited and scored at Grade A+ (95–100 Pts). It MUST satisfy: (1) Title < 60 chars with primary keyword first (15 Pts), (2) Word count >= 1,200 words minimum (15 Pts), (3) Dual JSON-LD Article + FAQPage schemas (15 Pts), (4) 3–5 question FAQ section (10 Pts), (5) Product CTA card with real store CDN image & alt text (15 Pts), (6) 100% valid product link handles with zero 404s (10 Pts), (7) Tag assigned from the 5 core categories (10 Pts), and (8) 100% unique non-boilerplate narrative structure (10 Pts).

---

## 🎨 3. Applied Theme & UI Modifications

### A. Listen to Article Audio Player Widget
- **Location**: [`sections/dp-article.liquid`](file:///Users/apple/Documents/Shopify%20Theme%20VS%20code/DivyaPrabha%20Food/sections/dp-article.liquid) and [`sections/main-article.liquid`](file:///Users/apple/Documents/Shopify%20Theme%20VS%20code/DivyaPrabha%20Food/sections/main-article.liquid).
- **Features**:
  - Uses browser native Web Speech Synthesis API.
  - Automatically filters and defaults to **Indian Female Voices** (`Lekha (Indian Voice)`, `Google Hi-IN Female`, `Microsoft Heera`).
  - Includes Play/Pause button, time progress readout, voice selector dropdown, and speed multiplier control (`1x`, `1.25x`, `1.5x`, `2x`).

### B. Universal Head CSS Injection (`<style id="dp-global-sidebar-fix">`)
- **Location**: [`layout/theme.liquid`](file:///Users/apple/Documents/Shopify%20Theme%20VS%20code/DivyaPrabha%20Food/layout/theme.liquid) in `<head>`.
- **Purpose**: Overrides all global theme styles with 100% browser priority across all Shopify templates.
- **Rules Enforced**:
  - **Widget 1 (Pickles & Products)**: `.dp-product-mini-card` set to `display: flex !important; flex-direction: row !important;` with 76px left thumbnail image (`width: 76px !important; min-width: 76px !important; flex: 0 0 76px !important;`), SALE badge, prices, compare prices, and red **Buy Now →** buttons.
  - **Widget 2 (Categories)**: `.dp-category-list a` styled as white rounded cards (`#ffffff`, `border: 1px solid #e8d5c0`, `border-radius: 12px`, red hover effect) with item count badges.
  - **Widget 3 (Blog Topics)**: `.dp-recent-topics-list li` styled as white rounded cards with uppercase red topic tags (`BUYING GUIDES`, `HERITAGE RECIPES`).
  - **Widget 4 (Focus Keywords Tag Cloud)**: `.dp-tag-pill` styled as white rounded pills (`#ffffff`, `border-radius: 50px`, `#b01215` active/hover state).
  - **Focus Keywords Show More / Show Less Button**:
    - Added `.dp-keywords-cloud--collapsed` (max-height 120px with bottom gradient mask).
    - Added `.dp-show-more-tags-btn` (`+ Show More Keywords ↓` / `- Show Less ↑`).
    - Added `toggleDpKeywords()` JavaScript function in `layout/theme.liquid` before `</body>`.

### C. Left-Side Article Content Typography & CTA Card Fixes
- **Heading Color**: Restored deep brand brown (`#3d1f0f`) for `h1`, `h2`, `h3` with `margin-top: 36px` spacing.
- **Body Text**: `font-size: 16px !important; line-height: 1.75 !important; color: #2d1206 !important; margin-bottom: 20px !important;`.
- **Product CTA Box Image Fix**: Added `.dp-cta-box img` override (`width: 130px !important; height: 130px !important; margin: 0 !important; flex: 0 0 130px !important;`) to prevent global image centering from distorting product cards.

### D. Mobile Responsive Layout & Centered Sidebar Alignment (< 991px)
- **Main Content First**: Locked `.dp-article-main-content` to `order: 1 !important; display: block !important; visibility: visible !important; width: 100% !important;`. The hero header, audio player, share bar, featured image, and article text ALWAYS display first on mobile viewports.
- **Sidebar Stacked Below**: Set `aside.dp-article-sidebar` to `order: 2 !important; margin-top: 36px !important;`.
- **Centered Sidebar Alignment**: Center-aligned all 4 sidebar widgets (`margin: 0 auto; max-width: 520px; text-align: center; justify-content: center;`), mini product cards, category lists, topic tags, and Focus Keyword cloud pills on mobile screens.

---

## 📝 4. Summary of Published Unique Blog Articles

1. **Katka Keri Cut Mango Pickle** (ID: `665974374614`)
   - *Concept*: The Geometry of Crunch & Rooftop Moisture Extraction
   - *Handles*: `/products/katka-keri-pickle-homemade-gujarati-mango-achar`
   - *CDN Image*: `https://divyaprabhafoods.com/cdn/shop/files/KatkaKeriBigfront_jpg.webp`

2. **Gunda Keri Pickle Buy Online** (ID: `665974341846`)
   - *Concept*: Wild Botanical Synergy of Glueberries & Raw Mango Stuffing
   - *Handles*: `/products/gunda-keri-pickle-lasode-ka-achar-gujarati`
   - *CDN Image*: `https://divyaprabhafoods.com/cdn/shop/files/GundaKeriBig.webp`

3. **Sun Cured Chhundo Pickle Online** (ID: `665974309078`)
   - *Concept*: Solar Caramelization & Zero-Heat Amber Curing
   - *Handles*: `/products/chhundo-pickle-sweet-shredded-mango-achar-gujarati`
   - *CDN Image*: `https://divyaprabhafoods.com/cdn/shop/files/ChhundoBigFront.webp`

4. **Jaggery Gor Keri Achar Online** (ID: `665974276310`)
   - *Concept*: Unrefined Organic Jaggery Bio-Preservation & Slow Maceration
   - *Handles*: `/products/gor-keri-pickle-jaggery-mango-achar-gujarati`
   - *CDN Image*: `https://divyaprabhafoods.com/cdn/shop/files/Gor_Keri_500g.webp`

5. **Rajapuri Raw Mango Pickle Online** (ID: `665974243542`)
   - *Concept*: The Sovereign Pickling Mango of Saurashtra & Kachi Ghani Oxygen Barrier
   - *Handles*: `/products/mango-pickle-traditional-keri-achar-gujarati`
   - *CDN Image*: `https://divyaprabhafoods.com/cdn/shop/files/SpecialMangoBig.webp`

---

## 📈 GSC First Wave (27 Oct 2026) — Search Console CTR / striking-distance

Source: `divyaprabhafoods.com-Performance-on-Search-2026-10-27` export (Pages.csv is source of truth).

**Theme SERP overrides** in [`layout/theme.liquid`](layout/theme.liquid) for:
- Articles: `gorkeri-pickle-health`, `top-10-homemade-pickles-in-india`, gut-health post
- Collections: `pickles`, `best-pickle-brands-in-india`, `tangyspicy-pickle`, `homemade-pickles`, `organic-pickles`
- Products: Gor Keri, Meethi Keri, Methia Keri, traditional mango pickle

**On-page**: [`sections/dp-article.liquid`](sections/dp-article.liquid) display titles + Gor Keri answer block + product CTA; collection intro fallbacks in [`sections/custom-collection-with-filters.liquid`](sections/custom-collection-with-filters.liquid).

**Admin API apply** (titles, metas, collection body intros, article body prepend):
```bash
# Partner apps do not show shpat_ in the UI — exchange Client ID + secret first:
export SHOPIFY_CLIENT_ID=...
export SHOPIFY_CLIENT_SECRET=shpss_...
python3 scratch/shopify_get_access_token.py   # prints shpat_… (~24h TTL)
export SHOPIFY_ACCESS_TOKEN='shpat_…'
python3 scratch/push_gsc_first_wave.py
```

**Postman (remember for all Divyaprabha Partner apps):**
- `POST https://divyaprabhafoods.myshopify.com/admin/oauth/access_token`
- Body x-www-form-urlencoded: `grant_type=client_credentials`, `client_id`, `client_secret`
- Use response `access_token` as `X-Shopify-Access-Token`

Fact rules respected: peanut oil for Gor Keri/mango; sugar (not jaggery) for Meethi Keri; no certified-organic claim on `organic-pickles`; no probiotic/benefits claims in new copy.

**Live applied 27 Oct 2026:** theme assets pushed; 3 articles + 4 products updated via Admin API; collection SERP/intros served from theme overrides (Admin REST cannot see those collection IDs).

---

## 🪔 Homepage Diwali Hero Restore (28 Oct 2026)

Pushing `layout/theme.liquid` for GSC first-wave SEO overwrote the live-only Diwali include. Assets (`snippets/dp-diwali.liquid`, `assets/dp-diwali.css`, jar PNGs) were still on theme `#161791869142` but not rendered.

**Restore (homepage only):**
- `<head>`: `{{ 'dp-diwali.css' | asset_url | stylesheet_tag }}` when `template.name == 'index'`
- After `</header>`: `{% render 'dp-diwali' %}` when `template.name == 'index'`
- Snippet JS inserts the hanging-jar hero before the default slideshow and hides it

**Backup:** theme duplicate `Backup before hero restore 28 Oct 2026` (`#189471064278`).

**Live verified 28 Oct 2026:** Happy Diwali hero + hanging jars on `divyaprabhafoods.com`; collection/product SEO titles still intact.

---

## 🖼️ Image Grid Feature Tiles Fix (28 Oct 2026)

Homepage Images-grid section (Traditional Recipes / 100% Natural / Freshly Packed) showed blank white tiles with emoji titles only.

**Cause:** Live `snippets/image-item.liquid` deferred backgrounds to `data-dp-bg` and only set inline `background-image` in theme `design_mode`. No storefront JS applied `data-dp-bg`, so images never painted (timeout / blank).

**Fix:**
1. Always emit inline `background-image: url(...)` via `image_url: width: 1200`.
2. Also render a real `<img class="dp-tile-img">` with `object-fit: cover` so photos paint even if CSS backgrounds fail.
3. Tile fallback `bg_color` set to `#2a1810` (was transparent) in `templates/index.json`.

Pushed to live theme `#161791869142`.

---

## ⏱️ Festival Countdown Auto-Date + "Timeout" Fix (28 Oct 2026)

Homepage `product-countdown-banner` (`9db669ec…`) showed literal **Timeout** on the right because the end date was **2026-07-15** (already past). The theme countdown plugin replaces the timer with `products.countdown.timeout` when expired.

**Fix:**
- **Auto festival dates** via `snippets/dp-next-festival.liquid` (Diwali, Holi, Navratri, Independence Day, Makar Sankranti, Republic Day, New Year through 2031). Section setting `auto_festival_countdown` (default on) sets the countdown end to the next festival and subtitle to `{Festival} Sale`.
- Demo copy "Spring Sale / Feeder Brushes" → pickle combo offer
- Section Liquid skips the countdown column when the end date is already past
- JS skips init / hides the column for past dates; `timeout` option cleared; CSS hides `.timeout` as a fallback

### Shop hero SALE ENDS IN stuck at 00 (12 Dec 2026)

`sections/dp-shop-hero.liquid` used a hard-coded Black Friday end (`2026-12-01`). After that date the timer painted `00`. Wired the same `auto_festival_countdown` + `dp-next-festival` so the hero end date and badge auto-roll (live: New Year → `2026-12-31T23:59:59+05:30`).

---

*Last Updated: December 12, 2026*

