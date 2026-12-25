#!/usr/bin/env python3
"""Crowdin round trip for the Adeept docs.

Subcommands
-----------
  push        Extract strings, mirror the .pot files to .po, upload sources.
              --with-translations also uploads the catalogues in docs/locales,
              which seeds a brand new Crowdin project.
  pull        Download every target language from Crowdin and rebuild the site
              (docs/build/html/<lang>/).
  status      Translation progress per language.
  translate   Trigger Crowdin machine translation for one language (or all).
  check       Verify crowdin.yml, the token and the CLI can talk to Crowdin.
  install-cli Install the Crowdin CLI (winget / Homebrew / npm).

Why the .pot -> .po mirror
--------------------------
Crowdin maps `%original_file_name%` onto the source file name, and a `.pot`
source would come back named `.pot`, which Sphinx ignores. `extract()` copies
the generated templates to docs/build/i18n-source/*.po first, so the download
side always lands on `locales/<lang>/LC_MESSAGES/*.po`.

Credentials
-----------
  CROWDIN_PROJECT_ID       numeric project id (project > Tools > API)
  CROWDIN_PERSONAL_TOKEN   crowdin.com/settings#api-key
Neither belongs in crowdin.yml or in the repository.
"""

from __future__ import annotations

import argparse
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DOCS = REPO / 'docs'
CONFIG = REPO / 'crowdin.yml'
POT_DIR = DOCS / 'build' / 'gettext'
SRC_DIR = DOCS / 'build' / 'i18n-source'
LANGS = ('zh_CN', 'fr', 'de', 'ru')
TOKEN_ENV = 'CROWDIN_PERSONAL_TOKEN'
ID_ENV = 'CROWDIN_PROJECT_ID'


def say(msg: str) -> None:
    print(f'[i18n] {msg}', flush=True)


def run(cmd: list[str], *, check: bool = True) -> int:
    say('$ ' + ' '.join(cmd))
    proc = subprocess.run(cmd, cwd=REPO)
    if check and proc.returncode:
        sys.exit(proc.returncode)
    return proc.returncode


# --------------------------------------------------------------------- tools

def crowdin_bin() -> str:
    """Path to the Crowdin CLI, or exit with a hint."""
    found = shutil.which('crowdin')
    if found:
        return found
    # winget installs shims here and the fresh PATH is not always inherited.
    local = os.environ.get('LOCALAPPDATA')
    if local:
        for name in ('crowdin.exe', 'crowdin.cmd'):
            candidate = Path(local) / 'Microsoft' / 'WinGet' / 'Links' / name
            if candidate.is_file():
                return str(candidate)
    sys.exit('Crowdin CLI not found. Run:  python docs/i18n.py install-cli')


def cli_major() -> int:
    """Major version of the CLI: `pre-translate` was renamed in 5.x."""
    proc = subprocess.run([crowdin_bin(), '--version'], cwd=REPO,
                          capture_output=True, text=True)
    match = re.search(r'(\d+)\.\d+\.\d+', proc.stdout + proc.stderr)
    return int(match.group(1)) if match else 4


def require_env() -> None:
    missing = [name for name in (TOKEN_ENV, ID_ENV) if not os.environ.get(name)]
    if not missing:
        return
    sys.exit(
        'Missing ' + ' / '.join(missing) + '.\n'
        f'  {ID_ENV}: project > Tools > API in Crowdin\n'
        f'  {TOKEN_ENV}: https://crowdin.com/settings#api-key\n'
        f'  PowerShell:  $env:{missing[0]} = "..."'
    )


# ------------------------------------------------------------------ sphinx side

def extract(sources_only: bool = False) -> None:
    """.pot for every page, a .po mirror for Crowdin, refresh locales/<lang>.

    `sources_only` stops after the mirror. That is what `pull` needs in CI: the
    CLI maps every downloaded file onto a local source file, so the mirror must
    exist even when we are only fetching translations — but the catalogues
    themselves must not be touched before the download overwrites them.
    """
    run([sys.executable, '-m', 'sphinx', '-q', '-b', 'gettext',
         str(DOCS / 'source'), str(POT_DIR)])

    if SRC_DIR.exists():
        shutil.rmtree(SRC_DIR)
    count = 0
    for pot in POT_DIR.rglob('*.pot'):
        target = SRC_DIR / pot.relative_to(POT_DIR).with_suffix('.po')
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(pot.read_text(encoding='utf-8'), encoding='utf-8')
        count += 1
    say(f'mirrored {count} .pot -> {SRC_DIR.relative_to(REPO).as_posix()}')

    if sources_only:
        return

    cmd = [sys.executable, '-m', 'sphinx_intl', 'update',
           '-p', str(POT_DIR), '-d', str(DOCS / 'locales')]
    for lang in LANGS:
        cmd += ['-l', lang]
    run(cmd)


# ------------------------------------------------------------------- commands

