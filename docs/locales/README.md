# Translation sources
#
# Sphinx gettext workflow:
#
#   sphinx-build -b gettext docs/source docs/build/gettext
#   sphinx-intl update -p docs/build/gettext -l zh_CN
#   ... translate docs/locales/zh_CN/LC_MESSAGES/*.po ...
#   sphinx-build -b html -D language=zh_CN docs/source docs/build/html-zh
#
# Files land here as <lang>/LC_MESSAGES/<docname>.po.
