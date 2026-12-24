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

`docs/serve.py` points the language switcher at localhost, so the menu can be
clicked through. A deployed build puts each locale under `/<lang>/` — the
switcher target is `LANGUAGE_SWITCH_URL` in `docs/source/conf.py`
(`https://docs.adeept.com/{lang}/latest/{page}` by default).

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
    _static/
      css/               # color-roles.css, custom.css, navigationStyle.css
      js/custom.js       # top nav + language menu, footer, copy, zoom, notice
      style/             # extra inline roles pulled in by rst_prolog
      images/            # logo, favicon, cart icon, placeholders
      products/<series>/ # product photos, one file per SKU
    _templates/          # layout.html (injects language data), breadcrumbs, footer
  locales/<lang>/LC_MESSAGES/*.po   # translated page text
  build_all.py           # build every locale
  serve.py               # local preview with a working language menu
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

1. Publish the product tutorial as its own project, slug = lower-case SKU
   (`ADR019` → `adr019`).
2. Add one row to `products/by_sku.rst`.
3. Add one row + image substitution to the matching category of the series page
   (`raspberry-pi.rst` / `arduino.rst` / `esp32.rst`, or a new series file
   included from `products/products.rst`). Replace the `*Coming soon*`
   placeholder row when the category gets its first product.
4. Drop the photo at `_static/products/<series>/<SKU>.MAIN.png`.

## Configuration to review before publishing

- `conf.py` → `DOCS_SITE_URL` (all cross-project links come from it)
- `conf.py` → `copyright`, `author`
- `conf.py` → `LANGUAGES`, `LANGUAGE_SWITCH_URL` (languages offered + where the
  switcher sends people)
- `_static/js/custom.js` → `STRINGS` (UI text per locale) and the `CONFIG`
  block: nav items, store links, YouTube handle
- `about-adeept/tutorial.rst` → every `REPLACE_...` download URL
