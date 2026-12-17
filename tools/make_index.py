#!/usr/bin/env python3
"""Build the site's home page (index.html) from versions/, CHANGELOG.md and tools/stable.txt.

Usage, from the repository root:  python3 tools/make_index.py

Every version gets a link, a "stable" label when it has a stable GitHub release (tools/stable.txt), and a
"What's new" button that opens its changelog (its additions, changes and bug fixes) in a dialog. A stable
release also lists the testing builds it includes. A switch hides everything except stable releases; the
page remembers it in the browser. tools/verify.py fails if index.html is not what this script builds.
"""
import datetime, html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'https://github.com/polarisXLVI/Paradigm-3D-Viewer'
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import csp

key = lambda v: tuple(int(x) for x in v[1:].split('.'))


def inline(s):
    """Markdown inline marks to HTML: escaped text, **bold**, `code`, [links](...). Repository files link to GitHub."""
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)

    def link(m):
        text, url = m.group(1), m.group(2)
        if not re.match(r'(https?:|#|mailto:)', url):
            url = REPO + '/blob/main/' + url.lstrip('./')
        return f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{text}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, s)


def md(text):
    """The small part of Markdown the changelog uses: ### headings, nested - lists, ![images](...) and paragraphs."""
    out, depth = [], 0

    def close_to(d):
        nonlocal depth
        while depth > d:
            out.append('</li></ul>')
            depth -= 1
    for line in text.split('\n'):
        if not line.strip():
            continue
        m = re.match(r'^( *)- (.*)$', line)
        if m:
            d = len(m.group(1)) // 2 + 1
            if d > depth:
                while depth < d:
                    out.append('<ul><li>')
                    depth += 1
            else:
                close_to(d)
                out.append('</li><li>')
            out.append(inline(m.group(2)))
            continue
        close_to(0)
        im = re.match(r'^!\[([^\]]*)\]\(([^)\s]+)\)$', line.strip())
        if im:
            out.append(f'<img loading="lazy" src="{html.escape(im.group(2))}" alt="{html.escape(im.group(1))}">')
        elif line.startswith('### '):
            out.append(f'<h4>{inline(line[4:])}</h4>')
        else:
            out.append(f'<p>{inline(line.strip())}</p>')
    close_to(0)
    return ''.join(out)


def entries():
    """Changelog sections by version: {version: (date, note, body)}."""
    t = open(os.path.join(ROOT, 'CHANGELOG.md'), encoding='utf-8').read()
    parts = re.split(r'^## (v\d+\.\d+) - (\d{4}-\d{2}-\d{2})(.*)$', t, flags=re.M)
    e = {}
    for i in range(1, len(parts), 4):
        e[parts[i]] = (parts[i + 1], parts[i + 2].strip(), parts[i + 3].strip())
    return e


def nice(d):
    x = datetime.date.fromisoformat(d)
    return f'{x.day} {x.strftime("%b")} {x.year}'


