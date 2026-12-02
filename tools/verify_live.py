#!/usr/bin/env python3
"""Check that the live site serves exactly what is in the repository.

Run from the repository root, on a checkout of main:  python3 tools/verify_live.py [base URL]

Catches tampering in the deployment step itself (between the repository and what visitors
download): every vendored library, every version's page, the app and its service worker
are downloaded from the live site and compared with the files in this checkout.
Uses only the Python standard library.
"""
import hashlib, os, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://polarisxlvi.github.io/Paradigm-3D-Viewer/').rstrip('/') + '/'


def files():
    out = ['index.html']
    for top in ('vendor', 'versions', 'app', 'brand', 'samples'):
        for d, _, fs in os.walk(os.path.join(ROOT, top)):
            for f in fs:
                if f.endswith(('.js', '.wasm', '.html', '.webmanifest', '.svg', '.png', '.glb', '.jpg')):
                    out.append(os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/'))
    return sorted(out)


def get(url):
    req = urllib.request.Request(url + ('&' if '?' in url else '?') + 'nocache=' + str(int(time.time())),
                                 headers={'Cache-Control': 'no-cache', 'User-Agent': 'paradigm-verify-live'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    problems, ok = [], 0
    for f in files():
        want = hashlib.sha256(open(os.path.join(ROOT, f), 'rb').read()).hexdigest()
        try:
            got = hashlib.sha256(get(BASE + f)).hexdigest()
        except Exception as e:
            problems.append(f'{f}: could not download from the live site ({e})')
            continue
        if got != want:
            problems.append(f'{f}: the live site serves different content from the repository')
        else:
            ok += 1
    print(f'Live site check ({BASE}): {ok} files identical to the repository.')
    if problems:
        print(f'\n{len(problems)} problem(s):')
        for p in problems:
            print(' - ' + p)
        sys.exit(1)
    print('The live site matches the repository.')


if __name__ == '__main__':
    main()
