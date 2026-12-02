#!/usr/bin/env python3
"""Paradigm security checks. Run from the repository root: python3 tools/verify.py

Fails (exit code 1) if:
  1. a file in vendor/ does not match the SHA-256 recorded in vendor/README.md,
     or a vendored .js/.wasm file has no recorded checksum
  2. a version's inline script does not match the sha256 hash pinned in its
     Content Security Policy (v3.03 and later, and the patched v1.01 to v3.02)
  3. a version loads a script from another site without a valid integrity hash,
     or has no Content Security Policy at all
Uses only the Python standard library, so it runs anywhere, including GitHub Actions.
"""
import base64, hashlib, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Remote script prefixes allowed in old versions, and where the verified copy of each lives
CDN = {
    'https://cdn.jsdelivr.net/npm/three@0.128.0/': 'vendor/three-r128/',
    'https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/': 'vendor/jszip-3.10.1/',
}
problems, notes = [], []


def b64(algo, data):
    return base64.b64encode(hashlib.new(algo, data).digest()).decode()


def check_vendor():
    readme = open(os.path.join(ROOT, 'vendor/README.md'), encoding='utf-8').read()
    recorded = dict(re.findall(r'^\| `([^`]+)` \| `([0-9a-f]{64})` \|', readme, re.M))
    for rel, want in sorted(recorded.items()):
        path = os.path.join(ROOT, 'vendor', rel)
        if not os.path.exists(path):
            problems.append(f'vendor/{rel}: listed in vendor/README.md but missing')
            continue
        got = hashlib.sha256(open(path, 'rb').read()).hexdigest()
        if got != want:
            problems.append(f'vendor/{rel}: SHA-256 is {got}, vendor/README.md records {want}')
    for d, _, files in os.walk(os.path.join(ROOT, 'vendor')):
        for f in files:
            if f.endswith(('.js', '.wasm')):
                rel = os.path.relpath(os.path.join(d, f), os.path.join(ROOT, 'vendor')).replace(os.sep, '/')
                if rel not in recorded:
                    problems.append(f'vendor/{rel}: no checksum recorded in vendor/README.md')
    notes.append(f'{len(recorded)} vendored files checked')


def check_page(rel):
    t = open(os.path.join(ROOT, rel), encoding='utf-8').read()
    m = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)"', t)
    if not m:
        problems.append(f'{rel}: no Content Security Policy')
        return
    csp = m.group(1)
    pinned = set(re.findall(r"'sha256-([A-Za-z0-9+/=]+)'", csp))
    for body in re.findall(r'<script>(.*?)</script>', t, re.S):
        h = b64('sha256', body.encode('utf-8'))
        if h not in pinned:
            problems.append(f'{rel}: inline script hash sha256-{h} is not in its policy (update the CSP after editing the script)')
    for tag in re.findall(r'<script\b[^>]*\bsrc="https?://[^"]+"[^>]*>', t):
        url = re.search(r'src="([^"]+)"', tag).group(1)
        integ = re.search(r'integrity="sha384-([^"]+)"', tag)
        local = next((loc + url[len(pre):] for pre, loc in CDN.items() if url.startswith(pre)), None)
        if not integ:
            problems.append(f'{rel}: {url} has no integrity hash')
        elif local is None:
            problems.append(f'{rel}: {url} is not from an allowed source')
        elif b64('sha384', open(os.path.join(ROOT, local), 'rb').read()) != integ.group(1):
            problems.append(f'{rel}: integrity hash for {url} does not match the verified copy in {local}')
        elif 'crossorigin=' not in tag:
            problems.append(f'{rel}: {url} needs crossorigin="anonymous" for its integrity check')


def check_app(pages):
    """app/ must be the newest version, built by tools/make_app.py."""
    if not os.path.exists(os.path.join(ROOT, 'app', 'index.html')):
        return
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import make_app
    newest = sorted((p.split(os.sep)[1] for p in pages), key=lambda v: tuple(int(x) for x in v[1:].split('.')))[-1]
    app = open(os.path.join(ROOT, 'app', 'index.html'), encoding='utf-8').read()
    if app != make_app.build(newest):
        problems.append(f'app/index.html is not the latest version ({newest}); run: python3 tools/make_app.py {newest}')
    sw = open(os.path.join(ROOT, 'app', 'sw.js'), encoding='utf-8').read()
    if f"const VERSION = '{newest}';" not in sw:
        problems.append(f'app/sw.js is not stamped with {newest}; run: python3 tools/make_app.py {newest}')
    check_page(os.path.join('app', 'index.html'))
    notes.append('app/ matches ' + newest)


def main():
    check_vendor()
    pages = sorted(os.path.join('versions', v, 'index.html') for v in os.listdir(os.path.join(ROOT, 'versions'))
                   if os.path.exists(os.path.join(ROOT, 'versions', v, 'index.html')))
    for p in pages:
        check_page(p)
    notes.append(f'{len(pages)} versions checked')
    check_app(pages)
    print('Paradigm security checks: ' + ', '.join(notes))
    if problems:
        print(f'\n{len(problems)} problem(s):')
        for p in problems:
            print(' - ' + p)
        sys.exit(1)
    print('All checks passed.')


if __name__ == '__main__':
    main()
