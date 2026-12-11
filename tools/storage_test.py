#!/usr/bin/env python3
"""Open a model in Paradigm with the browser's storage full or blocked, and check it still works and says why.

Usage, from the repository root:   python3 tools/storage_test.py [versions/vX.XX | app]   (default: app)
Needs Playwright for Python with Chromium:  pip install playwright==1.55.0 && python3 -m playwright install chromium

Three cases, each in a fresh browser:
  full      every IndexedDB write fails with QuotaExceededError, and localStorage.setItem throws the same.
            The model must open and Paradigm must say the Library is full.
  blocked   indexedDB.open throws and localStorage can't be read or written (as in some private modes and
            when a site's storage is blocked). The model must open and Paradigm must say storage is blocked.
  normal    nothing faked: the model opens and is saved without a storage message (so a test that always
            finds a message fails too).
In every case there must be no uncaught error. Run on every push (#125).
"""
import functools, http.server, os, sys, threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FULL = r"""
(()=>{const quota=()=>new DOMException('The quota has been exceeded.','QuotaExceededError');
 for(const m of ['put','add']){const o=IDBObjectStore.prototype[m];IDBObjectStore.prototype[m]=function(){
  // the write is queued, then the transaction fails at once, as a full disk makes it fail (aborting later races the commit)
  const r=o.apply(this,arguments),t=this.transaction;try{t.abort()}catch(e){}
  Object.defineProperty(t,'error',{get:quota});Object.defineProperty(r,'error',{get:quota});return r}}
 const s=Storage.prototype.setItem;Storage.prototype.setItem=function(){throw quota()}})();
"""

BLOCKED = r"""
(()=>{const no=()=>new DOMException('The operation is insecure.','SecurityError');
 Object.defineProperty(IDBFactory.prototype,'open',{value(){throw no()}});
 Object.defineProperty(window,'localStorage',{get(){throw no()}});})();
"""

WANT = {
    'full': 'storage this browser gives Paradigm is full',
    'blocked': "isn't letting Paradigm store files",
    'normal': None,
}


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def main():
    from playwright.sync_api import sync_playwright
    target = (sys.argv[1] if len(sys.argv) > 1 else 'app').strip('/')
    srv = serve()
    url = f'http://127.0.0.1:{srv.server_address[1]}/{target}/index.html'
    # the smallest sample, so slow test machines save it quickly
    sd = os.path.join(ROOT, 'samples')
    sample = min((os.path.join(sd, n) for n in os.listdir(sd) if n.endswith('.glb')), key=os.path.getsize)
    fails = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for case, want in WANT.items():
            ctx = b.new_context(viewport={'width': 1280, 'height': 800})
            ctx.route('**/sw.js', lambda r: r.abort())
            pg = ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            # WebGL keeps the software renderer quick; the Library is on, so opening a model saves it
            pg.add_init_script("try{localStorage.setItem('paradigm.engine','webgl');localStorage.setItem('paradigm.save','1')}catch(e){}")
            # every message Paradigm shows, however briefly (a later one can replace it within a fraction of a second)
            pg.add_init_script("window.__said=[];addEventListener('DOMContentLoaded',()=>{const h=document.getElementById('hint');if(h)new MutationObserver(()=>{const t=h.textContent.trim();if(t&&window.__said[window.__said.length-1]!==t)window.__said.push(t)}).observe(h,{childList:true,characterData:true,subtree:true})})")
            if case == 'full':
                pg.add_init_script(FULL)
            if case == 'blocked':
                pg.add_init_script(BLOCKED)
            pg.goto(url)
            pg.wait_for_selector('#bHomeX', timeout=90000)
            pg.wait_for_timeout(500)
            pg.set_input_files('#file', sample)
            said, opened = [], False
            for i in range(240):  # up to a minute
                pg.wait_for_timeout(250)
                said = pg.evaluate("()=>window.__said.slice()")
                opened = opened or any(x.startswith('Opened') for x in said)
                if opened and (any(want in x for x in said) if want else i > 24):
                    break
            alive = pg.evaluate('() => 1 + 1') == 2
            problems = []
            if not alive:
                problems.append('page stopped responding')
            if not opened:
                problems.append('the model did not open')
            if errs:
                problems.append('uncaught error: ' + errs[0])
            if want and not any(want in x for x in said):
                problems.append('no message about storage')
            if want is None and any('Library' in x and "Couldn" in x for x in said):
                problems.append('a storage message with nothing wrong')
            print(('FAIL ' if problems else 'ok   ') + case.ljust(8) + (' | '.join(problems) + (' (said: ' + ' / '.join(said) + ')' if problems else '') or ' / '.join(said))[:600])
            if problems:
                fails.append(case)
            ctx.close()
        b.close()
    srv.shutdown()
    if fails:
        raise SystemExit('Storage not handled: ' + ', '.join(fails))
    print('Full and blocked storage handled.')


if __name__ == '__main__':
    main()
