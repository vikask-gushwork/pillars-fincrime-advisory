# Pillars FinCrime Advisory website

Static site. No framework, no build dependencies beyond Python 3.

## Edit and rebuild
- Copy for every page lives in `build/content.py`; templates in `build/build.py`.
- Run `python3 build/build.py` to regenerate all pages, `sitemap.xml` and `robots.txt`.
- Styles: `assets/css/site.css`. Behaviour: `assets/js/site.js`.
- Preview: `python3 -m http.server 8931` then open http://127.0.0.1:8931

All 16 service pages live under `/services/<slug>` (built to `services/<slug>/index.html`), with an index at `/services`. The six featured services are in `build/content.py`, the other ten in `build/content_more.py`; `NAV_ORDER` in that file sets the menu order. The build writes 301 redirects into `vercel.json` from each old root URL (e.g. `/fraud-risk-management`) to its `/services/...` page, so existing search rankings carry over.

## Before launch
1. **Leads go to the Gushwork leads dashboard.** Every page loads `https://file-host.link/scripts/leads.js` with `data-environment="prod"` in `<head>` (set in `build/build.py`). Both forms are tagged `data-request-type="contact"`; titles are "Book a free consultation" and "Readiness check". `site.js` validates first, so incomplete submissions are never sent, then shows the success state when leads.js fires `gw-leads:submitted` (or an error with phone/email after 15s). Selected service chips arrive as one field, `services_needed`; the readiness score arrives as `readiness_result`.
   - Confirm the new domain is set up in Gushwork before go-live, then submit one test lead from the live site and check every field appears. Debug with `window.enable_gw_script_logs = true` in the console (lines start with `[GWLS]`).
   - Only if the leads.js tag is removed: `CONFIG.formEndpoint` in `assets/js/site.js` is used, else forms open the visitor's email app.
2. **Testimonials.** The three quotes are carried over from the old site and look like placeholders. Replace them in `build/content.py` (`TESTIMONIALS`) with real client quotes.
3. **Founder headshot.** Add a photo of Joshua Douglas and swap it into the founder card (search `TODO(client)` in `build/build.py`).

Optional: add Google Tag Manager; the site already pushes `lead_submit` and `readiness_complete` events to `dataLayer`.
