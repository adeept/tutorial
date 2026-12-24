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

.PHONY: help Makefile all-langs translations serve

# One output directory per language: build/html/<lang>/
all-langs:
	@$(PYTHON) build_all.py

# Refresh the .po catalogues from the current sources. Finished translations
# are kept; new and changed strings are marked for review.
translations:
	@$(SPHINXBUILD) -b gettext "$(SOURCEDIR)" "$(BUILDDIR)/gettext"
	@sphinx-intl update -p "$(BUILDDIR)/gettext" $(addprefix -l ,$(LANGS))

# Build for localhost (switcher points at 127.0.0.1) and serve build/html.
serve:
	@$(PYTHON) serve.py

# Catch-all target: route all unknown targets to Sphinx using the new
# "make mode" option.  $(O) is meant as a shortcut for $(SPHINXOPTS).
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
