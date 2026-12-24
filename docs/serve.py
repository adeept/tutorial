#!/usr/bin/env python3
"""Preview the multi-language site locally.

Builds every locale with the language switcher pointed at this machine, then
serves docs/build/html/ so that /en/, /zh_CN/, /fr/, /de/ and /ru/ all work and
the language menu can be clicked through.

    python docs/serve.py            # build + serve on http://127.0.0.1:8000/
    python docs/serve.py --port 8080 --no-build
"""
import argparse
import functools
import http.server
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTDIR = HERE / "build" / "html"


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-build", action="store_true",
                        help="serve whatever is already in build/html")
    args = parser.parse_args()

    if not args.no_build:
        switch_url = "http://127.0.0.1:%d/{lang}/{page}" % args.port
        completed = subprocess.run(
            [sys.executable, str(HERE / "build_all.py"), "--switch-url", switch_url]
        )
        if completed.returncode != 0:
            return completed.returncode

    if not OUTDIR.is_dir():
        print("Nothing to serve: %s does not exist. Run without --no-build." % OUTDIR)
        return 1

    handler = functools.partial(http.server.SimpleHTTPRequestHandler,
                                directory=str(OUTDIR))
    with http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler) as httpd:
        print("Serving %s at http://127.0.0.1:%d/ " % (OUTDIR, args.port))
        print("Open http://127.0.0.1:%d/en/index.html and use the language menu." % args.port)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
