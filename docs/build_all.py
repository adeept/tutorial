#!/usr/bin/env python3
"""Build the Adeept docs once per language.

Every locale gets its own output directory, so the whole site can be served
straight from docs/build/html/ with /<lang>/ as the top-level path:

    docs/build/html/en/index.html
    docs/build/html/zh_CN/index.html
    docs/build/html/fr/index.html   ...

Usage
    python docs/build_all.py                     # all five languages
    python docs/build_all.py -l zh_CN ru         # only these
    python docs/build_all.py --clean             # wipe build/html first
    python docs/build_all.py --switch-url "http://127.0.0.1:8000/{lang}/{page}"

The default switch URL points at production (docs.adeept.com). Use
--switch-url (or the ADEEPT_LANGUAGE_SWITCH_URL environment variable) when
previewing a local build, otherwise the language menu leaves the local site.
"""
import argparse
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

DEFAULT_LANGUAGES = ["en", "zh_CN", "fr", "de", "ru"]
HERE = Path(__file__).resolve().parent


def build(language, source, outdir, switch_url):
    env = dict(os.environ)
    env["ADEEPT_LANGUAGE"] = language
    if switch_url:
        env["ADEEPT_LANGUAGE_SWITCH_URL"] = switch_url

    cmd = [
        sys.executable, "-m", "sphinx",
        "-b", "html", "-E", "-q",
        str(source), str(outdir),
    ]
    started = time.time()
    completed = subprocess.run(cmd, env=env)
    return completed.returncode, time.time() - started


def main():
    parser = argparse.ArgumentParser(
        description="Build the docs once per language.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("-l", "--language", nargs="+", default=DEFAULT_LANGUAGES,
                        metavar="LANG", help="locales to build (default: all)")
    parser.add_argument("--switch-url",
                        help="override the language switcher target")
    parser.add_argument("--clean", action="store_true",
                        help="delete docs/build/html before building")
    args = parser.parse_args()

    source = HERE / "source"
    outroot = HERE / "build" / "html"
    if args.clean and outroot.exists():
        shutil.rmtree(outroot)

    failed = []
    print("Building %d locale(s) into %s" % (len(args.language), outroot))
    for language in args.language:
        code, seconds = build(language, source, outroot / language, args.switch_url)
        status = "ok" if code == 0 else "FAILED"
        print("  %-6s %-7s %5.1fs  %s" % (language, status, seconds, outroot / language))
        if code != 0:
            failed.append(language)

    if failed:
        print("\nBuild failed for: %s" % ", ".join(failed))
        return 1

    print("\nDone. Serve the site with:  python docs/serve.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
