// Builds the Basis Universal (KTX2) transcoder worker for three.js r187 as a file.
//
// Usage, from the repository root:  node tools/make_basis_worker.mjs [three.js folder] [output file]
// Defaults: vendor/three-r187  ->  vendor/three-r187/generated/basis_worker.js
//
// KTX2Loader.init() builds this exact text at runtime and starts it from a blob: URL. A blob:
// worker inherits the page's Content Security Policy, which blocks the string evaluation the
// transcoder does, so Paradigm serves the same text as a file instead. This script joins the
// pieces in the same order KTX2Loader does, so the file can be rebuilt from the official
// sources and compared byte for byte (tools/verify_upstream.py does that on every push).
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, cpSync, rmSync } from 'node:fs';
import { join, resolve, dirname } from 'node:path';
import { tmpdir } from 'node:os';
import { pathToFileURL } from 'node:url';

const src = resolve(process.argv[2] || 'vendor/three-r187');
const out = resolve(process.argv[3] || join(src, 'generated/basis_worker.js'));

// Copy the sources into a temporary package so `three` and `three/addons/` resolve the way the
// page's import map resolves them. Nothing in the source folder is touched.
const tmp = mkdtempSync(join(tmpdir(), 'basis-'));
const pkg = join(tmp, 'node_modules/three');
cpSync(src, pkg, { recursive: true });
writeFileSync(join(pkg, 'package.json'), JSON.stringify({ type: 'module', exports: { '.': './build/three.module.js', './addons/*': './examples/jsm/*' } }));
writeFileSync(join(tmp, 'package.json'), '{"type":"module"}');
try {
  writeFileSync(join(tmp, 'entry.js'), "export { KTX2Loader } from 'three/addons/loaders/KTX2Loader.js';");
  const { KTX2Loader } = await import(pathToFileURL(join(tmp, 'entry.js')).href);
  const fn = KTX2Loader.BasisWorker.toString();
  const body = [
    '/* constants */',
    'let _EngineFormat = ' + JSON.stringify(KTX2Loader.EngineFormat),
    'let _EngineType = ' + JSON.stringify(KTX2Loader.EngineType),
    'let _TranscoderFormat = ' + JSON.stringify(KTX2Loader.TranscoderFormat),
    'let _BasisFormat = ' + JSON.stringify(KTX2Loader.BasisFormat),
    '/* basis_transcoder.js */',
    readFileSync(join(src, 'examples/jsm/libs/basis/basis_transcoder.js'), 'utf8'),
    '/* worker */',
    fn.substring(fn.indexOf('{') + 1, fn.lastIndexOf('}')),
  ].join('\n');
  mkdirSync(dirname(out), { recursive: true });
  writeFileSync(out, body);
  console.log('wrote ' + out + ' (' + body.length + ' bytes)');
} finally {
  rmSync(tmp, { recursive: true, force: true });
}
