#!/usr/bin/env python3
"""Compare Paradigm's vendored libraries with the official upstream sources.

Run from the repository root:  python3 tools/verify_upstream.py

tools/verify.py checks the vendored files against checksums kept in this repository.
That can't catch someone who can change the repository itself: they could swap a file
and update its checksum together. This check uses an anchor outside the repository,
the libraries' own GitHub repositories at pinned commits. It downloads the official
files with git and fails if any vendored file is not byte-for-byte identical.

three-mesh-bvh and three-gpu-pathtracer (from v6.11, for ray-traced stills; their newer versions from v6.21, for
ray-traced stills on WebGPU) are unchanged official files too, except three-mesh-bvh's *.generated.js files, which
are rebuilt here from its official templates with tools/make_bvh_generated.py and compared byte for byte.
Every three.js r187 file (vendor/three-r187/, used from v5.00) is an unchanged official file,
except the files in generated/, which are rebuilt here from the official files (with
tools/make_basis_worker.mjs and tools/make_worker_loader.py) and compared byte for byte.
The four files in vendor/three-r128/classic/ are deliberately changed builds (see
vendor/README.md), so they can't match upstream. For those it checks that the upstream
files they were made from still match, and lists them so a reviewer knows they need
reading rather than a byte comparison.
Needs git and network access (GitHub Actions has both). Uses only the standard library.
"""
import hashlib, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Official sources, pinned to the exact commit each release tag pointed to when vendored.
SOURCES = {
    'three-r128': ('https://github.com/mrdoob/three.js.git', 'r128', 'd4aa9e00ea29808534a3e082f602c544e5f2419c', ''),
    'three-r187': ('https://github.com/mrdoob/three.js.git', 'r187', '7e89746a687bb88271253698fa108b1dd59825d0', ''),
    'meshoptimizer-1.3': ('https://github.com/zeux/meshoptimizer.git', 'v1.3', '9e1f07b159d3cb777f1c67ed31fc11fd117986f4', 'js/'),
    'jszip-3.10.1': ('https://github.com/Stuk/jszip.git', 'v3.10.1', '0f2f1e4d0509514417db83fe5b86bde90e0ffe8d', 'dist/'),
    'three-mesh-bvh-0.9.18': ('https://github.com/gkjohnson/three-mesh-bvh.git', 'v0.9.18', '1d92383233482f12512ef0804748de45ad7f2f60', 'src/'),
    'three-gpu-pathtracer-0.0.28': ('https://github.com/gkjohnson/three-gpu-pathtracer.git', 'v0.0.28', '80d188848fd7ca0ae4c565392d0487d9770d5aa6', 'src/'),
    # v6.21 (#138, step 4): the WebGPU path tracer and the three-mesh-bvh version it needs, used only on the WebGPU engine
    'three-mesh-bvh-0.10.0': ('https://github.com/gkjohnson/three-mesh-bvh.git', 'v0.10.0', '92072f8e98ca9756c16530934c5b5391351611c2', 'src/'),
    'three-gpu-pathtracer-0.0.30': ('https://github.com/gkjohnson/three-gpu-pathtracer.git', 'v0.0.30', 'e8247313952f4a1bad7acdce49dbc853990297f3', 'src/'),
    # v8.14 (#121): the KTX2 (Basis Universal) and Draco encoders, for compressed GLB and glTF export
    'basis_universal-2.50': ('https://github.com/BinomialLLC/basis_universal.git', 'v2_50', '9bebe16726b3a61c8c213eeee3b7cffb462ef34e', 'webgl/encoder/build/'),
    'draco-1.5.9': ('https://github.com/google/draco.git', '1.5.9', '554628821c3448319d7d4ae48db170b8c63e1aaf', 'javascript/'),
    # v8.15 (#122): OpenCascade, compiled by occt-import-js, for STEP, IGES and BREP files
    'occt-import-js-0.0.23': ('https://github.com/kovacsv/occt-import-js.git', '0.0.23', 'c2148e54b456b571238d35cac037d304053d64b2', 'dist/'),
}
# Changed builds and the upstream files they were made from.
DERIVED = {
    'three-r128/classic/KTX2Loader.js': ['examples/jsm/loaders/KTX2Loader.js'],
    'three-r128/classic/ktx-parse.js': ['examples/jsm/libs/ktx-parse.module.js'],
    'three-r128/classic/zstddec.js': ['examples/jsm/libs/zstddec.module.js'],
    'three-r128/classic/basis_worker.js': ['examples/js/loaders/BasisTextureLoader.js', 'examples/js/libs/basis/basis_transcoder.js'],
}
# Files generated from upstream files by a script in tools/: rebuilt from the official files and
# compared byte for byte (needs Node.js, which GitHub Actions has).
GENERATED = {
    'three-r187/generated/basis_worker.js': ['node', 'tools/make_basis_worker.mjs'],
    'three-r187/generated/worker/OBJLoader.js': ['python3', 'tools/make_worker_loader.py', 'OBJLoader'],
    'three-r187/generated/worker/STLLoader.js': ['python3', 'tools/make_worker_loader.py', 'STLLoader'],
    'three-r187/generated/worker/PLYLoader.js': ['python3', 'tools/make_worker_loader.py', 'PLYLoader'],
    'three-r187/generated/worker/FBXLoader.js': ['python3', 'tools/make_worker_loader.py', 'FBXLoader'],
    'three-r187/generated/worker/NURBSCurve.js': ['python3', 'tools/make_worker_loader.py', 'NURBSCurve'],
    'three-r187/generated/worker/NURBSUtils.js': ['python3', 'tools/make_worker_loader.py', 'NURBSUtils'],
}
# v8.14: the KTX2 encoder's worker is the official basis_encoder.js with Paradigm's message handler after it
GENERATED['basis_universal-2.50/generated/basis_encoder_worker.js'] = ['python3', 'tools/make_basis_encoder_worker.py']
GENERATED_FROM = {'basis_universal-2.50/generated/basis_encoder_worker.js': 'webgl/encoder/build/basis_encoder.js'}
# v8.15: the STEP and IGES reader's worker is the official occt-import-js.js with Paradigm's message handler after it
GENERATED['occt-import-js-0.0.23/generated/occt_worker.js'] = ['python3', 'tools/make_occt_worker.py']
GENERATED_FROM['occt-import-js-0.0.23/generated/occt_worker.js'] = 'dist/occt-import-js.js'
# three-mesh-bvh (v6.11): the repository keeps its casting code as templates and generates a direct and an "_indirect"
# variant of each when it builds, so these are rebuilt from the official templates by tools/make_bvh_generated.py.
for _t in ('core/cast/closestPointToGeometry', 'core/cast/intersectsGeometry', 'core/cast/raycast', 'core/cast/raycastFirst',
           'core/cast/refit', 'core/utils/iterationUtils'):
    for _v, _suffix in (('direct', ''), ('indirect', '_indirect')):
        _g = f'three-mesh-bvh-0.9.18/{_t}{_suffix}.generated.js'
        GENERATED[_g] = ['python3', 'tools/make_bvh_generated.py', _t + '.template.js', _v]
        GENERATED_FROM[_g] = 'src/' + _t + '.template.js'
    for _v, _suffix in (('direct', ''), ('indirect', '_indirect')):
        _g = f'three-mesh-bvh-0.10.0/{_t}{_suffix}.generated.js'
        GENERATED[_g] = ['python3', 'tools/make_bvh_generated.py', _t + '.template.js', _v]
        GENERATED_FROM[_g] = 'src/' + _t + '.template.js'
