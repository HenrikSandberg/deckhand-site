# Deckhand — website

The marketing, support and privacy pages for the Deckhand app, served by
GitHub Pages.

**Live at:** https://henriksandberg.github.io/deckhand-site/

The app source lives in a separate, private repository. This repo contains only
the website.

## Layout

```text
index.html      Landing page — hero, screenshots, feature list
guide.html      User guide — how every part of the app works
support.html    FAQ and the bug-report form   (App Store "Support URL")
privacy.html    Privacy policy                (App Store "Privacy Policy URL")
css/style.css   All styling, no framework or build step
js/support.js   Sends the support form to the Worker
img/            App icon and App Store screenshots (WebP)
worker/         Cloudflare Worker that turns form reports into GitHub issues
```

There is no build step. Edit the HTML, commit, push — Pages redeploys in about
a minute.

## Bug reports become GitHub issues

The form on `support.html` posts to the `deckhand-support` Cloudflare Worker
(`worker/`), which files an issue in the private `HenrikSandberg/Deckhand`
repository with the label `from-website` plus `bug`, `enhancement` or
`question`. The reporter's email, if given, is never put in the issue; it is
kept in Workers KV (EU) for 180 days so you can reply. Spam protection is
Cloudflare Turnstile, a honeypot field, and 5 reports per IP per hour.

Setup, secrets and deployment are in [`worker/README.md`](worker/README.md).
The Worker must be deployed and its two secrets set before the form works;
until then it answers with a "couldn't reach the server" message.

## Editing

**Adding the App Store link once the app is live** — in `index.html`, find the
`<span class="btn btn-primary">Coming soon to the App Store</span>` line. The
HTML comment directly above it has the replacement markup ready to fill in.

**Swapping screenshots** — the App Store renders live in the app repository under
`Design/app-store-screenshots/`. Convert with:

```bash
cwebp -q 82 -resize 600 0 iphone-6.9-1320-1.png -o img/iphone-1-decks.webp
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