def cmd_extract(args) -> None:
    """Only the Sphinx half: .po catalogues refreshed and mirrored for Crowdin.

    Kept separate so CI can generate docs/build/i18n-source and let the
    crowdin/github-action do the upload (the CLI is not installed there).
    `--sources-only` skips the catalogue refresh, which is what `pull` needs.
    """
    extract(sources_only=getattr(args, 'sources_only', False))


def cmd_push(args) -> None:
    require_env()
    extract()
    run([crowdin_bin(), 'upload', 'sources'])
    if args.with_translations:
        run([crowdin_bin(), 'upload', 'translations'])


def cmd_pull(args) -> None:
    require_env()
    # 1. The CLI places each downloaded file next to its local source, so the
    #    docs/build/i18n-source mirror has to exist first.
    extract(sources_only=True)
    # 2. Only one of the two skip flags is allowed (the CLI rejects both), and
    #    skipping untranslated *strings* is the useful one: without it Crowdin
    #    fills untranslated entries with the English source, so fr/de/ru would
    #    look 100% translated and freeze stale English in the catalogues.
    run([crowdin_bin(), 'download', '--skip-untranslated-strings'])
    # 3. Downloaded files only carry translated entries. Re-merging the .pot
    #    puts the untranslated ones back as empty msgstr, so every pull does not
    #    delete them and every push does not have to re-add them.
    extract()
    if not args.no_build:
        run([sys.executable, str(DOCS / 'build_all.py')])


def cmd_status(_args) -> None:
    require_env()
    run([crowdin_bin(), 'status', 'translation'])


def cmd_translate(args) -> None:
    require_env()
    sub = 'auto-translate' if cli_major() >= 5 else 'pre-translate'
    cmd = [crowdin_bin(), sub, *args.extra]
    if not args.extra:
        cmd += ['--method', 'mt']
        if args.language:
            cmd += ['--language', args.language]
    run(cmd)


def cmd_check(_args) -> None:
    if not CONFIG.is_file():
        sys.exit(f'{CONFIG.relative_to(REPO)} is missing')
    say(f'config: {CONFIG.relative_to(REPO)}')
    require_env()
    proc = subprocess.run([crowdin_bin(), '--version'], cwd=REPO,
                          capture_output=True, text=True)
    say((proc.stdout + proc.stderr).strip().splitlines()[0])
    run([crowdin_bin(), 'status', 'translation'])


def cmd_install(_args) -> None:
    system = platform.system().lower()
    if system == 'windows':
        run(['winget', 'install', '--id', 'Crowdin.CrowdinCLI', '-e',
             '--accept-source-agreements', '--accept-package-agreements'],
            check=False)
    elif system == 'darwin':
        run(['brew', 'install', 'crowdin'], check=False)
    else:
        say('Debian/Ubuntu:')
        say('  wget -qO - https://artifacts.crowdin.com/repo/GPG-KEY-crowdin | sudo apt-key add -')
        say('  echo "deb https://artifacts.crowdin.com/repo/deb/ /" | sudo tee /etc/apt/sources.list.d/crowdin.list')
        say('  sudo apt-get update && sudo apt-get install crowdin')
        return
    run([crowdin_bin(), '--version'], check=False)


def main() -> None:
    parser = argparse.ArgumentParser(
        description='Crowdin round trip for docs/locales/*.po')
    sub = parser.add_subparsers(dest='cmd', required=True)

    p_ex = sub.add_parser('extract', help='refresh .po catalogues and mirror them for Crowdin')
    p_ex.add_argument('--sources-only', action='store_true',
                      help='only build the .pot files and the mirror, leave locales/ untouched')
    p_ex.set_defaults(func=cmd_extract)

    p_push = sub.add_parser('push', help='upload source strings (and optionally translations)')
    p_push.add_argument('--with-translations', action='store_true',
                        help='also upload the catalogues already in docs/locales')
    p_push.set_defaults(func=cmd_push)

    p_pull = sub.add_parser('pull', help='download translations and rebuild the site')
    p_pull.add_argument('--no-build', action='store_true', help='skip the HTML rebuild')
    p_pull.set_defaults(func=cmd_pull)

    sub.add_parser('status', help='translation progress per language').set_defaults(func=cmd_status)

    p_tr = sub.add_parser('translate', help='run Crowdin machine translation')
    p_tr.add_argument('-l', '--language', help='single language, e.g. zh-CN (default: all)')
    p_tr.add_argument('extra', nargs='*',
                      help='extra CLI arguments, e.g. -- --engine-id 123')
    p_tr.set_defaults(func=cmd_translate)

    sub.add_parser('check', help='verify config, token and connectivity').set_defaults(func=cmd_check)
    sub.add_parser('install-cli', help='install the Crowdin CLI').set_defaults(func=cmd_install)

    args = parser.parse_args()
    args.func(args)


if __name__ == '__main__':
    main()
