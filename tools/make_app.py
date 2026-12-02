#!/usr/bin/env python3
"""Build app/, the installable copy of the latest version.

Usage, from the repository root:  python3 tools/make_app.py v4.05

app/index.html is the chosen version's page with three changes:
  - script tags load the libraries from one folder up (../vendor/ instead of ../../vendor/);
    the page works out the decoder folder itself, so its script is identical
  - a link to the web app manifest
  - home screen tags for iPhone and iPad
The script itself is untouched, so its Content Security Policy hash stays valid.
It also stamps the version into app/sw.js, so installed apps pick up the new release.
tools/verify.py checks that app/ matches the latest version.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD = ('<link rel="manifest" href="manifest.webmanifest">\n'
        '<meta name="mobile-web-app-capable" content="yes">\n'
        '<meta name="apple-mobile-web-app-capable" content="yes">\n'
        '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
        '<meta name="apple-mobile-web-app-title" content="Paradigm">\n')


def build(version):
    src = open(os.path.join(ROOT, 'versions', version, 'index.html'), encoding='utf-8').read()
    out = src.replace('src="../../vendor/', 'src="../vendor/')
    out, n = re.subn(r'(<meta charset="[^"]*">\n?)', r'\1' + HEAD.replace('\\', '\\\\'), out, count=1)
    if n != 1:
        raise SystemExit('could not find <meta charset> in ' + version)
    return out


def stamp_sw(version):
    p = os.path.join(ROOT, 'app', 'sw.js')
    s = open(p, encoding='utf-8').read()
    s2 = re.sub(r"const VERSION = '[^']*';", f"const VERSION = '{version}';", s, count=1)
    open(p, 'w', encoding='utf-8').write(s2)


if __name__ == '__main__':
    if len(sys.argv) != 2 or not re.fullmatch(r'v\d+\.\d\d', sys.argv[1]):
        raise SystemExit('usage: python3 tools/make_app.py vX.XX')
    v = sys.argv[1]
    open(os.path.join(ROOT, 'app', 'index.html'), 'w', encoding='utf-8').write(build(v))
    stamp_sw(v)
    print('app/ now holds ' + v)
