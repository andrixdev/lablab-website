# Project context

Static site for LABLAB: a gathering of independent artists, engineers and small companies sharing a digital arts lab and immersive studio at Pôle PIXEL, Lyon. Founded by Théoriz and AADN.

## Decisions

- Static HTML/CSS, no CMS; later edits by hand or by AI. (The original brief asked for WordPress: overruled.)
- Bilingual: French at the root (a-propos, membres, partenaires, galerie, mentions-legales…), as on the old site, to keep its French rankings; English in `en/`. `x-default` points to English, for visitors who read neither. FR/EN switch in the menu, hreflang links, both in the sitemap. Inclusive writing (·) in French, as on the old site (except "créateurs").
- Visual identity 2026 (input/NEW GRAPHIC DESIGN.png): black, océan abyssal #1E4694, océan numérique #05A7C7, white; Oswald 300 uppercase titles, Overpass 200 body; LABLAB logo (square in header); offset colour frames, glowing outlines, warm orange touches; black footer with the credit "Website by ANDRIX®".
- Always write **LABLAB** in capitals. Members are called "members" (FR: "membres").
- Positioning: a collective offering services, not a venue brochure. Keep the 9 service cards.
- Studio rental is tailored to each project: invite people to ask for a quote. Word things positively.
- No news, agenda, opening hours or floor plan. Social links stay low-key (footer icons).

## Pages

- `index.html`: concise one-pager (who we are, services, find us, residencies, partners, members, spaces, contact).
- `a-propos.html` (story, founders, values), `studio.html`, `membres.html`, `partenaires.html`, `galerie.html`, `contact.html`, `mentions-legales.html`.
- English versions in `en/`: `index`, `about`, `studio`, `members`, `partners`, `gallery`, `contact`, `legal`.
- Unlisted, French only, noindex and not in the sitemap: `harcelement.html` (contacts, legal texts and recourse on harassment, target of the poster's QR code; contacts live only there so they can change without reprinting) and the printable poster `print/affiche-vsst.html` (A4; `python print/affiche-vsst.py` regenerates its QR code from the URL constant, renders and checks the PDF; needs segno, zxing-cpp, playwright, pymupdf).
- Assets: `assets/{fonts,icons,video,images/{logo,services,partners,people,spaces,gallery}}`. Showreel has a 640px phone version.
- SEO: canonical URLs, `sitemap.xml` and `robots.txt` target https://lablab.studio/; JSON-LD LocalBusiness and WebSite on the home pages; robots preview directives, Open Graph and Twitter card tags on every indexed page.

## Sources

- Design reference: https://alexandrix.com/lablab (homepage only; other pages are theme placeholders).
- Old site (French copy, member links): https://lablab.studio/
- Brief "Refonte site internet LABLAB" (Océane): objectives, audiences, sitemap.
- URLs: final https://lablab.studio/ (used in Open Graph tags); during development https://alexandrix.com/lablab or /lablab-new. All internal links are relative, so the site works in a subfolder.
- Repo: https://github.com/andrixdev/lablab-website. Pushing to master deploys to alexandrix.com/lablab-new over FTP (host has no FTPS; `.github/workflows/deploy.yml`; docs, Markdown and TASKLOG are not uploaded).
- Tasks: `TASKLOG.txt` (priority order, waiting items, done log).
- Contact: contact@lablab.studio · 36 Rue Émile Decorps, 69100 Villeurbanne · Instagram studio.lablab · Facebook lablab.studio

## Pending from Alex (ask again)

- Studio equipment list (`studio.html` and `en/studio.html`, TODO comment).
- Rates and access conditions (studio, co-working).
- Member quotes.
- Legal notice: publisher, publication director, host (`mentions-legales.html`, `en/legal.html`).
- Partner logos, white on transparent → `assets/images/partners/` (same `*-logo.png` names). `heavym`, `metropole-lyon`, `villeurbanne`, `drac` are text placeholders: update `width`/`height` when replaced.
- Harassment poster: final URL for the QR code, and contacts (médecin du travail, inspection du travail, harassment referent, CSE referent).
- Member pictures and up-to-date descriptions (`assets/images/people/`, named after each member). Julie Borgeot's text is translated from the old site.

