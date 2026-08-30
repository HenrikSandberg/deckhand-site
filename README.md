# MTG Spellbook — website

The marketing, support and privacy pages for the MTG Spellbook app, served by
GitHub Pages.

**Live at:** https://henriksandberg.github.io/mtg-spellbook-site/

The app source lives in a separate, private repository. This repo contains only
the website.

## Layout

```text
index.html      Landing page — hero, screenshots, feature list
support.html    Support contact and FAQ  (App Store "Support URL")
privacy.html    Privacy policy           (App Store "Privacy Policy URL")
css/style.css   All styling, no framework or build step
img/            App icon and App Store screenshots (WebP)
```

There is no build step. Edit the HTML, commit, push — Pages redeploys in about
a minute.

## Editing

**Changing the support email** — it appears in a handful of places across the
three pages. Replace all of them at once:

```bash
grep -rl 'support@getspellbook.app' . | xargs sed -i '' 's/support@spellbook\.example/YOUR@ADDRESS/g'
```

**Adding the App Store link once the app is live** — in `index.html`, find the
`<span class="btn btn-primary">Coming soon to the App Store</span>` line. The
HTML comment directly above it has the replacement markup ready to fill in.

**Swapping screenshots** — drop new files in `img/` and update the `src` in
`index.html`. Source PNGs were converted with:

```bash
cwebp -q 82 -resize 800 0 iphone-shot.png -o img/iphone-shot.webp
```

## Previewing locally

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Custom domain

To move the site to your own domain, add a `CNAME` file containing just the
domain name, set the DNS records at your registrar, then enable the domain
under *Settings → Pages* in this repo. All internal links are relative, so they
keep working at either address.
