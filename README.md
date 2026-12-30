# AAPNA website revamp

- `website/` is the finished static site: 115 pages, sitemap.xml, robots.txt and 404.html.
- `website/media/` holds the brand film (cut from your 83 MB original to about 6 MB), seven short scenes from it and two illustrated clips.
- `source/` holds the content (`c_*.py`), design system (`src/site.css`), behaviour (`src/site.js`) and generator (`build.py`, needs Python 3 and Pillow).

## Try it locally
Run `npx serve website`, then open the address it prints. Opening the files directly will not work, because links start from the site root.

## Before going live
1. Connect the booking calendar on the homepage (`src/home4.js`), then the forms. In `/contact/` and `/careers/`, put your form service's URL in `data-endpoint="..."`. Until then, the forms tell visitors that nothing was sent.
2. Supply the privacy policy. The page is a placeholder and is hidden from search engines.
3. The header and footer use your official logo. `mark.svg`, the browser-tab icon, was traced from it.
4. Decide whether AIVA stays a set of ready answers or connects to your live assistant.
5. Add your analytics, consent, chat and advertising tags. None are included.
6. Do not delete the WordPress content yet. Pages that exist there but not here (older blog posts, newsletters, holiday list and landing pages) need to be migrated or redirected, or their search traffic will be lost.
7. Redirect /website-development-un-india/ (currently a 404 linked from Case studies) to /case-studies/website-development-un-india/.

Addresses match the current site wherever a page was carried over.
