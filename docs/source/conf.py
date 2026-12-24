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

DOCS_SITE_URL = 'https://https://docs.adeept.com/en/latest/'
PROJECTS_URL = DOCS_SITE_URL + 'projects/%s/en/latest/'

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
html_logo = "_static/images/adeept_logo.png"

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
# Sphinx gettext workflow: `make gettext`, translate the .po files under
# docs/locales/<lang>/LC_MESSAGES/, then build with `-D language=<lang>`.

language = 'en'
locale_dirs = ['../locales/']
gettext_compact = False
gettext_uuid = True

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
# :Adeept:`ADR019 <adr019>` renders as a link to PROJECTS_URL % "adr019".

extlinks = {
    "Adeept": (
        PROJECTS_URL, None
    )
}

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


def setup(app):
    app.add_role("combo", combined_class_role)
