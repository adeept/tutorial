# Translation catalogues

One directory per locale, in the layout Sphinx expects:

```
locales/<lang>/LC_MESSAGES/<docname>.po
```

| Locale | Language | Catalogue |
| --- | --- | --- |
| `en` | English | — source language, nothing to translate |
| `zh_CN` | 简体中文 | yes |
| `fr` | Français | yes |
| `de` | Deutsch | yes |
| `ru` | Русский | yes |

An empty `msgstr` means "not translated yet": the build falls back to the
English source text, so a locale can go live before its catalogue is complete.

## Workflow

```bash
# 1. extract strings and refresh every catalogue (finished translations are kept)
make translations
#    the same thing by hand:
#    sphinx-build -b gettext source build/gettext
#    sphinx-intl update -p build/gettext -l zh_CN -l fr -l de -l ru

# 2. translate the msgstr entries in locales/<lang>/LC_MESSAGES/*.po

# 3. build every locale into build/html/<lang>/
python build_all.py
```

`make translations` marks new or edited English strings as fuzzy. Review those
entries and delete the `#, fuzzy` line once the translation is updated —
otherwise the page keeps showing the English text.

## Rules for translators

- Keep inline markup intact: `:ref:`…` and <target>``, `:red:`…``, `**strong**`,
  link URLs, `|substitutions|` and directives such as `.. note::` / `.. tip::`.
- Product names, SKUs (`ADR019`, `ADA031`) and the Adeept brand stay as they are.
- The UI shell — top navigation, footer, announcement panel, tooltips, copy
  button — is not in these files. Those strings live in
  `source/_static/js/custom.js` under `STRINGS`, one table per locale.
- `index.po` is already translated in all four locales; it is the reference for
  tone and terminology.
