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
#    sphinx-intl update -p build/gettext -d locales -l zh_CN -l fr -l de -l ru

# 2. translate the msgstr entries in locales/<lang>/LC_MESSAGES/*.po

# 3. build every locale into build/html/<lang>/
python build_all.py
```

`make translations` marks new or edited English strings as fuzzy. Review those
entries and delete the `#, fuzzy` line once the translation is updated —
otherwise the page keeps showing the English text.

## Workflow with Crowdin

`crowdin.yml` maps every `docs/build/i18n-source/**/*.po` (the `.pot` templates
mirrored by `docs/i18n.py`) to a Crowdin file whose translation is written back
to `docs/locales/<lang>/LC_MESSAGES/**/*.po`. One command wraps the whole loop:

```powershell
python docs/i18n.py install-cli     # once: winget / brew / apt
$env:CROWDIN_PROJECT_ID     = "123456"        # project > Tools > API
$env:CROWDIN_PERSONAL_TOKEN = "..."           # crowdin.com/settings#api-key
python docs/i18n.py check                     # config + token + connectivity
python docs/i18n.py push --with-translations  # first run: seed source + current zh_CN
python docs/i18n.py push                      # later runs: source strings only
python docs/i18n.py translate -l zh-CN        # machine-translate one language
python docs/i18n.py pull                      # download translations + rebuild all locales
python docs/i18n.py status                    # completion per language
```

`make i18n-push` / `i18n-pull` / `i18n-status` / `i18n-translate L=de` do the
same where `make` is available. In CI, `.github/workflows/i18n-pull.yml` runs
`pull`, validates every `.po` with `msgfmt -c`, then commits to `main`.

Why the `.pot -> .po` mirror: the `%original_file_name%` placeholder takes the
name of the source file, so a `.pot` source would come back as `.pot` and Sphinx
would ignore it. `push` therefore copies `docs/build/gettext/*.pot` to
`docs/build/i18n-source/*.po` before uploading.

Machine translation needs two project-level settings on Crowdin: the target
languages must exist (Chinese Simplified, French, German, Russian — Crowdin
calls them `zh-CN`, `fr`, `de`, `ru`) and an MT engine must be connected under
**Settings → Machine Translation**. `translate` then pre-fills untranslated
strings; `pull` brings the results down.

Three things to keep in mind:

- `pull` overwrites the local `.po` files. A hand edit that was not pushed to
  Crowdin is lost — push before pulling. The GitHub workflow does the same, so
  do not edit `.po` files while a tag run is in flight.
- Machine translation mangles Sphinx markup. Put `:ref:`…``, ```code```,
  `|substitutions|`, URLs and SKUs into the project **Glossary**, and review the
  MT output before a language goes live.
- The UI shell (`source/_static/js/custom.js` → `STRINGS`) is JavaScript, not
  gettext: Crowdin never sees it and it stays manual.

## Rules for translators

- Keep inline markup intact: `:ref:`…` and <target>``, `:red:`…``, `**strong**`,
  link URLs, `|substitutions|` and directives such as `.. note::` / `.. tip::`.
- In CJK text, put a space on the outside of `**strong**` when it touches a
  Chinese character: write `都是 **独立的文档项目**，`, not `都是**独立的文档项目**，`.
  docutils only recognises a bold/italic marker when the character before it is
  whitespace or ASCII punctuation, so without the space the asterisks are
  printed literally on the page.
- Product names, SKUs (`ADR019`, `ADA031`) and the Adeept brand stay as they are.
  Do not translate the placeholder ids (`RPI_PLACEHOLDER`, `ADR019.MAIN`,
  `ARDUINO_PLACEHOLDER`, …) or the e-mail / URL entries — they are internal
  references and must keep their English form.
- The UI shell — top navigation, footer, announcement panel, tooltips, copy
  button — is not in these files. Those strings live in
  `source/_static/js/custom.js` under `STRINGS`, one table per locale.
- `zh_CN` is translated page by page (all body pages done); `fr` / `de` / `ru`
  currently translate only `index.po` and fall back to English elsewhere.
- `index.po` is already translated in all four locales; it is the reference for
  tone and terminology.