PAGE = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src  'sha256-x'; style-src 'self' 'unsafe-inline'; img-src 'self'; base-uri 'none'; object-src 'none'; form-action 'none'">
<title>Paradigm 3D Viewer</title>
<link rel="icon" type="image/svg+xml" href="brand/favicon-v6.svg">
<link rel="icon" type="image/png" sizes="32x32" href="brand/favicon-v6-32.png">
<link rel="apple-touch-icon" href="brand/app-icon-v6-180.png">
<style>
:root{--bg:#f3f4f7;--panel:#fff;--ink:#161a22;--mut:#667085;--line:#d9dde6;--acc:#3b5bdb;--ok:#1f7a4d;color-scheme:light dark}
@media(prefers-color-scheme:dark){:root{--bg:#101319;--panel:#1a1e27;--ink:#e9ecf3;--mut:#8f98aa;--line:#2c3240;--acc:#7f98ff;--ok:#5fd49a}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif;padding:max(24px,env(safe-area-inset-top)) max(20px,env(safe-area-inset-right)) max(24px,env(safe-area-inset-bottom)) max(20px,env(safe-area-inset-left))}
main{max-width:640px;margin:0 auto}h1{margin:0 0 4px}p{color:var(--mut);margin:0 0 16px}a{color:var(--acc);font-weight:600}
.open{display:inline-block;padding:10px 18px;border-radius:12px;background:var(--acc);color:var(--bg);text-decoration:none}
.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:28px 0 8px}.bar h2{margin:0;font-size:20px}
.sw{display:flex;align-items:center;gap:10px;color:var(--mut);font-size:15px;cursor:pointer}
.sw input{appearance:none;-webkit-appearance:none;width:44px;height:26px;margin:0;border-radius:13px;background:color-mix(in srgb,var(--mut) 45%,transparent);position:relative;cursor:pointer;transition:background .2s}
.sw input::after{content:'';position:absolute;top:3px;left:3px;width:20px;height:20px;border-radius:50%;background:#fff;transition:transform .2s}
.sw input:checked{background:var(--acc)}.sw input:checked::after{transform:translateX(18px)}.sw input:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
ul.vl{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.vl li{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:10px 0;border-bottom:1px solid var(--line)}
.vl .v{font-size:17px;min-width:56px}.vl .d{color:var(--mut);font-size:14px}
.tag{font-size:12px;font-weight:700;padding:2px 8px;border-radius:999px;letter-spacing:.02em}
.tag.st{color:var(--ok);background:color-mix(in srgb,var(--ok) 14%,transparent)}.tag.lt{color:var(--acc);background:color-mix(in srgb,var(--acc) 14%,transparent)}
.cl{margin-left:auto;font:inherit;font-size:14px;font-weight:600;color:var(--acc);background:none;border:1px solid var(--line);border-radius:10px;padding:6px 12px;min-height:36px;cursor:pointer}
.cl:hover{border-color:var(--acc)}
.stable-only li[data-stable="0"]{display:none}
dialog{width:min(680px,calc(100vw - 24px));max-height:calc(100dvh - max(24px,env(safe-area-inset-top)) - max(24px,env(safe-area-inset-bottom)));padding:0;border:1px solid var(--line);border-radius:16px;background:var(--panel);color:var(--ink);overflow:hidden}
dialog[open]{display:flex;flex-direction:column}dialog::backdrop{background:#000a}
.dh{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;padding:16px 18px 10px;border-bottom:1px solid var(--line)}
.dh h3{margin:0;font-size:19px}.dh p{margin:2px 0 0;font-size:14px}
.x{flex:none;width:36px;height:36px;border-radius:50%;border:0;background:color-mix(in srgb,var(--ink) 8%,var(--panel));color:var(--ink);font-size:20px;line-height:1;cursor:pointer}
.db{overflow:auto;padding:4px 18px 8px;overscroll-behavior:contain}
.db h4{margin:18px 0 6px;font-size:15px}.db h5{margin:22px 0 2px;font-size:17px;padding-top:12px;border-top:1px solid var(--line)}.db h5:first-child{border:0;padding-top:0}
.db p{color:var(--ink);margin:8px 0}.db .sub{color:var(--mut);font-size:14px;margin:0 0 6px}
.db ul{margin:6px 0;padding-left:20px}.db li{margin:4px 0}.db img{display:block;max-width:100%;height:auto;margin:12px 0;border-radius:10px;border:1px solid var(--line)}
.db code{font-size:.9em;background:color-mix(in srgb,var(--ink) 8%,transparent);padding:1px 4px;border-radius:4px;overflow-wrap:anywhere}
.df{display:flex;gap:16px;flex-wrap:wrap;padding:12px 18px 16px;border-top:1px solid var(--line)}
</style></head><body><main>
<img src="brand/mark.svg" width="64" height="64" alt="" style="display:block;margin-bottom:12px"><h1>Paradigm 3D Viewer</h1><p><a class="open" href="app/">Open the app</a></p><p>Always the latest version, and installable on your phone, tablet or computer. Or choose a version below; older versions stay available. Stable releases are the tested ones; the versions between them are builds released for testing.</p>
<div class="bar"><h2 id="versions">Versions</h2><label class="sw"><input type="checkbox" id="only" role="switch">Stable releases only</label></div>
<ul class="vl" id="vl">
@ITEMS@
</ul>
<dialog id="dlg" aria-labelledby="dt"><div class="dh"><div><h3 id="dt"></h3><p id="dm"></p></div><button class="x" id="dx" aria-label="Close">×</button></div><div class="db" id="db"></div><div class="df"><a id="dopen" href="app/">Open</a><a id="dgh" href="@REPO@/releases" target="_blank" rel="noopener">Release notes on GitHub</a><a href="@REPO@/blob/main/BUGS.md" target="_blank" rel="noopener">All bug fixes</a></div></dialog>
@TEMPLATES@
<script>
const L=document.getElementById('vl'),T=document.getElementById('only'),D=document.getElementById('dlg'),B=document.getElementById('db');
// "Stable releases only" is remembered in this browser (when storage is available)
const apply=()=>{L.classList.toggle('stable-only',T.checked);try{localStorage.setItem('paradigm-stable-only',T.checked?'1':'0')}catch(e){}};
try{T.checked=localStorage.getItem('paradigm-stable-only')==='1'}catch(e){}apply();T.onchange=apply;
L.addEventListener('click',e=>{const b=e.target.closest('button.cl');if(!b)return;const v=b.dataset.v,st=b.closest('li').dataset.stable==='1',t=document.getElementById('t-'+v);
 document.getElementById('dt').textContent="What's new in "+v;document.getElementById('dm').textContent=b.dataset.m;
 B.replaceChildren(t.content.cloneNode(true));B.scrollTop=0;
 const o=document.getElementById('dopen');o.href='versions/'+v+'/';o.textContent='Open '+v;
 const g=document.getElementById('dgh');g.hidden=!st;g.href='@REPO@/releases/tag/'+v;D.showModal()});
document.getElementById('dx').onclick=()=>D.close();D.addEventListener('click',e=>{if(e.target===D)D.close()});
</script>
</main></body></html>
'''


def build():
    vers = sorted((v for v in os.listdir(os.path.join(ROOT, 'versions')) if re.fullmatch(r'v\d+\.\d+', v) and os.path.exists(os.path.join(ROOT, 'versions', v, 'index.html'))), key=key, reverse=True)
    stable = [l.strip() for l in open(os.path.join(ROOT, 'tools', 'stable.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
    log = entries()
    items, temps = [], []
    for v in vers:
        date, note, body = log.get(v, ('', '', ''))
        st = v in stable
        # a stable release includes the testing builds since the stable release before it
        older = [s for s in stable if key(s) < key(v)]
        prev = max(older, key=key) if older else None
        incl = [x for x in vers if key(prev) < key(x) <= key(v)] if st and prev else [v]
        later = [s for s in stable if key(s) > key(v)]
        kind = 'Stable release' if st else 'Early version' if key(v) < min(map(key, stable)) else 'Testing build'
        meta = kind + (' · ' + nice(date) if date else '') + (f' · includes {incl[-1]} to {v}' if st and len(incl) > 1 else '') + \
            (f' · included in stable {min(later, key=key)}' if not st and later and kind == 'Testing build' else '') + (' · design update' if 'design update' in note else '')
        tags = ('<span class="tag lt">latest</span>' if v == vers[0] else '') + ('<span class="tag st">stable</span>' if st else '')
        items.append(f'<li data-stable="{int(st)}"><a class="v" href="versions/{v}/">{v}</a>{tags}<span class="d">{nice(date) if date else ""}</span><button class="cl" data-v="{v}" data-m="{html.escape(meta)}" aria-haspopup="dialog">What\'s new</button></li>')
        if len(incl) > 1:
            content = ''.join(f'<h5>{x}</h5>' + (f'<p class="sub">{nice(log[x][0])}</p>' if x in log else '') + md(log.get(x, ('', '', 'No notes for this version.'))[2]) for x in incl)
        else:
            content = md(body) if body else '<p>No notes for this version.</p>'
        temps.append(f'<template id="t-{v}">{content}</template>')
    page = PAGE.replace('@ITEMS@', '\n'.join(items)).replace('@TEMPLATES@', '\n'.join(temps)).replace('@REPO@', REPO)
    return csp.pin(page)


if __name__ == '__main__':
    page = build()
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(page)
    # v9.40 (#331): /versions/ itself had no page, so the menu's "All versions" link (in every version) opened GitHub's 404.
    # It now forwards to the list of versions on the home page.
    open(os.path.join(ROOT, 'versions', 'index.html'), 'w', encoding='utf-8').write(
        '<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>Paradigm versions</title>'
        '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'">'
        '<meta http-equiv="refresh" content="0; url=../#versions"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<style>body{font:15px system-ui,sans-serif;background:#0d0f14;color:#e6e6ef;display:grid;place-items:center;min-height:90vh}a{color:#9d8bff}</style></head>'
        '<body><p>Every version of Paradigm is listed on the <a href="../#versions">home page</a>.</p></body></html>\n')
    print('index.html built')
