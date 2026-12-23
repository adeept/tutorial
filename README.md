# Adeept Tutorial Online

<img src="docs/source/_static/images/adeept_logo.png" alt="adeept-logo" width="320"/>
<!-- Placeholder logo — replace docs/source/_static/images/adeept_logo.png -->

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

## Layout

```
docs/
  source/
    conf.py              # Sphinx config, brand URLs, extensions
    index.rst            # home page: SKU link + series link + About
    products/
      products.rst       # "By Series", includes the series pages below
      by_sku.rst         # one row per product, sorted by SKU
      raspberry-pi.rst   # Raspberry Pi series card table
      arduino.rst        # Arduino series card table
    about-adeept/
      tutorial.rst       # materials download (materials_download label)
      support.rst        # what to send us, what we cover
      contact.rst        # mailboxes and response time
      about.rst          # what this site is and how it is built
    _static/
      css/               # color-roles.css, custom.css, navigationStyle.css
      js/custom.js       # top nav, footer, copy buttons, zoom, controls, notice
      style/             # extra inline roles pulled in by rst_prolog
      images/            # logo, favicon, cart icon, placeholders
      products/<series>/ # product photos, one file per SKU
    _templates/          # layout.html, breadcrumbs.html, footer.html
  locales/               # gettext .po files for translated builds
```

## Replacing the artwork

Only images need changing — no `.rst` edit is required.

| File | Used for | Suggested size |
| --- | --- | --- |
| `_static/images/adeept_logo.png` | sidebar logo (dark background, `logo_only`) | 640 × 200, transparent |
| `_static/images/adeept_favicon.png` | favicon + announcement panel icon | 256 × 256 |
| `_static/images/cart.png` | purchase icon in every product table | 128 × 128 |
| `_static/images/placeholder_product.png` | stand-in when a photo is missing | 800 × 600 |
| `_static/products/<series>/<SKU>.MAIN.png` | product photo card | 800 × 600, same name |

Brand colours live in `docs/source/_static/css/custom.css` under `:root`
(`--ad-primary`, `--ad-dark`, …) and in `navigationStyle.css`
(`--ad-nav-top`, `--ad-nav-bottom`).

## Adding a product

1. Publish the product tutorial as its own project, slug = lower-case SKU
   (`ADR019` → `adr019`).
2. Add one row to `products/by_sku.rst`.
3. Add one row + image substitution to the matching series page
   (`raspberry-pi.rst` / `arduino.rst`, or a new series file included from
   `products/products.rst`).
4. Drop the photo at `_static/products/<series>/<SKU>.MAIN.png`.

## Configuration to review before publishing

- `conf.py` → `DOCS_SITE_URL` (all cross-project links come from it)
- `conf.py` → `copyright`, `author`
- `_static/js/custom.js` → `CONFIG` block: nav items, store links, YouTube
  handle, announcement text
- `about-adeept/tutorial.rst` → every `REPLACE_...` download URL
- `products/*.rst` → every `:target:` of the purchase icons