# v0.10.0 also writes its version into utils/Revision.generated.js, from package.json
GENERATED['three-mesh-bvh-0.10.0/utils/Revision.generated.js'] = ['python3', 'tools/make_bvh_generated.py', 'utils/Revision.template.js', 'direct']
GENERATED_FROM['three-mesh-bvh-0.10.0/utils/Revision.generated.js'] = ['src/utils/Revision.template.js', 'package.json']


def git(*args, cwd=None):
    return subprocess.run(['git', *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def fetch(url, commit, paths, into):
    git('init', '-q', into)
    git('remote', 'add', 'origin', url, cwd=into)
    git('sparse-checkout', 'set', '--no-cone', *['/' + p for p in paths], cwd=into)
    git('fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', commit, cwd=into)
    git('-c', 'advice.detachedHead=false', 'checkout', '-q', 'FETCH_HEAD', cwd=into)
    return git('rev-parse', 'HEAD', cwd=into)


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def main():
    problems, ok, derived_seen = [], 0, 0
    for lib, (url, tag, commit, prefix) in SOURCES.items():
        base = os.path.join(ROOT, 'vendor', lib)
        files = sorted(os.path.relpath(os.path.join(d, f), base).replace(os.sep, '/')
                       for d, _, fs in os.walk(base) for f in fs if f.endswith(('.js', '.wasm', '.hdr')))
        if not os.path.isdir(base):
            continue
        direct = [f for f in files if f'{lib}/{f}' not in DERIVED and f'{lib}/{f}' not in GENERATED]
        sources = sorted({s for k, v in DERIVED.items() if k.startswith(lib + '/') for s in v})
        with tempfile.TemporaryDirectory() as tmp:
            templates = sorted({x for k, v in GENERATED_FROM.items() if k.startswith(lib + '/') for x in ([v] if isinstance(v, str) else v)})
            head = fetch(url, commit, [prefix + f for f in direct] + sources + templates, tmp)
            if head != commit:
                problems.append(f'{lib}: fetched {head}, expected pinned commit {commit}')
            try:
                tagged = git('ls-remote', url, f'refs/tags/{tag}^{{}}') or git('ls-remote', url, f'refs/tags/{tag}')
                if tagged and not tagged.startswith(commit):
                    print(f'note: upstream tag {tag} now points to {tagged.split()[0]}; checked against the pinned commit {commit}')
            except subprocess.CalledProcessError:
                pass
            for f in direct:
                up = os.path.join(tmp, prefix + f)
                if not os.path.exists(up):
                    problems.append(f'vendor/{lib}/{f}: not found upstream at {prefix + f} ({tag})')
                elif sha(up) != sha(os.path.join(base, f)):
                    problems.append(f'vendor/{lib}/{f}: differs from the official {tag} file')
                else:
                    ok += 1
            for g, cmd in GENERATED.items():
                if not g.startswith(lib + '/'):
                    continue
                built = os.path.join(tmp, '_generated.js')
                try:
                    subprocess.run(cmd + [tmp, built], cwd=ROOT, check=True, capture_output=True, text=True)
                except (OSError, subprocess.CalledProcessError) as e:
                    problems.append(f'vendor/{g}: could not rebuild it from the official files ({e})')
                    continue
                if sha(built) != sha(os.path.join(ROOT, 'vendor', g)):
                    problems.append(f'vendor/{g}: differs from the file rebuilt from the official {tag} files')
                else:
                    ok += 1
            for s in sources:
                if not os.path.exists(os.path.join(tmp, s)):
                    problems.append(f'{lib}: upstream source {s} for a changed build is missing')
            derived_seen += sum(1 for k in DERIVED if k.startswith(lib + '/') and os.path.exists(os.path.join(ROOT, 'vendor', k)))
    print(f'Upstream check: {ok} vendored files identical to the official releases.')
    print(f'{derived_seen} changed builds (vendor/three-r128/classic/) are not byte-comparable; review them by reading vendor/README.md.')
    if problems:
        print(f'\n{len(problems)} problem(s):')
        for p in problems:
            print(' - ' + p)
        sys.exit(1)
    print('All upstream checks passed.')


if __name__ == '__main__':
    main()
