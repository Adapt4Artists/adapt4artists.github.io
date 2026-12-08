# Adaptive Art Gear Directory

A small static directory of art gear for seated artists and people with limited grip.
Plain HTML and CSS. No framework, no build step, no JavaScript. All links are relative,
so the folder works from IPFS/Pinata, GitHub Pages, Cloudflare Pages, or just by opening
`index.html` in a browser.

**Status: local only. Not published anywhere.** No affiliate links are active.

## Structure

```
index.html                 Home: purpose, expandable guide list, About
disclosure.html            Affiliate disclosure
style.css                  Single stylesheet (light/dark, large text, mobile-friendly)
robots.txt                 Allows all; Sitemap line holds the placeholder base URL
sitemap.xml                Generated; holds the placeholder base URL
guides/
  _template.html           Copy this to start a new page (noindex until you remove the tag)
  easels-for-painting-from-a-wheelchair.html   Guide 1
tools/make_sitemap.py      Regenerates sitemap.xml and robots.txt Sitemap line
```

## Placeholder base URL

`sitemap.xml` and `robots.txt` need absolute URLs, so they currently use
`https://example.invalid`. Once the real address is known, run:

```
python3 tools/make_sitemap.py https://your-real-domain.example
```

For a GitHub Pages project site use the full subpath, for example
`https://USER.github.io/REPO`. For an IPFS gateway URL, use the gateway URL you
actually serve from (the CID changes with every upload, so sitemap and robots
matter most with a stable domain or IPNS/DNSLink name).

## Add a nightly page

1. Copy `guides/_template.html` to `guides/short-descriptive-name.html`.
2. In the copy, delete the `<meta name="robots" content="noindex">` line and the
   TEMPLATE comment. Fill in the title, description, date, content and sources.
3. Rules for content:
   - Only facts from pages you opened, with the link in a Sources list.
   - Prices only if the loaded page showed one, with "as of MONTH YEAR".
   - Write "not listed" instead of guessing a spec.
   - Quote real user comments exactly, with a link. Never invent reviews or ratings.
   - Plain product links until affiliate programs are approved. If an affiliate link is
     ever used, label it right next to the link and update `disclosure.html`.
4. Add the page to the guide list in `index.html` (a new `<li>` in `ul.guide-list`,
   with a one-line summary and the date).
5. Run `python3 tools/make_sitemap.py <base-url>` to refresh `sitemap.xml`.
6. Check before publishing: every link returns 200 (`curl -sIL URL`), the HTML opens
   cleanly, and the page reads well on a phone-width window.

## Design notes

- Base text about 18px, high-contrast colors, visible focus outlines, skip link,
  44px minimum tap targets in the nav, tables scroll sideways on narrow screens.
- Follows the system light/dark preference.

## Not done yet (needs the owner's OK)

Publishing, a domain, contact details/email on the pages, and signing up for any
affiliate program. The site name "Adaptive Art Gear Directory" is a working title.
