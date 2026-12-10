#!/usr/bin/env python3
"""Build vendor/basis_universal-2.50/generated/basis_encoder_worker.js, the KTX2 encoder worker (from v8.14).

Usage, from the repository root:  python3 tools/make_basis_encoder_worker.py [UPSTREAM_DIR OUT]
With no arguments it fetches nothing: it reads webgl/encoder/build/basis_encoder.js from a checkout of Basis Universal
given as UPSTREAM_DIR (tools/verify_upstream.py passes its own) and writes OUT; by default it writes the vendored file.

The worker is the official basis_encoder.js from tag v2_50, unchanged, followed by the short message handler below.
It is a file, not a blob: URL, for the same reason as the KTX2 transcoder's worker (vendor/README.md): the encoder's
generated bindings build functions at run time, which the page's strict policy forbids, and a blob: worker would inherit
that policy. The page fetches this file against its pinned hash before starting it, and sends the WebAssembly (also
pinned) to it, so the worker loads nothing by itself. The upstream check rebuilds it and compares it byte for byte.
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HANDLER = r'''
// ---- Paradigm (v8.14): KTX2 encoder worker. The code above is Basis Universal's basis_encoder.js (tag v2_50), unchanged.
// Messages: {id, init: WebAssembly bytes} once, then {id, rgba, width, height, uastc, srgb, normal} for each picture;
// replies {id, bytes} (a KTX2 file) or {id, error}.
let M = null;
self.onmessage = async (e) => {
  const d = e.data;
  try {
    if (d.init) {
      M = await BASIS({ wasmBinary: d.init, print() {}, printErr() {} });
      M.initializeBasis();
      self.postMessage({ id: d.id, ok: true });
      return;
    }
    const enc = new M.BasisEncoder();
    try {
      enc.controlThreading(false, 0);
      enc.setCreateKTX2File(true);
      enc.setKTX2UASTCSupercompression(true);
      enc.setSliceSourceImage(0, new Uint8Array(d.rgba), d.width, d.height, M.ldr_image_type.cRGBA32.value);
      enc.setFormatMode(d.uastc ? M.basis_tex_format.cUASTC_LDR_4x4.value : M.basis_tex_format.cETC1S.value);
      enc.setPerceptual(!!d.srgb);
      enc.setKTX2AndBasisSRGBTransferFunc(!!d.srgb);
      enc.setMipSRGB(!!d.srgb);
      enc.setMipGen(true);
      enc.setMipRenormalize(!!d.normal);
      // ETC1S: Basis's default quality for pictures, the highest for normal maps (whose bumps show its blocks first)
      if (!d.uastc) enc.setQualityLevel(d.normal ? 255 : 128);
      enc.setStatusOutput(false);
      const out = new Uint8Array(Math.max(1 << 20, d.width * d.height * 8));
      const n = enc.encode(out);
      if (!n) throw new Error('the KTX2 encoder could not compress a texture');
      const bytes = out.slice(0, n);
      self.postMessage({ id: d.id, bytes: bytes.buffer }, [bytes.buffer]);
    } finally {
      enc.delete();
    }
  } catch (x) {
    self.postMessage({ id: d.id, error: String((x && x.message) || x) });
  }
};
'''


def build(upstream):
    src = open(os.path.join(upstream, 'webgl', 'encoder', 'build', 'basis_encoder.js'), encoding='utf-8').read()
    return src + '\n' + HANDLER.lstrip('\n')


if __name__ == '__main__':
    if len(sys.argv) == 3:
        up, out = sys.argv[1], sys.argv[2]
    elif len(sys.argv) == 2:
        up, out = sys.argv[1], os.path.join(ROOT, 'vendor', 'basis_universal-2.50', 'generated', 'basis_encoder_worker.js')
    else:
        raise SystemExit('usage: python3 tools/make_basis_encoder_worker.py UPSTREAM_DIR [OUT]')
    open(out, 'w', encoding='utf-8', newline='\n').write(build(up))
    print('wrote ' + out)
