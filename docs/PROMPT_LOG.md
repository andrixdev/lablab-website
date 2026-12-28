# Prompt log

Prompts that set direction, newest last.

## 2026-11-27 — Brief

Rebuild LABLAB's WordPress/Inspiro site; references and assets to follow.
→ Plain static HTML/CSS, native JS only when needed.

## 2026-11-27 — First build from WIP site

Reproduce the WIP homepage (screenshots + https://alexandrix.com/lablab) with content from https://lablab.studio/; minimal code, placeholders for assets to come.
→ Single page, no JS. Current WIP images and logos used as stand-ins until final ones arrive.

## 2026-11-27 — Brief review and multi-page site

Reviewed Océane's brief and proposed edits; Alex chose: static (no WordPress), English then French, home stays a one-pager, new detail pages, LABLAB in capitals, studio rental on quote, no news/agenda/hours.
→ Added About, Studio, Members (then called LABLABers), Partners, Gallery, Contact, Legal notice pages; shared header/footer; SEO meta and Open Graph tags.

## 2026-11-27 — 2026 identity, moodboard, SEO

Apply the new graphic design (input/NEW GRAPHIC DESIGN.png + codepen) as minor tweaks; moodboard motifs a–e with warm orange touches; all of Océane's SEO points.
→ Black/océan palette, Oswald + Overpass, square logo, offset frames; HUD details, cube, orbits; keyword titles, sitemap, JSON-LD.

## 2026-11-27 — Repo, deploy, French version

GitHub repo andrixdev/lablab-website, auto-deploy of master to alexandrix.com/lablab-new; French translation; "LABLABers" renamed "members".
→ GitHub Action over FTP; fr/ folder with French file names and hreflang links.

## 2026-12-10 — Harassment notice poster

Printable A4 French poster for the mandatory notice on sexual and moral harassment (Code du travail L1153-5, L1152-4), reusing the site design; QR code to a page reachable only by its URL and the QR code.
→ print/affiche-vsst.* (white paper, site fonts and colours, generator and checker script) and the unlisted page fr/harcelement.html (French only, noindex, no menu link, not in the sitemap). URL is a placeholder until the final address is chosen.
Follow-up: assuming everyone can scan, the contacts moved from the poster to the page (L1153-5 allows information "par tout moyen"; contacts change, the poster no longer needs reprinting). The poster now holds the title, a large QR code and one line describing the page.

## 2026-12-28 — French at the root, SEO additions

Compare the SEO of a colleague's version of lablab.studio (WordPress + Yoast) with this site; move French to the root and copy what is worth copying.
→ French at the root, English in en/ (the live site is French at the root). Added robots preview directives, Twitter card, og:site_name, og:locale and WebSite JSON-LD.
