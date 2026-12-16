#!/usr/bin/env python3
"""Paradigm security checks. Run from the repository root: python3 tools/verify.py

Fails (exit code 1) if:
  1. a file in vendor/ does not match the SHA-256 recorded in vendor/README.md,
     or a vendored .js/.wasm/.woff file has no recorded checksum
  2. a version's inline script does not match the sha256 hash pinned in its
     Content Security Policy (v3.03 and later, and the patched v1.01 to v3.02)
  3. a version loads a script from another site without a valid integrity hash,
     or has no Content Security Policy at all
  4. an integrity hash written inside a page doesn't match the vendored file: in its
     script (v4.05 and later pin every decoder file this way), in its import map
     (v5.00 and later pin every three.js module there), or on a script tag; or a page
     with an import map leaves one of the vendored three.js modules unpinned (or, from
     v6.11, one of the three-mesh-bvh or three-gpu-pathtracer modules, when it maps them, scoped entries included)
  5. app/ is not the latest version, built by tools/make_app.py
  6. index.html (the home page) is not what tools/make_index.py builds, or its script isn't pinned
Uses only the Python standard library, so it runs anywhere, including GitHub Actions.
"""
import base64, hashlib, json, os, posixpath, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Remote script prefixes allowed in old versions, and where the verified copy of each lives
CDN = {
    'https://cdn.jsdelivr.net/npm/three@0.128.0/': 'vendor/three-r128/',
    'https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/': 'vendor/jszip-3.10.1/',
}
problems, notes = [], []
pinned_count = [0]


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
            if f.endswith(('.js', '.wasm', '.woff', '.woff2', '.hdr', '.data', '.tflite', '.binarypb')):
                rel = os.path.relpath(os.path.join(d, f), os.path.join(ROOT, 'vendor')).replace(os.sep, '/')
                if rel not in recorded:
                    problems.append(f'vendor/{rel}: no checksum recorded in vendor/README.md')
    notes.append(f'{len(recorded)} vendored files checked')


# Modules added to vendor/ after a version was released. Released versions are never changed, so a page only has to pin
# the vendored modules that existed when it was made: a module listed here is required from its version on.
ADDED_IN = {
    **{f'vendor/three-r187/examples/jsm/{m}.js': (6, 7) for m in (
        'loaders/HDRLoader', 'math/SimplexNoise', 'postprocessing/BokehPass', 'postprocessing/EffectComposer',
        'postprocessing/GTAOPass', 'postprocessing/MaskPass', 'postprocessing/OutputPass', 'postprocessing/Pass',
        'postprocessing/RenderPass', 'postprocessing/ShaderPass', 'postprocessing/UnrealBloomPass', 'shaders/BokehShader',
        'shaders/CopyShader', 'shaders/GTAOShader', 'shaders/LuminosityHighPassShader', 'shaders/OutputShader',
        'shaders/PoissonDenoiseShader', 'shaders/HorizontalBlurShader', 'shaders/VerticalBlurShader')},
    # v6.16: three.js's WebGPU renderer (#138)
    'vendor/three-r187/build/three.webgpu.js': (6, 16), 'vendor/three-r187/build/three.tsl.js': (6, 16),
    # v6.18: the Lighting effects on WebGPU (#138)
    **{f'vendor/three-r187/examples/jsm/tsl/display/{m}.js': (6, 18) for m in ('SSAONode', 'depthAwareBlur', 'BloomNode', 'DepthOfFieldNode', 'GaussianBlurNode')},
    # v6.19: live global illumination and reflections on WebGPU (#138)
    **{f'vendor/three-r187/examples/jsm/tsl/{m}.js': (6, 19) for m in ('display/SSGINode', 'display/SSRNode', 'display/TRAANode', 'display/boxBlur', 'display/ImportanceSampledEnvironment', 'utils/TAAUtils', 'utils/RNoise', 'utils/SpecularHelpers')},
    # v7.06: model export (#123)
    'vendor/three-r187/examples/jsm/controls/TransformControls.js': (8, 0),
    **{f'vendor/three-r187/examples/jsm/loaders/{m}.js': (7, 7) for m in ('3MFLoader', 'ColladaLoader', 'USDLoader', 'usd/USDAParser', 'usd/USDCParser', 'usd/USDComposer', 'collada/ColladaParser', 'collada/ColladaComposer')},
    **{f'vendor/three-r187/examples/jsm/exporters/{m}.js': (7, 6) for m in ('GLTFExporter', 'OBJExporter', 'STLExporter', 'USDZExporter', 'PLYExporter')},
}


