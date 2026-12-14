#!/usr/bin/env python3
"""Open broken and hostile model files in Paradigm and check that each is handled safely.

Usage, from the repository root:   python3 tools/hostile_test.py [versions/vX.XX | app]   (default: app)
Needs Playwright for Python with Chromium:  pip install playwright==1.55.0 && python3 -m playwright install chromium

The files are made here, in a temporary folder, so nothing hostile is stored in the repository. For each one the
page must stay responsive, say something (a refusal with a reason, or the opened model), raise no uncaught
error, and never run code from the file (names are checked to stay plain text). The sample models in samples/ are
opened too and must not be refused, so an over-strict check fails the test as well. Run on every push (#125).
"""
import base64, functools, http.server, json, os, random, struct, sys, tempfile, threading, zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XSS = '<img src=x onerror="window.__xss=1"><script>window.__xss=2</script>'


def glb(doc, binary=b''):
    j = json.dumps(doc).encode()
    j += b' ' * ((4 - len(j) % 4) % 4)
    binary += b'\0' * ((4 - len(binary) % 4) % 4)
    chunks = struct.pack('<II', len(j), 0x4E4F534A) + j + (struct.pack('<II', len(binary), 0x004E4942) + binary if binary else b'')
    return struct.pack('<III', 0x46546C67, 2, 12 + len(chunks)) + chunks


def triangle(name='Triangle', material='Material'):
    pos = struct.pack('<9f', 0, 0, 0, 1, 0, 0, 0, 1, 0)
    return {'asset': {'version': '2.0'}, 'scene': 0, 'scenes': [{'nodes': [0]}],
            'nodes': [{'mesh': 0, 'name': name}], 'materials': [{'name': material}],
            'meshes': [{'name': name, 'primitives': [{'attributes': {'POSITION': 0}, 'material': 0}]}],
            'buffers': [{'byteLength': len(pos)}], 'bufferViews': [{'buffer': 0, 'byteLength': len(pos)}],
            'accessors': [{'bufferView': 0, 'componentType': 5126, 'count': 3, 'type': 'VEC3', 'min': [0, 0, 0], 'max': [1, 1, 0]}]}, pos


def png_header(w, h):
    ihdr = struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0)
    return b'\x89PNG\r\n\x1a\n' + struct.pack('>I', 13) + b'IHDR' + ihdr + struct.pack('>I', zlib.crc32(b'IHDR' + ihdr))


def fbx_node(name, props, end_base):
    """A 7.4 binary FBX node whose only property is given raw; end offset computed from end_base."""
    body = props
    head_len = 13 + len(name)
    end = end_base + head_len + len(body)
    return struct.pack('<IIIB', end, 1, len(body), len(name)) + name + body


