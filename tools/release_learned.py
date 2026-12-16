#!/usr/bin/env python3
"""Make the next version of Paradigm with the settings the motion collection taught (v9.16, #270).

Run after tools/learn.py has written learned/presets.json with changes. It follows the repository's rules for a new
version: the latest versions/vX.YY is copied to vX.(YY+1) (earlier versions are never touched), the learned settings go
into the copy's LEARNED block, the version is stamped everywhere it shows, the page's script fingerprints are refreshed
(tools/csp.py), app/ and the home page are rebuilt, and the README and CHANGELOG get the new version with what changed
(from learned/REPORT.md). Usage: python3 tools/release_learned.py   (prints the new version)
"""
import datetime, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(ROOT, 'versions')


def latest():
    vs = [d for d in os.listdir(V) if re.fullmatch(r'v\d+\.\d\d', d)]
    return max(vs, key=lambda v: tuple(map(int, v[1:].split('.'))))


def main():
    cur = latest(); a, b = map(int, cur[1:].split('.'))
    new = f'v{a + 1}.00' if b == 99 else f'v{a}.{b + 1:02d}'
    learned = json.load(open(os.path.join(ROOT, 'learned', 'presets.json')))
    block = json.dumps({k: learned[k] for k in ('walk', 'run', 'idle', 'jump') if k in learned}, separators=(',', ':'))
    shutil.copytree(os.path.join(V, cur), os.path.join(V, new))
    p = os.path.join(V, new, 'index.html'); s = open(p, encoding='utf-8').read()
    s, n = re.subn(r'/\*LEARNED\*/.*?/\*LEARNED\*/', lambda m: '/*LEARNED*/' + block + '/*LEARNED*/', s, count=1, flags=re.S)
    if n != 1:
        sys.exit(f'{cur} has no LEARNED block (it needs v9.16 or later)')
    for old, rep in [(f'Paradigm<small class="ver">{cur}', f'Paradigm<small class="ver">{new}'), (f'Paradigm {cur}</small>', f'Paradigm {new}</small>'),
                     (f"app:'{cur}'", f"app:'{new}'"), (f'<title>Paradigm {cur}', f'<title>Paradigm {new}'), (f"app:'Paradigm {cur}'", f"app:'Paradigm {new}'")]:
        s = s.replace(old, rep)
    open(p, 'w', encoding='utf-8').write(s)
    for cmd in (['tools/csp.py', f'versions/{new}/index.html'], ['tools/make_app.py', new]):
        subprocess.run([sys.executable] + cmd, cwd=ROOT, check=True)
    # README: the latest version, its link and its row
    r = os.path.join(ROOT, 'README.md'); t = open(r, encoding='utf-8').read()
    t = t.replace(f'**Latest: {cur}** | ', f'**Latest: {new}** | [Open {new}](versions/{new}/) | ', 1)
    t = t.replace(f'| {cur} (latest) |', f'| {new} (latest) | `versions/{new}/` | (not on claude.ai) |\n| {cur} |', 1)
    t = t.replace(f'/versions/{cur}/)', f'/versions/{new}/)')
    open(r, 'w', encoding='utf-8').write(t)
    # CHANGELOG: what changed, from the report
    rep = open(os.path.join(ROOT, 'learned', 'REPORT.md'), encoding='utf-8').read()
    table = rep.split('## Changes', 1)[1].split('## Motions', 1)[0].strip() if '## Changes' in rep else ''
    c = os.path.join(ROOT, 'CHANGELOG.md'); t = open(c, encoding='utf-8').read()
    first = re.search(r'^## v', t, re.M).start()
    entry = (f"## {new} - {datetime.date.today().isoformat()}\n\n**Learned from the motion collection.**\n\n### Changed\n"
             f"- **Ready-made animations, tuned from {learned['motions']} shared motions** ({learned['counts']['walk']} walks, {learned['counts']['run']} runs, {learned['counts'].get('idle', 0)} idles, {learned['counts'].get('jump', 0)} jumps). "
             "Each setting moved at most a quarter of the way towards what the collection measured, within sensible limits "
             "([learned/REPORT.md](learned/REPORT.md) has every motion and measure).\n\n" + table + "\n\n")
    open(c, 'w', encoding='utf-8').write(t[:first] + entry + t[first:])
    subprocess.run([sys.executable, 'tools/make_index.py'], cwd=ROOT, check=True)
    print(new)


if __name__ == '__main__':
    main()
