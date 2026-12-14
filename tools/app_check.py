#!/usr/bin/env python3
"""Open Paradigm's exports in the apps they are made for, and check they arrive as the model looks on screen.

Usage, from the repository root:   python3 tools/app_check.py [versions/vX.XX | app]   (default: app)
Needs Playwright for Python with Chromium, Blender as a Python module and Pixar's USD library:
    pip install playwright==1.55.0 bpy==5.3.1 usd-core==26.11 && python3 -m playwright install chromium
(bpy 5.3 needs Python 3.13.)

For each model (the samples in samples/, the built-in torus knot, and two small test models made here: a skinned arm
under a scaled node, a shape-keyed box, and a plain pole rigged in Paradigm's Studio, bent and animated (v8.20, v8.24)) Paradigm exports, with the animation paused:
  - OBJ, which is plain points in the pose on screen: the reference
  - FBX, the Unreal Engine ZIP's FBX (centimetres) and the FBX inside the Unity package, each opened in Blender with
    Blender's own FBX importer, animation off: every point must land where the reference has it (Blender reads all three
    into metres, so they are compared as they come in)
  - USDZ, opened with Blender's USD importer and compared the same way, and checked with USD's own validators
  - the Blender ZIP: its setup script is run in Blender and must leave a camera, the lights at a visible strength,
    the world and Cycles set up, and (for a model without animation) the model where the reference has it
A point counts as wrong when it is more than 0.01% of the model's size away. Added in v8.13, when these checks found
FBX skeletons falling apart in Blender and static formats written in the bind pose.
"""
import functools, http.server, json, math, os, shutil, struct, subprocess, sys, tarfile, tempfile, threading, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOL = 1e-4


# ---------- inside Blender (this file runs itself with --blender) ----------
def blender_side(kind, path, out):
    import bpy, runpy
    bpy.ops.wm.read_factory_settings(use_empty=True)
    info = {}
    if kind == 'setup':
        sys.argv = [path]
        runpy.run_path(path, run_name='__main__')
        sc = bpy.context.scene
        info = {'camera': bool(sc.camera), 'world': bool(sc.world), 'engine': sc.render.engine,
                'lights': [(o.data.type, o.data.energy) for o in sc.objects if o.type == 'LIGHT'],
                'animated': any(o.animation_data and o.animation_data.action for o in sc.objects)}
    elif path.lower().endswith('.fbx'):
        bpy.ops.import_scene.fbx(filepath=path, use_anim=False)
    else:
        bpy.ops.wm.usd_import(filepath=path)
    for o in bpy.context.scene.objects:
        if o.animation_data:
            o.animation_data.action = None
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    meshes = []
    for o in bpy.context.scene.objects:
        if o.type != 'MESH':
            continue
        oe = o.evaluated_get(dg)
        m = oe.to_mesh()
        meshes.append([list(oe.matrix_world @ v.co) for v in m.vertices])
        oe.to_mesh_clear()
    json.dump({'meshes': meshes, 'info': info}, open(out, 'w'))


# ---------- test models ----------
def glb(doc, binary):
    j = json.dumps(doc).encode()
    j += b' ' * ((4 - len(j) % 4) % 4)
    binary += b'\0' * ((4 - len(binary) % 4) % 4)
    chunks = struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(binary), 0x004E4942) + binary
    return struct.pack('<III', 0x46546C67, 2, 12 + len(chunks)) + chunks


class Buf:
    def __init__(self):
        self.b, self.views, self.acc = b'', [], []

    def add(self, data, ctype, typ, count, mn=None, mx=None, target=None):
        while len(self.b) % 4:
            self.b += b'\0'
        v = {'buffer': 0, 'byteOffset': len(self.b), 'byteLength': len(data)}
        if target:
            v['target'] = target
        self.views.append(v)
        self.b += data
        a = {'bufferView': len(self.views) - 1, 'componentType': ctype, 'count': count, 'type': typ}
        if mn is not None:
            a['min'], a['max'] = mn, mx
        self.acc.append(a)
        return len(self.acc) - 1


