# Adeept Tutorial Online

<img src="docs/source/_static/images/logo.png" alt="adeept-logo" width="320"/>
<!-- Placeholder logo — replace docs/source/_static/images/logo.png -->

Top-level documentation site for Adeept product tutorials.
Each product tutorial is a **separate** Read the Docs project served from
`/projects/<sku>/`; this repository only holds the navigation, the SKU index
and the support pages.

## Build locally

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r docs/requirements.txt
sphinx-build -b html docs/source docs/build/html
```

Open `docs/build/html/index.html`. On Windows, `docs\make.bat html` works too.

## Languages

The site is built once per language straight from the same sources:

| Code | Language |
| --- | --- |
| `en` | English — source language, default |
| `zh_CN` | 简体中文 |
| `fr` | Français |
| `de` | Deutsch |
| `ru` | Русский |

```bash
python docs/build_all.py        # every locale -> docs/build/html/<lang>/
python docs/build_all.py -l zh_CN ru
python docs/serve.py            # build + preview on http://127.0.0.1:8000/
```

The switcher is path-based: it swaps the language segment of the current URL
(`/zh_CN/products/x.html` → `/de/products/x.html`) and keeps the page, so it
works on localhost, over `file://` and under any `/<lang>/…` deployment. Keep
the locale directories side by side in one site root. `LANGUAGE_SWITCH_URL` in
`docs/source/conf.py` is only the fallback for hosts where the URL has no
language segment (for example one project per language).

Adding a language: append it to `LANGUAGES` in `conf.py`, add a `STRINGS.<code>`
table in `_static/js/custom.js`, run `make translations`, then build. Full
workflow and translator rules: `docs/locales/README.md`.

Anything not translated yet falls back to English, so a locale can ship with a
partial catalogue.

## Layout

```
docs/
  source/
    conf.py              # Sphinx config, brand URLs, extensions, LANGUAGES
    index.rst            # home page: SKU link + series link + About
    products/
      products.rst       # "By Series", includes the series pages below
      by_sku.rst         # one row per product, sorted by SKU
      raspberry-pi.rst   # Raspberry Pi: expansion, control, kits, robots
      arduino.rst        # Arduino: control, robots, kits
      esp32.rst          # ESP32: control, expansion, robots, kits
    about-adeept/
      tutorial.rst       # materials download (materials_download label)
      support.rst        # what to send us, what we cover
      contact.rst        # mailboxes and response time
      about.rst          # what this site is and how it is built
      app.rst            # mobile app download links / QR codes (app_download)
    _static/
      css/               # color-roles.css, custom.css, navigationStyle.css
      js/custom.js       # nav + language menu, sidebar tutorial list, footer, copy, zoom
      style/             # extra inline roles pulled in by rst_prolog
      images/            # logo, favicon, cart icon, placeholders
      products/<series>/ # product photos, one file per SKU
    _templates/          # layout.html (injects language data), breadcrumbs, footer
  locales/<lang>/LC_MESSAGES/*.po   # translated page text
  build_all.py           # build every locale
  serve.py               # local preview with a working language menu
  i18n.py                # Crowdin round trip (push / pull / status / translate)
crowdin.yml              # po -> Crowdin mapping (commit it, no secrets inside)
```


## Replacing the artwork

Only images need changing — no `.rst` edit is required.

| File | Used for | Suggested size |
| --- | --- | --- |
| `_static/images/logo.png` | sidebar logo (dark background, `logo_only`; displayed at max 120 px wide) | 360 × 300, transparent |
| `_static/images/adeept_favicon.png` | favicon + announcement panel icon | 256 × 256 |
| `_static/images/placeholder_product.png` | stand-in when a photo is missing, and for empty categories | 800 × 600 |
| `_static/products/<series>/<SKU>.MAIN.png` | product photo card | 800 × 600, same name |

Brand colours live in `docs/source/_static/css/custom.css` under `:root`
(`--ad-primary`, `--ad-dark`, …) and in `navigationStyle.css`
(`--ad-nav-top`, `--ad-nav-bottom`).

## Adding a product

1. Build and publish the product tutorial as its own Read the Docs project,
   slug = lower-case SKU (`ADR019` → `adr019`), and make sure it has built at
   least once.
2. Attach that project on Read the Docs: main project → **Admin → Subprojects →
   Add subproject**. This is what makes `docs.adeept.com/projects/<sku>/`
   resolve; the entry links 404 until the subproject exists and has a build.
   Subproject builds never trigger a main-project rebuild, and the reverse.
   For a translated tutorial, add the language to that subproject as well.
3. Append `(SKU, short label)` to `conf.py` → `TUTORIALS` (sidebar "Tutorial").
4. Add one row to `products/by_sku.rst`.
5. Add one row + image substitution to the matching category of the series page
   (`raspberry-pi.rst` / `arduino.rst` / `esp32.rst`, or a new series file
   included from `products/products.rst`). Replace the `*Coming soon*`
   placeholder row when the category gets its first product.
6. Drop the photo at `_static/products/<series>/<SKU>.MAIN.png`.
7. Add the download folder row to `about-adeept/tutorial.rst`, plus a prefix
   bullet if the SKU uses a new one (`ADRxxx` / `ADMxxx` / `ADAxxx`).

Steps 3–7 need a main-project rebuild; step 1–2 are Read the Docs settings.

## Configuration to review before publishing

- `conf.py` → `DOCS_SITE_ROOT` (all cross-project and tutorial links come from it)
- `conf.py` → `copyright`, `author`
- `conf.py` → `TUTORIALS` (`(SKU, short label)` pairs under the sidebar
  "Tutorial" heading, rendered as `SKU-label` so each line stays one row; keep
  in sync with `products/by_sku.rst`)
- `conf.py` → `LANGUAGES`, `LANGUAGE_SWITCH_URL` (languages offered + where the
  switcher sends people)
- `_static/js/custom.js` → `STRINGS` (UI text per locale) and the `CONFIG`
  block: nav items, store links, YouTube handle
- `about-adeept/tutorial.rst` → every `REPLACE_...` download URL
- `about-adeept/app.rst` → `REPLACE_ANDROID_PACKAGE`, `REPLACE_APPLE_APP_ID` and
  the two QR placeholders (page is live, store entries still to be filled in)
- `crowdin.yml` → source / translation patterns. The project id and the API
  token come from `CROWDIN_PROJECT_ID` / `CROWDIN_PERSONAL_TOKEN`, never from
  the file.
