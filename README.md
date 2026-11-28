# Okinawa Island Guide

Source for OkinawaIslandGuide.com, a practical travel guide to Okinawa and its islands,
published by NGM Holdings Inc.

The site is plain static HTML with no JavaScript, so search engines and AI answer engines
read every word directly. Structured data (JSON-LD), a sitemap, robots.txt and llms.txt are
generated on every build.

## Structure

- `build/content.py` – all page text, facts, FAQs and sources
- `build/config.py` – site settings (`SITE_LIVE` switches every page from noindex to index)
- `build/build.py` – generates the site
- `build/static/` – stylesheet, logo and icons
- `site/` – the finished site that Cloudflare Pages publishes

## Updating

Edit the content, run `python3 build/build.py`, and commit both `build/` and `site/`.

## Cloudflare Pages settings

- Framework preset: None
- Build command: (leave empty)
- Build output directory: `site`