def box(sx, sy, sz, ny, y0=0.0):
    """A box from y0 to y0+sy cut into ny rings, as positions and triangle indices."""
    P, I = [], []
    for k in range(ny + 1):
        y = y0 + sy * k / ny
        for x, z in ((-sx, -sz), (sx, -sz), (sx, sz), (-sx, sz)):
            P.append((x, y, z))
    for k in range(ny):
        for s in range(4):
            a, b, c, d = 4 * k + s, 4 * k + (s + 1) % 4, 4 * (k + 1) + (s + 1) % 4, 4 * (k + 1) + s
            I += [a, c, b, a, d, c]
    I += [0, 1, 2, 0, 2, 3, 4 * ny, 4 * ny + 2, 4 * ny + 1, 4 * ny, 4 * ny + 3, 4 * ny + 2]
    return P, I


def mat_trs(t=(0, 0, 0), q=(0, 0, 0, 1), s=1.0):
    x, y, z, w = q
    r = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
         [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
         [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    return [[r[i][j] * s for j in range(3)] + [t[i]] for i in range(3)] + [[0, 0, 0, 1]]


def mmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def minv_rigid_scaled(m):
    s = math.sqrt(sum(m[i][0] ** 2 for i in range(3)))
    r = [[m[j][i] / (s * s) for j in range(3)] for i in range(3)]
    t = [-sum(r[i][k] * m[k][3] for k in range(3)) for i in range(3)]
    return [r[i] + [t[i]] for i in range(3)] + [[0, 0, 0, 1]]


def rig_model():
    """An arm of three bones under a node scaled to a quarter, bound straight and posed bent: the kind of skeleton that fell
    apart in Blender before v8.13."""
    P, I = box(.2, 3, .2, 12)
    joints, weights = [], []
    for x, y, z in P:
        t = y / 1.5
        if t < 1:
            joints.append((0, 1, 0, 0)); weights.append((1 - t, t, 0, 0))
        else:
            joints.append((1, 2, 0, 0)); weights.append((2 - t, t - 1, 0, 0))
    bf = Buf()
    pos = bf.add(struct.pack('<%df' % (3 * len(P)), *[c for p in P for c in p]), 5126, 'VEC3', len(P),
                 [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)], 34962)
    idx = bf.add(struct.pack('<%dH' % len(I), *I), 5123, 'SCALAR', len(I), target=34963)
    jn = bf.add(struct.pack('<%dB' % (4 * len(P)), *[c for j in joints for c in j]), 5121, 'VEC4', len(P), target=34962)
    wt = bf.add(struct.pack('<%df' % (4 * len(P)), *[c for w in weights for c in w]), 5126, 'VEC4', len(P), target=34962)
    # bind: bones straight up the Y axis, 1.5 apart, under the quarter-scale node; inverse bind matrices from that pose
    holder = mat_trs(s=.25)
    binds = [mmul(holder, mat_trs((0, 1.5 * i, 0))) for i in range(3)]
    ibm = [minv_rigid_scaled(b) for b in binds]
    ib = bf.add(struct.pack('<48f', *[m[r][c] for m in ibm for c in range(4) for r in range(4)]), 5126, 'MAT4', 3)
    a = math.radians(35)
    q = (0, 0, math.sin(a / 2), math.cos(a / 2))
    doc = {'asset': {'version': '2.0'}, 'scene': 0, 'scenes': [{'nodes': [0]}],
           'nodes': [{'name': 'Holder', 'scale': [.25] * 3, 'children': [1, 4]},
                     {'name': 'Shoulder', 'children': [2]},
                     {'name': 'Elbow', 'translation': [0, 1.5, 0], 'rotation': list(q), 'children': [3]},
                     {'name': 'Wrist', 'translation': [0, 1.5, 0], 'rotation': list(q)},
                     {'name': 'Arm', 'mesh': 0, 'skin': 0}],
           'skins': [{'joints': [1, 2, 3], 'inverseBindMatrices': ib}],
           'meshes': [{'name': 'Arm', 'primitives': [{'attributes': {'POSITION': pos, 'JOINTS_0': jn, 'WEIGHTS_0': wt}, 'indices': idx}]}],
           'buffers': [{'byteLength': 0}], 'bufferViews': bf.views, 'accessors': bf.acc}
    doc['buffers'][0]['byteLength'] = len(bf.b) + (-len(bf.b)) % 4
    return glb(doc, bf.b)


def shape_model():
    """A box with one shape key set to 60%: formats without shape keys must show it as it looks."""
    P, I = box(.5, 1, .5, 1, -.5)
    D = [(0.6 * x, 0.8 if y > 0 else 0, 0.6 * z) for x, y, z in P]
    bf = Buf()
    pos = bf.add(struct.pack('<%df' % (3 * len(P)), *[c for p in P for c in p]), 5126, 'VEC3', len(P), [-.5] * 3, [.5] * 3, 34962)
    dp = bf.add(struct.pack('<%df' % (3 * len(D)), *[c for p in D for c in p]), 5126, 'VEC3', len(D),
                [min(p[i] for p in D) for i in range(3)], [max(p[i] for p in D) for i in range(3)], 34962)
    idx = bf.add(struct.pack('<%dH' % len(I), *I), 5123, 'SCALAR', len(I), target=34963)
    doc = {'asset': {'version': '2.0'}, 'scene': 0, 'scenes': [{'nodes': [0]}],
           'nodes': [{'name': 'Box', 'mesh': 0}],
           'meshes': [{'name': 'Box', 'weights': [.6], 'extras': {'targetNames': ['Stretch']},
                       'primitives': [{'attributes': {'POSITION': pos}, 'indices': idx, 'targets': [{'POSITION': dp}]}]}],
           'buffers': [{'byteLength': len(bf.b) + (-len(bf.b)) % 4}], 'bufferViews': bf.views, 'accessors': bf.acc}
    return glb(doc, bf.b)



def pole_model():
    """A plain pole in 24 rings with no skeleton: the test rigs it in Paradigm's Studio (v8.19) and bends it."""
    P, I = box(.15, 2, .15, 24, 0)
    bf = Buf()
    pos = bf.add(struct.pack('<%df' % (3 * len(P)), *[c for p in P for c in p]), 5126, 'VEC3', len(P), [-.15, 0, -.15], [.15, 2, .15], 34962)
    idx = bf.add(struct.pack('<%dH' % len(I), *I), 5123, 'SCALAR', len(I), target=34963)
    doc = {'asset': {'version': '2.0'}, 'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'name': 'Pole', 'mesh': 0}],
           'meshes': [{'name': 'Pole', 'primitives': [{'attributes': {'POSITION': pos}, 'indices': idx}]}],
           'buffers': [{'byteLength': len(bf.b) + (-len(bf.b)) % 4}], 'bufferViews': bf.views, 'accessors': bf.acc}
    return glb(doc, bf.b)


def rig_here(pg):
    """Studio › Rig: a six-joint chain, built, and one bone turned 40° with the Object fields, so exports carry a posed skin."""
    pg.evaluate("()=>document.querySelector('.ws [data-w=edit]').click()")
    pg.wait_for_timeout(800)
    pg.evaluate("""()=>{document.getElementById('tRig').click();const t=document.getElementById('rgT');t.value='c';t.dispatchEvent(new Event('change'));
      const n=document.getElementById('rgN');n.value='6';document.getElementById('rgStart').click()}""")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>document.getElementById('rgBuild').click()")
    pg.wait_for_timeout(1500)
    pg.evaluate("""()=>{const b=document.getElementById('rgBone');b.value='2';b.dispatchEvent(new Event('change'));
      const i=document.querySelector('#obBox .xyz[data-k=rotation] input[data-i="2"]');i.value='40';i.dispatchEvent(new Event('change'))}""")
    pg.wait_for_timeout(800)
    # v8.24: an animation made here: that pose keyed at 0 s, the next bone turned too and keyed at 1 s, then back to 0 s,
    # so the exports carry a made animation and show its first moment, which is what Blender shows on its first frame
    pg.evaluate("""()=>{const c=id=>document.getElementById(id).click(),T=t=>{const s=document.getElementById('anT');s.value=t;s.dispatchEvent(new Event('input'))};
      c('anNew');c('anKey');T(1);const b=document.getElementById('rgBone');b.value='3';b.dispatchEvent(new Event('change'));
      const i=document.querySelector('#obBox .xyz[data-k=rotation] input[data-i="0"]');i.value='30';i.dispatchEvent(new Event('change'));c('anKey');T(0)}""")
    pg.wait_for_timeout(800)
    said = pg.evaluate("()=>document.getElementById('hint').textContent")
    if 'Skeleton built' not in said and 'pose' not in said.lower():
        print('       rigging said: ' + said)


# ---------- comparing ----------
def obj_points(path):
    """Each object's points from an OBJ, turned Z-up as Blender reads it."""
    out, cur = [], None
    for line in open(path, encoding='utf-8'):
        if line.startswith('o '):
            cur = []
            out.append(cur)
        elif line.startswith('v ') and cur is not None:
            x, y, z = map(float, line.split()[1:4])
            cur.append((x, -z, y))
    return [m for m in out if m]


def worst(ref, got, size):
    """The largest distance from a reference point to the same point in the import, over the model's size. Meshes are
    matched by their number of points (names can change on the way into Blender)."""
    if not got:
        return None
    pool = list(got)
    w = 0.0
    for a in ref:
        best = None
        for i, b in enumerate(pool):
            if len(b) != len(a):
                continue
            e = max(max(abs(p[k] - q[k]) for k in range(3)) for p, q in zip(a, b))
            if best is None or e < best[0]:
                best = (e, i)
        if best is None:
            return None
        pool.pop(best[1])
        w = max(w, best[0])
    return w / size


def in_blender(kind, path, tmp):
    out = os.path.join(tmp, 'bl-%d.json' % len(os.listdir(tmp)))
    r = subprocess.run([sys.executable, os.path.abspath(__file__), '--blender', kind, path, out], capture_output=True, text=True, timeout=900)
    if not os.path.exists(out):
        raise RuntimeError('Blender could not open %s: %s' % (os.path.basename(path), (r.stderr or r.stdout)[-400:]))
    return json.load(open(out))


def usd_problems(path):
    from pxr import Usd, UsdValidation
    ctx = UsdValidation.ValidationContext(UsdValidation.ValidationRegistry().GetOrLoadAllValidators())
    return [e.GetMessage()[:160] for e in ctx.Validate(Usd.Stage.Open(path)) if e.GetType() == UsdValidation.ValidationErrorType.Error]


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def export(pg, fmt, d):
    pg.evaluate("()=>document.getElementById('bShot').click()")
    pg.wait_for_timeout(300)
    pg.click('#tMod')
    pg.evaluate("f=>{const s=document.getElementById('sXFmt');s.value=f;s.dispatchEvent(new Event('change',{bubbles:true}))}", fmt)
    pg.wait_for_timeout(200)
    with pg.expect_download(timeout=600000) as dl:
        pg.click('#bSave')
    path = os.path.join(d, fmt + '-' + dl.value.suggested_filename)
    dl.value.save_as(path)
    pg.evaluate("()=>document.getElementById('bClose').click()")
    return path


def main():
    from playwright.sync_api import sync_playwright
    target = (sys.argv[1] if len(sys.argv) > 1 else 'app').strip('/')
    srv = serve()
    url = f'http://127.0.0.1:{srv.server_address[1]}/{target}/index.html'
    tmp = tempfile.mkdtemp(prefix='paradigm-apps-')
    models = [('Torus knot', None)]
    for n in sorted(os.listdir(os.path.join(ROOT, 'samples'))):
        if n.endswith('.glb') and n != 'fallen-tree.glb':  # the 2.7-million-triangle tree is too slow for every push
            models.append((n, os.path.join(ROOT, 'samples', n)))
    for n, data in (('skinned-arm.glb', rig_model()), ('shape-key-box.glb', shape_model()), ('rigged-in-paradigm.glb', pole_model())):
        p = os.path.join(tmp, n)
        open(p, 'wb').write(data)
        models.append((n, p))
    fails = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, path in models:
            d = os.path.join(tmp, 'out-' + name.replace(' ', '_'))
            os.makedirs(d)
            ctx = b.new_context(viewport={'width': 1280, 'height': 800}, accept_downloads=True)
            ctx.route('**/sw.js', lambda r: r.abort())
            pg = ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            pg.add_init_script("try{localStorage.setItem('paradigm.engine','webgl');localStorage.setItem('paradigm.save','0')}catch(e){}")
            pg.goto(url)
            pg.wait_for_selector('#bHomeX', timeout=90000)
            pg.wait_for_timeout(800)
            if path:
                pg.set_input_files('#file', path)
                for _ in range(240):
                    pg.wait_for_timeout(500)
                    if pg.evaluate("()=>(document.getElementById('fn').textContent||'').includes(%s)" % json.dumps(name)):
                        break
                pg.wait_for_timeout(1500)
            if name == 'rigged-in-paradigm.glb':
                rig_here(pg)
            # pause any animation, so every export shows the same moment
            pg.evaluate("()=>{const t=document.getElementById('tAnimation');if(t&&!t.hidden)document.getElementById('bPlay').click()}")
            pg.wait_for_timeout(500)
            files = {f: export(pg, f, d) for f in ('obj', 'fbx', 'unreal', 'unity', 'usdz', 'blender')}
            ctx.close()
            problems = ['page error: ' + e for e in errs]
            zipfile.ZipFile(files['obj']).extractall(d + '/obj')
            ref = obj_points(next(os.path.join(d, 'obj', x) for x in os.listdir(d + '/obj') if x.endswith('.obj')))
            pts = [q for m in ref for q in m]
            size = math.dist([min(q[i] for q in pts) for i in range(3)], [max(q[i] for q in pts) for i in range(3)]) or 1
            zipfile.ZipFile(files['unreal']).extractall(d + '/unreal')
            unreal = next(os.path.join(d, 'unreal', x) for x in sorted(os.listdir(d + '/unreal')) if x.endswith('.fbx') and '_LOD' not in x)
            with tarfile.open(files['unity']) as t:
                t.extractall(d + '/unity', filter='data')
            unity = None
            for g in os.listdir(d + '/unity'):
                if open(os.path.join(d, 'unity', g, 'pathname')).read().endswith('.fbx'):
                    unity = os.path.join(d, 'unity', g + '.fbx')
                    shutil.copy(os.path.join(d, 'unity', g, 'asset'), unity)
            row = []
            for label, f in (('FBX', files['fbx']), ('Unreal FBX', unreal), ('Unity FBX', unity), ('USDZ', files['usdz'])):
                try:
                    e = worst(ref, in_blender('file', f, tmp)['meshes'], size) if f else None
                except Exception as x:
                    e, problems = None, problems + [str(x)]
                row.append('%s %s' % (label, 'missing' if e is None else '%.1e' % e))
                if e is None or e > TOL:
                    problems.append('%s does not match the model on screen in Blender (%s)' % (label, 'no matching mesh' if e is None else '%.2g%% of its size off' % (e * 100)))
            for msg in usd_problems(files['usdz']):
                problems.append('USDZ: ' + msg)
            zipfile.ZipFile(files['blender']).extractall(d + '/blender')
            try:
                r = in_blender('setup', os.path.join(d, 'blender', 'paradigm_setup.py'), tmp)
                i = r['info']
                if not (i['camera'] and i['world'] and i['engine'] == 'CYCLES'):
                    problems.append('Blender setup script left no camera, world or Cycles: %s' % i)
                if not any(e > .1 for _, e in i['lights']):
                    problems.append('Blender setup script: lights too dim to see: %s' % i['lights'])
                if not i['animated']:
                    e = worst(ref, r['meshes'], size)
                    row.append('Blender scene %s' % ('missing' if e is None else '%.1e' % e))
                    if e is None or e > TOL:
                        problems.append('the Blender scene does not match the model on screen')
            except Exception as x:
                problems.append(str(x))
            print(('FAIL ' if problems else 'ok   ') + name.ljust(22) + ' | '.join(row))
            for m in problems:
                print('       ' + m)
            if problems:
                fails.append(name)
        b.close()
    srv.shutdown()
    if fails:
        raise SystemExit(f'{len(fails)} model(s) did not arrive in the apps as they look in Paradigm: ' + ', '.join(fails))
    print('Every export arrived in Blender and USD as it looks in Paradigm.')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--blender':
        blender_side(*sys.argv[2:5])
    else:
        main()
