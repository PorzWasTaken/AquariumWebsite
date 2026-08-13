# Bangsaen Aquarium Guide

An informational, portfolio-style website about the public aquarium at the
**Institute of Marine Science, Burapha University** (widely known as the
**Bangsaen Aquarium**) in Bangsaen, Chonburi, Thailand. It covers the kinds
of marine species found there, how they behave, general visitor information,
and marine conservation.

This is an **independent, unofficial** site built as a portfolio/demo
project. It is not affiliated with Burapha University or the Institute of
Marine Science. For authoritative, current information, see the
[official Institute of Marine Science website](https://www.buu.ac.th/en/marine-science-institute/).

## What's here

- **Home** (`index.html`) — intro to the aquarium and links into the rest of the site.
- **Species Directory** (`species/index.html`) — 10 marine species, each with its own detail page covering appearance, habitat, diet, behavior, and facts.
- **About & Visitor Info** (`about.html`) — what the aquarium is, its general location, and visitor details.
- **Conservation & Education** (`conservation.html`) — marine conservation issues facing the Gulf of Thailand and what visitors can do.
- **Contact & Location** (`contact.html`) — address area and an embedded map.

## Tech stack

Plain HTML/CSS/JS — no framework, no backend, no database. The only
"build step" is a small, dependency-free Python script
(`scripts/build.py`, standard library only) that renders the shared
header/nav/footer and the species pages from data, so nav markup and
species content aren't hand-duplicated across files.

```
data/species.json      Single source of truth for all species content
templates/layout.html  Shared page shell (head, nav, footer) with {{PLACEHOLDER}} slots
content/*.html         Hand-written body content for the static pages (home, about, etc.)
scripts/build.py       Renders templates + content + species.json into the final HTML files
css/style.css          One stylesheet for the whole site (mobile-first, responsive)
js/main.js             Mobile nav toggle + client-side species search filter (progressive enhancement)
images/                Hero photos + one photo per species, committed in-repo (not hotlinked)
images/CREDITS.md      Source URL + license for every image in images/
index.html, about.html,
conservation.html,
contact.html,
species/*.html          Generated output — committed so the site works with zero build step
```

## Running / previewing locally

No build step is required to preview the site — the generated HTML files
are committed. From the repo root, serve the directory with any static file
server, for example:

```sh
python3 -m http.server 8000
# then open http://localhost:8000/
```

### Editing content

- **To add, remove, or edit a species:** edit `data/species.json`, then
  regenerate the HTML:

  ```sh
  python3 scripts/build.py
  ```

  This rewrites `species/index.html` and every `species/<slug>.html` page,
  plus `index.html`, `about.html`, `conservation.html`, and `contact.html`
  (all pages go through the same shared layout, so nav/footer edits in
  `templates/layout.html` only need to happen in one place).

- **To edit the text of a static page** (home, about, conservation,
  contact), edit the matching file in `content/` and re-run the build
  script.

- **To change global styling**, edit `css/style.css` directly — no
  rebuild needed.

No Node.js, npm, or other package manager is required anywhere in this
project — only Python 3 (standard library only) for the optional rebuild
step.

## On species accuracy

Species content (appearance, habitat, diet, behavior, facts) is researched
for general biological accuracy from well-documented sources on each
species. The Institute's **exact, current exhibit roster was not
independently verified** — species included here were selected because they
are genuinely native to the Gulf of Thailand and/or commonly exhibited in
Southeast Asian public aquariums (as noted on the About page and on each
species page's "About this entry" note). Treat the species list as
representative and well-researched, not as a confirmed inventory of what's
on display at any given time.

Each species page and directory card shows a real photo (sourced from
Wikimedia Commons, preferring public-domain/CC0 images and falling back to
CC BY / CC BY-SA with attribution where no PD/CC0 photo of that exact
species was available). See `images/CREDITS.md` for the source URL and
license of every image, including the two home-page hero photos.

## Placeholder / unverified visitor-info fields

The following are **explicitly marked as unverified in the site itself**
(see the yellow "verify before publishing" notices on `about.html` and
`contact.html`) and must be confirmed against the official Institute before
being treated as fact:

- **Hours of operation** — a commonly reported range (daily except Mondays,
  ~9:00 AM–4:00 PM) is shown, sourced from third-party travel sites, not the
  Institute directly.
- **Admission pricing** — a reported range for local/foreign and
  adult/child rates is shown, again sourced from third-party travel sites.
- **Phone number** — deliberately **not published**. Numbers found via
  third-party directories could not be confirmed as current, so the site
  links to the official Institute website's contact channel instead of
  printing a number that might be wrong.
- **Map pin** — the embedded OpenStreetMap marker is an approximate
  location on the Burapha University Bangsaen campus, not a verified exact
  entrance/parking point.

## Continuous integration

`.github/workflows/ci.yml` runs on every push/PR and checks the two things
most likely to drift in a generated static site:

1. Re-runs `python3 scripts/build.py` and fails if the regenerated HTML
   differs from what's committed (i.e. someone edited `data/species.json`,
   `templates/`, or `content/` without rebuilding).
2. Validates that `data/species.json` has at least 6 entries and that every
   entry has the required fields (including at least one behavior note and
   one fact) with no duplicate slugs.

## Deploying (e.g. GitHub Pages)

Since the generated HTML is committed at the repo root, this repo can be
served as-is from GitHub Pages (Settings → Pages → Deploy from branch →
`main` / root) with no build step. If you edit `data/species.json` or
anything in `templates/` or `content/`, run `python3 scripts/build.py` and
commit the regenerated output before deploying.
