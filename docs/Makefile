# Minimal makefile for Sphinx documentation
#

# You can set these variables from the command line, and also
# from the environment for the first two.
SPHINXOPTS    ?=
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = source
BUILDDIR      = build

# Locales used by `make all-langs` and `make translations`.
LANGS  = en zh_CN fr de ru
PYTHON ?= python

# Put it first so that "make" without argument is like "make help".
help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help Makefile all-langs translations serve i18n-push i18n-seed i18n-pull i18n-status i18n-translate

# One output directory per language: build/html/<lang>/
all-langs:
	@$(PYTHON) build_all.py

# Refresh the .po catalogues from the current sources. Finished translations
# are kept; new and changed strings are marked for review.
translations:
	@$(SPHINXBUILD) -b gettext "$(SOURCEDIR)" "$(BUILDDIR)/gettext"
	@sphinx-intl update -p "$(BUILDDIR)/gettext" -d locales $(addprefix -l ,$(LANGS))

# Build for localhost (switcher points at 127.0.0.1) and serve build/html.
serve:
	@$(PYTHON) serve.py

# Crowdin round trip (needs CROWDIN_PROJECT_ID + CROWDIN_PERSONAL_TOKEN,
# see locales/README.md).
i18n-push:
	@$(PYTHON) i18n.py push

# First run only: also upload the translations already sitting in locales/.
i18n-seed:
	@$(PYTHON) i18n.py push --with-translations

i18n-pull:
	@$(PYTHON) i18n.py pull

i18n-status:
	@$(PYTHON) i18n.py status

# Machine-translate one language, e.g. make i18n-translate L=zh-CN
i18n-translate:
	@$(PYTHON) i18n.py translate -l $(L)

# Catch-all target: route all unknown targets to Sphinx using the new
# "make mode" option.  $(O) is meant as a shortcut for $(SPHINXOPTS).
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
