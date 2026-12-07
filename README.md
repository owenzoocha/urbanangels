# Urban Angels Llanharan: website preview

Preview: https://owenzoocha.github.io/urbanangels/

Static HTML/CSS/JS with no build step. Five pages: Home, Services & prices, Our team, Reviews, Visit us. Plus a 404 page, `sitemap.xml` and `robots.txt`.

## Host it on GitHub Pages
1. Create a new repository and upload everything in this folder, with `index.html` at the root.
2. Go to **Settings → Pages → Build and deployment**, set **Source: Deploy from a branch**, pick `main` and `/ (root)`, then save.
3. After a minute or so the site is live at `https://<your-username>.github.io/<repo-name>/`.

All links are relative, so the site works from a sub-folder URL.

## Light / dark mode
- Dark is the default. The sun/moon button in the header switches between them, and the choice is remembered in the browser (`localStorage`).
- Colours are CSS variables at the top of `css/styles.css`. The `[data-theme="light"]` block overrides them.

## Before going live on the real domain
- [ ] **Remove** `<meta name="robots" content="noindex, nofollow">` from every page. It stops Google indexing the temporary preview.
- [ ] Check the canonical URLs, sitemap and structured data use the final domain (`https://www.urbanangelsllanharan.co.uk`).
- [ ] Replace the placeholder images in `assets/images/` with real work and team photos, keeping the same filenames, and delete the `.ph-tag` "Placeholder" labels.
- [ ] Fill in anything marked **[confirm]**: opening hours (also add them to `openingHoursSpecification` in the JSON-LD), parking, access, cancellation policy, and the Google review score.
- [ ] Add the Google "write a review" link on `reviews.html` (search for `href="#"`).
- [ ] Optionally self-host the Barlow Condensed and Inter fonts for speed.
- [ ] Link the site from the Google Business Profile, and fix the Booksy postcode (CF72 9HR → CF72 9RH).

## Files
```
index.html  services.html  team.html  reviews.html  visit.html  404.html
css/styles.css     all styles and theme tokens
js/site.js         theme toggle + mobile menu
assets/logo.svg  assets/logo-light.svg  assets/favicon.svg
assets/images/     placeholder imagery
sitemap.xml  robots.txt  .nojekyll
```
