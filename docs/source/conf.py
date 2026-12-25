# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import pathlib
import sys
from datetime import date

sys.path.insert(0, pathlib.Path(__file__).parents[2].resolve().as_posix())

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Adeept Docs'
copyright = f'2014-{date.today().year}, Adeept.com All Rights Reserved.'
author = 'Adeept'
release = 'v1.0.0'
version = 'v1.0.0'

# -- Site URLs ---------------------------------------------------------------
# Point these at the final deployment once the domain is fixed. Every
# "go to the product tutorial" link on this site is built from them, and each
# product tutorial is its own Read the Docs project: /projects/<sku>/en/latest/

DOCS_SITE_ROOT = 'https://docs.adeept.com/'
DOCS_SITE_URL = DOCS_SITE_ROOT + 'en/latest/'
# /projects/<sku>/en/latest/ — built from the site root, not from DOCS_SITE_URL,
# which already contains en/latest/.
# The language segment is Read the Docs' *URL* code, not Sphinx's locale name:
# a project configured as zh_CN is served at /zh-cn/ and the underscore form
# 301s, so every link built here uses the dash form.
PROJECTS_URL = DOCS_SITE_ROOT + 'projects/%s/%s/latest/'


def rtd_lang(language):
    """Sphinx locale name ('zh_CN') -> Read the Docs URL code ('zh-cn')."""
    return (language or 'en').replace('_', '-').lower()


def project_url(sku, language):
    """Public URL of one product tutorial project, in one language."""
    return PROJECTS_URL % (sku.lower(), rtd_lang(language))

# Sidebar "Tutorial" entries: (SKU, short label). The label stays one word so
# every menu line fits on one row — the SKU is what customers read on the box.
# Each entry is a separate documentation project under PROJECTS_URL; keep the
# list in sync with products/by_sku.rst.
TUTORIALS = [
    ('ADR015', 'Metal'),
    ('ADR019', 'PiCar'),
    ('ADM133', 'HAT'),
    ('ADA010', 'Mega'),
    ('ADA031', 'Arm'),
]

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx.ext.duration",
    "sphinx.ext.doctest",
    "sphinx.ext.extlinks",
    "sphinx.ext.intersphinx",
    "sphinx.ext.autosectionlabel",
    # Enable after setting a GA4 measurement id:
    # "sphinxcontrib.googleanalytics",
]

# googleanalytics_id = "G-XXXXXXXXXX"

autosectionlabel_prefix_document = True

source_suffix = {
    '.rst': 'restructuredtext',
}

templates_path = ['_templates']
exclude_patterns = []
suppress_warnings = ['autosectionlabel.*']


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_static_path = ['_static']

# Placeholder artwork: drop your own files in with the same names.
html_favicon = "_static/images/adeept_favicon.png"
html_logo = "_static/images/logo.png"

html_theme = 'sphinx_rtd_theme'
html_theme_options = {
    'collapse_navigation': False,
    'logo_only': True,
    'navigation_depth': -1,
    'includehidden': True,
    'flyout_display': 'hidden',
    'version_selector': True,
    'prev_next_buttons_location': 'both',
    'style_external_links': True,
}

html_show_sourcelink = False

# -- Multi-language docs -----------------------------------------------------
# English is the source language and the default. The other four languages are
# built from the same sources with the gettext catalogues in docs/locales/.
#
#   python docs/build_all.py            # every language -> docs/build/html/<lang>/
#   sphinx-build -D language=fr ...     # one language, by hand
#
# Strings that have no translation yet simply fall back to English, so a locale
# can be shipped before its catalogue is complete.

LANGUAGES = [
    ('en', 'English'),
    ('zh_CN', '简体中文'),
    ('fr', 'Français'),
    ('de', 'Deutsch'),
    ('ru', 'Русский'),
]

# ADEEPT_LANGUAGE lets build_all.py build one locale per invocation; an explicit
# `-D language=...` (what Read the Docs passes for a translation project) wins.
language = os.environ.get('ADEEPT_LANGUAGE', 'en')

locale_dirs = ['../locales/']
gettext_compact = False

# Target of the language switcher. Read by custom.js; {lang} and {page} are
# replaced at runtime. Point it at the local build when previewing:
#   $env:ADEEPT_LANGUAGE_SWITCH_URL = 'http://127.0.0.1:8000/{lang}/{page}'
LANGUAGE_SWITCH_URL = os.environ.get(
    'ADEEPT_LANGUAGE_SWITCH_URL',
    'https://docs.adeept.com/{lang}/latest/{page}',
)

# -- Prolog: reusable inline roles shared by every page ----------------------

rst_prolog = """
.. include:: <s5defs.txt>
.. include:: /_static/style/custom-style.txt
"""

variables_to_export = [
    "project",
    "copyright",
    "version",
]
frozen_locals = dict(locals())
prolog = "\n".join(
    map(lambda x: f".. |{x}| replace:: {frozen_locals[x]}",
        variables_to_export)
)
# rst_prolog = rst_prolog + prolog
del frozen_locals

# -- Static assets -----------------------------------------------------------
# Served from this project, so a local build looks exactly like the site.

html_css_files = [
    'css/color-roles.css',
    'css/custom.css',
    'css/navigationStyle.css',
]

html_js_files = [
    'js/custom.js',
]

# -- Cross-project linking ---------------------------------------------------
# :Adeept:`ADR019 <adr019>` renders as a link inside the current language's
# project namespace. The language is only known once `-D language=...` has been
# applied (Read the Docs passes it for a translation project), so the URL
# pattern is rewritten on config-inited instead of being fixed here.

extlinks = {}


def set_extlinks(app, config):
    config.extlinks["Adeept"] = (
        DOCS_SITE_ROOT + 'projects/%s/' + rtd_lang(config.language) + '/latest/',
        None,
    )

html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "/")

intersphinx_mapping = {
    # "adr019": ("https://docs.adeept.com/projects/adr019/en/latest/", None),
}
intersphinx_disabled_reftypes = ["*"]


# -- Custom roles ------------------------------------------------------------
# :combo:`class-a class-b:text` wraps text in a span with those CSS classes.

from docutils import nodes


def combined_class_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    try:
        class_names, content_text = text.split(':', 1)
        classes = class_names.strip().split()
        node = nodes.inline(text=content_text.strip(), classes=classes)
        return [node], []
    except ValueError:
        msg = inliner.reporter.error(
            'The "combo" role requires a "class_names:text" format.',
            line=lineno)
        prb = inliner.problematic(rawtext, rawtext, msg)
        return [prb], [msg]


def inject_site_data(app, pagename, templatename, context, doctree):
    """Hand the language list to the templates (and from there to custom.js)."""
    context['site_data'] = {
        'lang': app.config.language or 'en',
        'languages': [
            {'code': code, 'name': name} for code, name in LANGUAGES
        ],
        'switch_url': LANGUAGE_SWITCH_URL,
        'page': pagename + '.html',
        'tutorials': [
            {
                'sku': sku,
                'label': label,
                'href': project_url(sku, app.config.language),
            }
            for sku, label in TUTORIALS
        ],
    }


def setup(app):
    app.add_role("combo", combined_class_role)
    app.connect('config-inited', set_extlinks)
    app.connect('html-page-context', inject_site_data)
