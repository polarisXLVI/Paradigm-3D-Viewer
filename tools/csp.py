#!/usr/bin/env python3
"""Pin a page's inline scripts in its Content Security Policy.

Usage, from the repository root:  python3 tools/csp.py versions/vX.XX/index.html

Every inline script (including the import map) gets a sha256 hash in the policy's script-src,
replacing the hashes that were there. Run it after editing a page's scripts.
tools/verify.py fails if a page's inline scripts and its policy don't match.
"""
import base64, hashlib, re, sys

INLINE = re.compile(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', re.S)


def hashes(html):
    return ["'sha256-" + base64.b64encode(hashlib.sha256(b.encode('utf-8')).digest()).decode() + "'"
            for b in INLINE.findall(html)]


def pin(html):
    m = re.search(r'(<meta http-equiv="Content-Security-Policy" content="[^"]*?script-src [^;"]*?)((?: \'sha256-[A-Za-z0-9+/=]+\')+)', html)
    if not m:
        raise SystemExit('no script-src hashes found in the Content Security Policy')
    return html[:m.start(2)] + ' ' + ' '.join(hashes(html)) + html[m.end(2):]


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: python3 tools/csp.py path/to/index.html')
    p = sys.argv[1]
    html = open(p, encoding='utf-8').read()
    open(p, 'w', encoding='utf-8').write(pin(html))
    print(f'{p}: {len(hashes(html))} inline scripts pinned')