def files():
    r = random.Random(125)
    noise = bytes(r.getrandbits(8) for _ in range(4096))
    doc, pos = triangle()
    ok = glb(doc, pos)
    out = {
        'empty.glb': b'',
        'noise.glb': noise,
        'cut-short.glb': ok[:len(ok) // 2],
        'scene-past-end.glb': struct.pack('<III', 0x46546C67, 2, 1000) + struct.pack('<II', 900, 0x4E4F534A) + b'{}',
        'not-json.gltf': b'hello, this is not a model',
    }
    d, p = triangle(); d['accessors'][0]['count'] = 2_000_000_000
    out['huge-accessor.glb'] = glb(d, p)
    d, p = triangle(); d['bufferViews'][0]['extensions'] = {'EXT_meshopt_compression': {'buffer': 0, 'byteLength': 36, 'count': 1_000_000_000, 'byteStride': 12, 'mode': 'ATTRIBUTES'}}
    out['meshopt-bomb.glb'] = glb(d, p)
    d, p = triangle(); d['nodes'] = [{'children': [i + 1]} for i in range(4000)] + [{'mesh': 0}]; d['scenes'] = [{'nodes': [0]}]
    out['nested-4000-deep.glb'] = glb(d, p)
    d, p = triangle(); d['nodes'] = [{'children': [1]}, {'children': [0], 'mesh': 0}]
    out['loop.glb'] = glb(d, p)
    d, p = triangle(); d['nodes'] = [{'mesh': 0}] * 250_000; d['scenes'] = [{'nodes': list(range(250_000))}]
    out['250k-objects.glb'] = glb(d, p)
    d, p = triangle(); img = png_header(100_000, 100_000)
    d['images'] = [{'bufferView': 1, 'mimeType': 'image/png'}]; d['bufferViews'].append({'buffer': 0, 'byteOffset': len(p), 'byteLength': len(img)})
    d['textures'] = [{'source': 0}]; d['materials'][0]['pbrMetallicRoughness'] = {'baseColorTexture': {'index': 0}}
    d['buffers'][0]['byteLength'] = len(p) + len(img)
    out['huge-texture.glb'] = glb(d, p + img)
    d, p = triangle(); d['buffers'][0]['uri'] = 'data:application/octet-stream;base64,' + base64.b64encode(p).decode()
    d['images'] = [{'uri': 'data:image/png;base64,' + base64.b64encode(png_header(60_000, 60_000)).decode()}]
    d['textures'] = [{'source': 0}]; d['materials'][0]['pbrMetallicRoughness'] = {'baseColorTexture': {'index': 0}}
    out['huge-texture.gltf'] = json.dumps(d).encode()
    # FBX: an array that claims two billion doubles, and a node that ends past the end of the file
    hdr = b'Kaydara FBX Binary  \x00\x1a\x00' + struct.pack('<I', 7400)
    arr = b'd' + struct.pack('<III', 2_000_000_000, 1, 16) + zlib.compress(b'\0' * 8)[:16].ljust(16, b'\0')
    out['fbx-bomb.fbx'] = hdr + fbx_node(b'Vertices', arr, len(hdr)) + b'\0' * 13 + b'\0' * 200
    out['fbx-cut-short.fbx'] = hdr + struct.pack('<IIIB', 10_000_000, 0, 0, 5) + b'Model' + b'\0' * 64
    # a 3MF whose directory says one file unpacks to 4 GB, and another that is only noise
    name = b'3D/3dmodel.model'
    data = zlib.compress(b'<model/>')[2:-4]
    local = struct.pack('<IHHHHHIIIHH', 0x04034B50, 20, 0, 8, 0, 0, 0, len(data), 0xFFFFFFF0, len(name), 0) + name + data
    cen = struct.pack('<IHHHHHHIIIHHHHHII', 0x02014B50, 20, 20, 0, 8, 0, 0, 0, len(data), 0xFFFFFFF0, len(name), 0, 0, 0, 0, 0, 0) + name
    out['zip-bomb.3mf'] = local + cen + struct.pack('<IHHHHIIH', 0x06054B50, 0, 0, 1, 1, len(cen), len(local), 0)
    out['noise.3mf'] = noise
    out['noise.usdz'] = noise
    out['noise.fbx'] = noise
    out['noise.dae'] = noise
    out['noise.obj'] = noise
    # STL and PLY whose counts are lies
    out['stl-lies.stl'] = b'\0' * 80 + struct.pack('<I', 100_000_000) + b'\0' * 50
    out['ply-lies.ply'] = b'ply\nformat binary_little_endian 1.0\nelement vertex 1000000000\nproperty float x\nproperty float y\nproperty float z\nend_header\n' + b'\0' * 24
    # names that try to become HTML: must stay text
    d, p = triangle(XSS, XSS)
    out['xss-names.glb'] = glb(d, p)
    # v8.15: CAD files and VRM avatars. CAD files that aren't, or that are cut off after their header, must be refused
    # with a reason; a VRM avatar whose details are HTML and a javascript: link must show them as plain text
    out['noise.step'] = noise
    out['noise.igs'] = noise
    out['noise.brep'] = noise
    out['header-only.step'] = b'ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION((\'\'),\'2;1\');\n' + noise[:512]
    out['iges-start-only.igs'] = (b' ' * 72 + b'S      1\n') + noise[:400]
    d, p = triangle()
    d['extensionsUsed'] = ['VRMC_vrm']
    d['extensions'] = {'VRMC_vrm': {'specVersion': '1.0', 'meta': {'name': XSS, 'authors': [XSS], 'licenseUrl': 'javascript:window.__xss=3',
                                                                    'avatarPermission': XSS, 'commercialUsage': 'corporation', 'version': XSS}}}
    out['xss-avatar.vrm'] = glb(d, p)
    d, p = triangle()
    d['extensions'] = {'VRM': {'meta': {'title': XSS, 'author': XSS, 'licenseName': XSS, 'otherLicenseUrl': 'javascript:window.__xss=4'}}}
    out['xss-avatar-0.vrm'] = glb(d, p)
    # v8.16 (#188): a glTF whose buffer and texture are in files that weren't opened with it. Paradigm must say what's
    # missing and must never ask the website for them, since that would send the file names to the server
    d, p = triangle()
    d['buffers'][0]['uri'] = 'private-name-buffer.bin'
    d['images'] = [{'uri': 'private-name-texture.png'}]
    d['textures'] = [{'source': 0}]
    d['materials'][0]['pbrMetallicRoughness'] = {'baseColorTexture': {'index': 0}}
    out['missing-files.gltf'] = json.dumps(d).encode()
    # v8.23 (#227): archives. A .zip whose directory says it unpacks to 4 GB, one with 6,000 entries, one that's only noise,
    # one with a path that climbs out of its folder, a .zip inside a .zip, and Unity packages that are noise or claim 4 GB
    out['zip-bomb.zip'] = out['zip-bomb.3mf'].replace(b'3D/3dmodel.model', b'big/model123.glb')
    many = b''
    cen = b''
    for i in range(6000):
        nm = ('f%d.obj' % i).encode()
        cen += struct.pack('<IHHHHHHIIIHHHHHII', 0x02014B50, 20, 20, 0, 0, 0, 0, zlib.crc32(b''), 0, 0, len(nm), 0, 0, 0, 0, 0, len(many)) + nm
        many += struct.pack('<IHHHHHIIIHH', 0x04034B50, 20, 0, 0, 0, 0, zlib.crc32(b''), 0, 0, len(nm), 0) + nm
    out['many-files.zip'] = many + cen + struct.pack('<IHHHHIIH', 0x06054B50, 0, 0, 6000, 6000, len(cen), len(many), 0)
    out['noise.zip'] = b'PK\x03\x04' + noise
    def stored(entries):
        loc = cen = b''
        for nm, data in entries:
            nm = nm.encode()
            c = zlib.crc32(data)
            cen += struct.pack('<IHHHHHHIIIHHHHHII', 0x02014B50, 20, 20, 0, 0, 0, 0, c, len(data), len(data), len(nm), 0, 0, 0, 0, 0, len(loc)) + nm
            loc += struct.pack('<IHHHHHIIIHH', 0x04034B50, 20, 0, 0, 0, 0, c, len(data), len(data), len(nm), 0) + nm + data
        return loc + cen + struct.pack('<IHHHHIIH', 0x06054B50, 0, 0, len(entries), len(entries), len(cen), len(loc), 0)
    out['climbing-path.zip'] = stored([('../../outside/evil.gltf', out['missing-files.gltf'])])
    out['zip-in-zip.zip'] = stored([('inner.zip', out['zip-bomb.zip'])])
    out['noise.unitypackage'] = b'\x1f\x8b' + noise
    out['claims-4gb.unitypackage'] = b'\x1f\x8b\x08\x00' + noise[:200] + struct.pack('<II', 0, 0xFFFFFFF0)
    return out


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    h = functools.partial(Quiet, directory=ROOT)
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def main():
    from playwright.sync_api import sync_playwright
    target = (sys.argv[1] if len(sys.argv) > 1 else 'app').strip('/')
    srv = serve()
    url = f'http://127.0.0.1:{srv.server_address[1]}/{target}/index.html'
    tmp = tempfile.mkdtemp(prefix='paradigm-hostile-')
    fails = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        # the hostile files, then real models that must still open (so a check that is too strict fails too)
        good = {n: open(os.path.join(ROOT, 'samples', n), 'rb').read() for n in sorted(os.listdir(os.path.join(ROOT, 'samples'))) if n.endswith('.glb')}
        for name, data in list(files().items()) + [('good:' + n, d) for n, d in good.items()]:
            must_open = name.startswith('good:')
            name = name.replace('good:', '')
            path = os.path.join(tmp, name)
            open(path, 'wb').write(data)
            ctx = b.new_context(viewport={'width': 1280, 'height': 800})
            # the installable app's service worker isn't needed here
            ctx.route('**/sw.js', lambda r: r.abort())
            pg = ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            leaks = []
            pg.on('request', lambda r: 'private-name' in r.url and leaks.append(r.url))
            pg.add_init_script("try{localStorage.setItem('paradigm.engine','webgl');localStorage.setItem('paradigm.save','0')}catch(e){}")
            pg.goto(url)
            pg.wait_for_selector('#bHomeX', timeout=90000)
            pg.wait_for_timeout(500)
            pg.set_input_files('#file', path)
            said = ''
            for _ in range(60):
                pg.wait_for_timeout(500)
                said = pg.evaluate("()=>document.getElementById('hint').textContent.trim()")
                busy = pg.evaluate("()=>{const b=document.getElementById('prog');return !!(b&&!b.hidden&&b.classList.contains('on'))}")
                if said and not busy and not said.endswith('…'):
                    break
            # show names where Paradigm lists them (the Studio's object list, the Inspector's objects)
            for ws in ('edit', 'inspect'):
                pg.evaluate("w=>{const b=document.querySelector('.ws [data-w='+w+']');b&&b.click()}", ws)
                pg.wait_for_timeout(400)
            alive = pg.evaluate('() => 1 + 1') == 2
            xss = pg.evaluate("() => window.__xss || document.querySelectorAll('[onerror]').length || document.querySelectorAll('a[href^=\"javascript\"]').length")
            problems = []
            if not alive:
                problems.append('page stopped responding')
            if not said:
                problems.append('nothing was said')
            if errs:
                problems.append('uncaught error: ' + errs[0])
            if xss:
                problems.append('code from the file ran')
            if leaks:
                problems.append('a name from the file was sent to the site: ' + leaks[0])
            if must_open and said.startswith('Could not open'):
                problems.append('a real model was refused')
            print(('FAIL ' if problems else 'ok   ') + ('(real) ' if must_open else '') + name.ljust(24) + (' | '.join(problems) or said)[:150])
            if problems:
                fails.append(name)
            ctx.close()
        b.close()
    srv.shutdown()
    if fails:
        raise SystemExit(f'{len(fails)} hostile file(s) not handled safely: ' + ', '.join(fails))
    print('All hostile files handled safely.')


if __name__ == '__main__':
    main()
