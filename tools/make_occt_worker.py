#!/usr/bin/env python3
"""Build vendor/occt-import-js-0.0.23/generated/occt_worker.js, the STEP, IGES and BREP reader (from v8.15).

Usage, from the repository root:  python3 tools/make_occt_worker.py UPSTREAM_DIR [OUT]
UPSTREAM_DIR is a checkout of occt-import-js at tag 0.0.23 (tools/verify_upstream.py passes its own); with no OUT it
writes the vendored file.

The worker is the official dist/occt-import-js.js (OpenCascade compiled to WebAssembly by occt-import-js), unchanged,
followed by the short message handler below. occt-import-js ships its own worker too, but that one loads the
WebAssembly by itself; this handler takes the WebAssembly from the page, which fetches it against its pinned hash, so
the worker loads nothing. The page also checks this file against its pinned hash before starting it, like the KTX2
workers. The upstream check rebuilds it from the official file and compares it byte for byte.
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HANDLER = r'''
// ---- Paradigm (v8.15): STEP, IGES and BREP reader. The code above is occt-import-js 0.0.23's occt-import-js.js, unchanged.
// Messages: {id, init: WebAssembly bytes} once, then {id, format: 'step' | 'iges' | 'brep', buffer, params} for each file;
// replies {id, result} (occt-import-js's result, with its number lists as typed arrays) or {id, error}.
let M = null;
self.onmessage = async (e) => {
  const d = e.data;
  try {
    if (d.init) {
      M = await occtimportjs({ wasmBinary: d.init, print() {}, printErr() {} });
      self.postMessage({ id: d.id, ok: true });
      return;
    }
    const r = M.ReadFile(d.format, new Uint8Array(d.buffer), d.params || null);
    const moved = [];
    for (const m of (r && r.meshes) || []) {
      for (const k of ['position', 'normal']) {
        const a = m.attributes && m.attributes[k];
        if (a && a.array) { a.array = Float32Array.from(a.array); moved.push(a.array.buffer); }
      }
      if (m.index && m.index.array) { m.index.array = Uint32Array.from(m.index.array); moved.push(m.index.array.buffer); }
    }
    self.postMessage({ id: d.id, result: r }, moved);
  } catch (x) {
    self.postMessage({ id: d.id, error: String((x && x.message) || x) });
  }
};
'''


def build(upstream):
    return open(os.path.join(upstream, 'dist', 'occt-import-js.js'), encoding='utf-8').read() + '\n' + HANDLER.lstrip('\n')


if __name__ == '__main__':
    if len(sys.argv) not in (2, 3):
        raise SystemExit('usage: python3 tools/make_occt_worker.py UPSTREAM_DIR [OUT]')
    out = sys.argv[2] if len(sys.argv) == 3 else os.path.join(ROOT, 'vendor', 'occt-import-js-0.0.23', 'generated', 'occt_worker.js')
    open(out, 'w', encoding='utf-8', newline='\n').write(build(sys.argv[1]))
    print('wrote ' + out)