def too_new(p, rel):
    """True when vendored module p was added after the version of page rel (app/ counts as the newest)."""
    since = ADDED_IN.get(p)
    m = re.match(r'versions/v(\d+)\.(\d+)/', rel)
    return bool(since and m and (int(m.group(1)), int(m.group(2))) < since)


def pin_ok(rel, f, local, h):
    """One integrity hash pinned by a page: the vendored file it names must exist and match."""
    if not os.path.exists(os.path.join(ROOT, local)):
        problems.append(f'{rel}: pins {f}, but {local} does not exist')
    elif b64('sha384', open(os.path.join(ROOT, local), 'rb').read()) != h:
        problems.append(f'{rel}: integrity hash for {f} does not match {local}')
    else:
        pinned_count[0] += 1


def check_page(rel):
    t = open(os.path.join(ROOT, rel), encoding='utf-8').read()
    m = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)"', t)
    if not m:
        problems.append(f'{rel}: no Content Security Policy')
        return
    csp = m.group(1)
    pinned = set(re.findall(r"'sha256-([A-Za-z0-9+/=]+)'", csp))
    # every inline script, the import map included, must be pinned by the policy
    for body in re.findall(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', t, re.S):
        h = b64('sha256', body.encode('utf-8'))
        if h not in pinned:
            problems.append(f'{rel}: inline script hash sha256-{h} is not in its policy (run: python3 tools/csp.py {rel})')
    # v8.10 and later forbid inline styles: every <style> block is pinned in style-src and no element has a style attribute
    ss = re.search(r"style-src ([^;]*)", csp)
    if ss and "'unsafe-inline'" not in ss.group(1):
        spin = set(re.findall(r"'sha256-([A-Za-z0-9+/=]+)'", ss.group(1)))
        for body in re.findall(r'<style[^>]*>(.*?)</style>', t, re.S):
            h = b64('sha256', body.encode('utf-8'))
            if h not in spin:
                problems.append(f'{rel}: <style> hash sha256-{h} is not in its policy (run: python3 tools/csp.py {rel})')
        if re.search(r'<[a-zA-Z][^>]*\sstyle="', re.sub(r'<script[^>]*>.*?</script>', '', t, flags=re.S)):
            problems.append(f'{rel}: an element has a style attribute, which its policy blocks')
    here = posixpath.dirname(rel.replace(os.sep, '/'))
    # integrity hashes written inside the page's scripts (v4.05 and later): each must match its vendored file.
    # Short paths are relative to the three.js folder the script names (three-r128 before v5.00).
    for script in re.findall(r'<script>(.*?)</script>', t, re.S):
        named = re.search(r'vendor/(three-r\d+)/', script)
        lib = named.group(1) if named else 'three-r128'
        # v8.14 and v8.15 add the KTX2 and Draco encoders, OpenCascade (STEP and IGES) and three-vrm, pinned the same way;
        # v9.12 adds MediaPipe Pose (animating from a video)
        for f, h in re.findall(r"['\"]((?:three-r\d+|jszip-[0-9.]+|meshoptimizer-[0-9.]+|basis_universal-[0-9.]+|draco-[0-9.]+|occt-import-js-[0-9.]+|three-vrm-[0-9.]+|mediapipe-(?:pose|hands)-[0-9.]+|onnxruntime-web-[0-9.]+|opencv-zoo-[0-9]+)/[^'\"]+|(?:examples|classic|build|generated)/[^'\"]+)['\"]\s*[:,]\s*['\"]sha384-([A-Za-z0-9+/=]+)['\"]", script):
            pin_ok(rel, f, 'vendor/' + (f if f.startswith(('three-r', 'jszip-', 'meshoptimizer-', 'basis_universal-', 'draco-', 'occt-import-js-', 'three-vrm-', 'mediapipe-pose-', 'mediapipe-hands-', 'onnxruntime-web-', 'opencv-zoo-')) else lib + '/' + f), h)
    # import maps (v5.00 and later): every module they pin must match, and every vendored module must be pinned
    for body in re.findall(r'<script type="importmap">(.*?)</script>', t, re.S):
        imap = json.loads(body)
        pins = imap.get('integrity', {})
        for url, h in pins.items():
            pin_ok(rel, url, posixpath.normpath(posixpath.join(here, url)), h[len('sha384-'):] if h.startswith('sha384-') else h)
        libs = set()
        # scoped entries (v6.21: the WebGPU path tracer gets its own three-mesh-bvh) are checked like the top-level ones
        entries = list(imap.get('imports', {}).items()) + [(f'{spec} (in {scope})', url) for scope, m in imap.get('scopes', {}).items() for spec, url in m.items()]
        for scope in imap.get('scopes', {}):
            if not posixpath.normpath(posixpath.join(here, scope)).startswith('vendor/'):
                problems.append(f'{rel}: import map scope {scope} is outside vendor/')
        for spec, url in entries:
            target = posixpath.normpath(posixpath.join(here, url))
            if not target.startswith('vendor/'):
                problems.append(f'{rel}: import map entry {spec} points outside vendor/')
            elif re.match(r'vendor/(three-r\d+|three-mesh-bvh-|three-gpu-pathtracer-)', target):
                libs.add(target.split('/')[1])  # module libraries: every module in them must be pinned
            elif posixpath.relpath(target, here) not in pins and posixpath.normpath(posixpath.join(here, url)) not in {posixpath.normpath(posixpath.join(here, u)) for u in pins}:
                problems.append(f'{rel}: the module {target} is not pinned in the import map')
        pinned_local = {posixpath.normpath(posixpath.join(here, u)) for u in pins}
        for lib in sorted(libs):
            for d, _, fs in os.walk(os.path.join(ROOT, 'vendor', lib)):
                for f in fs:
                    p = os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/')
                    # decoder files and the generated KTX2 worker are not modules; the page's script pins those
                    if f.endswith('.js') and not re.search(r'/(libs/draco|libs/basis|generated)/', p) and p not in pinned_local \
                            and not too_new(p, rel):
                        problems.append(f'{rel}: the module {p} is not pinned in the import map')
    # local script tags with an integrity hash (JSZip from v5.00)
    for tag in re.findall(r'<script\b[^>]*\bsrc="(?!https?://)[^"]+"[^>]*>', t):
        url = re.search(r'src="([^"]+)"', tag).group(1)
        integ = re.search(r'integrity="sha384-([^"]+)"', tag)
        if integ:
            pin_ok(rel, url, posixpath.normpath(posixpath.join(here, url)), integ.group(1))
    # scripts from other sites (versions before v3.03)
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


def check_index():
    """The home page lists every version with its changelog: it must be rebuilt whenever a version, the changelog or tools/stable.txt changes."""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import make_index
    if open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read() != make_index.build():
        problems.append('index.html is out of date; run: python3 tools/make_index.py')
    check_page('index.html')
    notes.append('home page matches the changelog')


def check_labels(rel):
    # v8.16: the browser tab title and both version labels name the page's own version. The tab title had read
    # "Paradigm v6.20" since v6.20, and the phone header's label was left at v8.15 in the first v8.16 draft.
    v = rel.replace(os.sep, '/').split('/')[1]
    if tuple(int(x) for x in v[1:].split('.')) < (8, 16):
        return
    t = open(os.path.join(ROOT, rel), encoding='utf-8').read()
    for what, pat in (('title', r'<title>Paradigm (v[\d.]+) '), ('header label', r'<small class="ver">(v[\d.]+)<'),
                      ('phone header label', r'<small class="v2">Paradigm (v[\d.]+)<')):
        m = re.search(pat, t)
        if not m or m.group(1) != v:
            problems.append(f'{rel}: the {what} says {m.group(1) if m else "nothing"}, not {v}')


def main():
    check_vendor()
    pages = sorted(os.path.join('versions', v, 'index.html') for v in os.listdir(os.path.join(ROOT, 'versions')) if re.fullmatch(r'v\d+\.\d+', v)
                   if os.path.exists(os.path.join(ROOT, 'versions', v, 'index.html')))
    for p in pages:
        check_page(p)
        check_labels(p)
    notes.append(f'{len(pages)} versions checked')
    notes.append(f'{pinned_count[0]} in-page integrity hashes checked')
    check_app(pages)
    check_index()
    print('Paradigm security checks: ' + ', '.join(notes))
    if problems:
        print(f'\n{len(problems)} problem(s):')
        for p in problems:
            print(' - ' + p)
        sys.exit(1)
    print('All checks passed.')


if __name__ == '__main__':
    main()
