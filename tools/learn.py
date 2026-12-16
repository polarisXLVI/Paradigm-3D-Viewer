#!/usr/bin/env python3
"""Teach the ready-made animations from the motion collection (v9.16, #270).

People who animate from a video with Share on send the movement alone (33 body points a frame, from MediaPipe Pose, in
the body's own frame: x to its left, y up, z forwards, metres, centred between the hips; see anVideo in the app). The
relay files each one as a JSON file in the motions repository. This script reads them all and:

  1. measures each one the way Paradigm's own animations are measured: how long a stride takes, how long each foot is
     down, how far the feet travel under the body, how much the hips rise and fall, how far the arms swing, how bent the
     elbows are, the forward lean and the pelvis's turn;
  2. sorts them into walks, runs, idles and jumps (a wave or a dance teaches nothing here and is left out); an idle
     is measured for how far the weight sits over one leg, how much the body sways and how slowly, how much the knees
     ease and how far the hips drop to one side; a jump for how deep it crouches, how high and how long it flies, how
     deep it lands and how far it leans in (v9.24, #294);
  3. takes the median of each measure over every walk (or run, or idle), so a few odd clips can't pull it far;
  4. moves the ready-made animation's settings part of the way towards it, never more than a quarter at a time and never
     outside sensible limits, and only once there are at least MIN_MOTIONS of that kind.

It writes learned/presets.json (the settings the next version of the app is built with) and learned/REPORT.md (what
was measured and what changed). Usage:

    python3 tools/learn.py <folder of motion JSON files> [--min N]

The measures of a single camera aren't the truth: depth is squashed, so strides and arm swings that go towards or away
from the camera look shorter. CAL corrects for that. It was found by filming Paradigm's own Walk (whose true settings
are known) at three-quarters and measuring it with this script.
"""
import json, math, os, sys, glob, statistics, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'learned')
MIN_MOTIONS = 3

# the ready-made animations' settings as built into the app (lengths are in leg lengths, angles in degrees, times in s)
DEFAULTS = {
    'walk': {'T': 1.1, 'b': .62, 'S': 1.5, 'va': .018, 'rot': 6, 'lean': 3, 'arm': 16, 'elb': 9},
    'run': {'T': .7, 'b': .44, 'S': 2.5, 'va': .05, 'rot': 9, 'lean': 26, 'arm': 40, 'elb': 86},
    # v9.24 (#294): Idle (sway time, weight over one leg, sway, knee ease, hip drop; lengths in leg lengths)
    'idle': {'T': 6, 'side': .018, 'sway': .006, 'sink': .022, 'tilt': 4},
    # and Jump (crouch and landing depth, flight height in leg lengths, flight time in s, lean in degrees)
    'jump': {'crouch': .4, 'h': .58, 'air': .62, 'land': .36, 'lean': 48},
}
# never outside these, whatever the collection says
KLIMITS = {'idle': {'T': (3, 10), 'side': (0, .06), 'sway': (0, .03), 'sink': (0, .08), 'tilt': (0, 10)},
           'jump': {'crouch': (.15, .6), 'h': (.2, 1.2), 'air': (.35, 1.0), 'land': (.1, .55), 'lean': (15, 70)}}
LIMITS = {'T': (.4, 1.6), 'b': (.3, .72), 'S': (.8, 3.2), 'va': (.005, .09), 'rot': (2, 18), 'lean': (-5, 35), 'arm': (5, 60), 'elb': (0, 110)}
# a single camera's squash, measured on Paradigm's own Walk filmed at three-quarters (true / measured)
# idles and jumps are measured upright and in time, which one camera sees well: no correction
CAL_K = {'idle': {}, 'jump': {}}
CAL = {'T': 1.0, 'b': 1.05, 'S': 1.69, 'va': .66, 'rot': .6, 'lean': .74, 'arm': 2.87, 'elb': 1.0}
# the elbow setting is the bend added to arms that already hang a little bent, so it's the measured bend less that
OFFSET = {'elb': -15.2}

L_SH, R_SH, L_EL, L_WR, L_HIP, R_HIP, L_KN, R_KN, L_AN, R_AN = 11, 12, 13, 15, 23, 24, 25, 26, 27, 28


def pt(f, k):
    return f[3 * k], f[3 * k + 1], f[3 * k + 2]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1], a[2] - b[2]


def norm(a):
    return math.sqrt(a[0] ** 2 + a[1] ** 2 + a[2] ** 2)


def ang(a, b, c):
    u, v = sub(a, b), sub(c, b)
    d = (u[0] * v[0] + u[1] * v[1] + u[2] * v[2]) / (norm(u) * norm(v) or 1)
    return math.degrees(math.acos(max(-1, min(1, d))))


def period(xs, fps, lo=.4, hi=2.5):
    """the time a cycle takes: the first strong peak of the autocorrelation, between lo and hi seconds (0.4 and 2.5)"""
    n = len(xs); m = sum(xs) / n; v = sum((x - m) ** 2 for x in xs) / n or 1e-12
    best, lag_best = 0, None
    for lag in range(max(2, int(lo * fps)), min(n - 4, int(hi * fps)) + 1):
        c = sum((xs[i] - m) * (xs[i + lag] - m) for i in range(n - lag)) / ((n - lag) * v)
        if c > best + .02:
            best, lag_best = c, lag
        elif lag_best and c < best - .2:
            break
    return (lag_best / fps, best) if lag_best and best > .3 else (None, best)


def measure(m):
    P, fps, AIR = m['P'], m['fps'], m.get('AIR') or [0] * m['n']
    leg = statistics.median((norm(sub(pt(f, L_HIP), pt(f, L_KN))) + norm(sub(pt(f, L_KN), pt(f, L_AN))) +
                             norm(sub(pt(f, R_HIP), pt(f, R_KN))) + norm(sub(pt(f, R_KN), pt(f, R_AN)))) / 2 for f in P) or 1
    ly = [pt(f, L_AN)[1] for f in P]; ry = [pt(f, R_AN)[1] for f in P]
    lz = [pt(f, L_AN)[2] for f in P]; rz = [pt(f, R_AN)[2] for f in P]
    ground = min(min(ly), min(ry))
    down = lambda y: y < ground + .06 * leg
    duty = (sum(map(down, ly)) + sum(map(down, ry))) / (2 * len(P))
    exc = (max(lz) - min(lz) + max(rz) - min(rz)) / 2 / leg          # how far a foot travels under the body
    T, conf = period([a - b for a, b in zip(lz, rz)], fps)              # the feet's to-and-fro repeats once a stride
    hh = [-min(a, b) / leg for a, b, air in zip(ly, ry, AIR) if air < .02]
    bob = (max(hh) - min(hh)) / 2 if hh else 0
    def sag(a, b):
        d = sub(b, a); return math.degrees(math.atan2(d[2], -d[1]))
    arm = [sag(pt(f, L_SH), pt(f, L_EL)) for f in P]
    elb = statistics.mean(180 - ang(pt(f, L_SH), pt(f, L_EL), pt(f, L_WR)) for f in P)
    def lean(f):
        h = [(a + b) / 2 for a, b in zip(pt(f, L_HIP), pt(f, R_HIP))]; s = [(a + b) / 2 for a, b in zip(pt(f, L_SH), pt(f, R_SH))]
        d = sub(s, h); return math.degrees(math.atan2(d[2], d[1]))
    def yaw(f):
        d = sub(pt(f, L_HIP), pt(f, R_HIP)); return math.degrees(math.atan2(-d[2], d[0]))
    yw = [yaw(f) for f in P]
    act = statistics.pstdev([a - b for a, b in zip(lz, rz)]) / leg
    # an idle: the feet's middle under the hips (the body's own frame is centred between the hips), and the hips' tilt
    am = [(pt(f, L_AN)[0] + pt(f, R_AN)[0]) / 2 for f in P]
    hh_all = [-min(a, b) for a, b in zip(ly, ry)]
    roll = [abs(math.degrees(math.atan2(pt(f, L_HIP)[1] - pt(f, R_HIP)[1], abs(pt(f, L_HIP)[0] - pt(f, R_HIP)[0]) or 1e-9))) for f in P]
    Ti, _ = period(am, fps, 2, 10) if len(P) > 4 * fps else (None, 0)
    idle = {'T': Ti, 'side': abs(statistics.mean(am)) / leg, 'sway': statistics.pstdev(am) / leg * math.sqrt(2),
            'sink': max(0, 1 - statistics.median(hh_all) / leg), 'tilt': statistics.mean(roll)}
    # a jump: standing hip height before it, the lowest before take-off and after landing, the flight
    up_ = [i for i, a in enumerate(AIR) if a > .02]
    jump = None
    if up_:
        i0, i1 = up_[0], up_[-1]
        stand = statistics.median(hh_all[:max(1, i0 // 3)] or hh_all)
        pre, post = hh_all[:i0] or [stand], hh_all[i1 + 1:] or [stand]
        jump = {'crouch': max(0, stand - min(pre)) / leg, 'h': max(AIR) + .05, 'air': (i1 - i0 + 2) / fps,
                'land': max(0, stand - min(post)) / leg, 'lean': max([0] + [lean(f) for f in P[:i0]])}
    return {'leg': leg, 'fps': fps, 'n': len(P), 'secs': (len(P) - 1) / fps, 'duty': duty, 'exc': exc, 'T': T, 'conf': conf,
            'bob': bob, 'armRange': max(arm) - min(arm), 'elb': elb, 'lean': statistics.mean(map(lean, P)),
            'yawRange': max(yw) - min(yw), 'activity': act, 'air': max(AIR) if AIR else 0,
            'idle': idle, 'jump': jump}


def kind(x):
    """walk, run, idle, jump, or other (a wave, a dance: nothing to learn here yet)"""
    if x['air'] > .12:
        return 'jump' if x['jump'] and x['jump']['air'] < 1.2 and x['exc'] < .3 else 'other'
    if x['activity'] < .04 and x['exc'] < .15:
        return 'idle'
    if x['T'] is None or x['exc'] < .3:
        return 'other'
    if x['duty'] >= .5:
        return 'walk'
    return 'run'


def settings(x):
    """what a measured walk or run says the ready-made one's settings should be"""
    b = min(.72, max(.3, x['duty']))
    return {'T': x['T'], 'b': b, 'S': x['exc'] / b, 'va': x['bob'], 'rot': x['yawRange'] / 2, 'lean': x['lean'],
            'arm': x['armRange'] / 2, 'elb': x['elb']}


def step(cur, want, k, lim=None):
    """want is the calibrated measure. Part of the way, at most a quarter of the current value (or of the limit's span for small ones), within the limits"""
    lo, hi = (lim or LIMITS)[k]
    if abs(want - cur) <= max(abs(cur) * .03, (hi - lo) * .01):
        return cur                                                       # close enough already: leave it
    target = cur + .5 * (want - cur)
    room = max(abs(cur) * .25, (hi - lo) * .05)
    return round(min(hi, max(lo, min(cur + room, max(cur - room, target)))), 4)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        sys.exit(__doc__)
    need = int(sys.argv[sys.argv.index('--min') + 1]) if '--min' in sys.argv else MIN_MOTIONS
    if '--min' in sys.argv: args.remove(str(need))
    files = sorted(glob.glob(os.path.join(args[0], '**', '*.json'), recursive=True))
    try:
        prev = json.load(open(os.path.join(OUT, 'presets.json')))
    except Exception:
        prev = {}
    rows, by = [], {'walk': [], 'run': [], 'idle': [], 'jump': [], 'other': []}
    for p in files:
        try:
            m = json.load(open(p))
            if m.get('v') != 1 or len(m['P']) != m['n'] or m['n'] < 8:
                continue
            x = measure(m)
        except Exception as e:
            rows.append((os.path.basename(p), 'unreadable', str(e)[:60].replace('|', '/'))); continue
        k = kind(x); by[k].append(x)
        rows.append((os.path.basename(p), k, '%.1f s, stride %s, feet down %d%%, foot travel %.2f legs' % (
            x['secs'], '%.2f s' % x['T'] if x['T'] else '-', round(100 * x['duty']), x['exc'])))
    out = {'version': 1, 'made': datetime.date.today().isoformat(), 'motions': len(files),
           'counts': {k: len(v) for k, v in by.items()}}
    changes = []
    for k in ('walk', 'run'):
        cur = dict(DEFAULTS[k]); cur.update(prev.get(k, {}))
        if len(by[k]) >= need:
            meds = {p: statistics.median(settings(x)[p] for x in by[k]) * CAL[p] + OFFSET.get(p, 0) for p in DEFAULTS[k]}
            new = {p: step(cur[p], meds[p], p) for p in DEFAULTS[k]}
            for p in DEFAULTS[k]:
                if abs(new[p] - cur[p]) > 1e-9:
                    changes.append((k, p, cur[p], new[p], meds[p]))
            cur = new
        out[k] = cur
    # v9.24: idles and jumps, each measure from its own part of the reading (an idle too short to time keeps its time)
    for k in ('idle', 'jump'):
        cur = dict(DEFAULTS[k]); cur.update(prev.get(k, {}))
        if len(by[k]) >= need:
            new = dict(cur)
            for p in DEFAULTS[k]:
                vals = [x[k][p] for x in by[k] if x[k] and x[k].get(p) is not None]
                if len(vals) >= need:
                    med = statistics.median(vals) * CAL_K[k].get(p, 1)
                    new[p] = step(cur[p], med, p, KLIMITS[k])
                    if abs(new[p] - cur[p]) > 1e-9:
                        changes.append((k, p, cur[p], new[p], med))
            cur = new
        out[k] = cur
    os.makedirs(OUT, exist_ok=True)
    json.dump(out, open(os.path.join(OUT, 'presets.json'), 'w'), indent=1)
    names = {'T': 'stride time (s)', 'b': 'share of the stride a foot is down', 'S': 'stride length (leg lengths)', 'va': 'hip rise and fall (leg lengths)',
             'rot': 'pelvis turn (°)', 'lean': 'forward lean (°)', 'arm': 'arm swing (°)', 'elb': 'elbow bend (°)',
             'side': 'weight over one leg (leg lengths)', 'sway': 'sway (leg lengths)', 'sink': 'knee ease (leg lengths)', 'tilt': 'hip drop (°)',
             'crouch': 'crouch depth (leg lengths)', 'h': 'flight height (leg lengths)', 'air': 'flight time (s)', 'land': 'landing depth (leg lengths)'}
    rep = ['# What the motion collection taught the Animator', '',
           f"{out['made']}: {len(files)} motions read: {out['counts']['walk']} walks, {out['counts']['run']} runs, {out['counts']['idle']} idles, {out['counts']['jump']} jumps and {out['counts']['other']} others (waves, dances and the like, which teach nothing here yet).", '',
           f'A kind of movement changes the ready-made animations only once the collection holds at least {need} of it, and each setting moves at most a quarter of the way at a time, within sensible limits.', '']
    if changes:
        rep += ['## Changes', '', '| Animation | Setting | Was | Now | The collection says |', '|---|---|---|---|---|']
        nm = lambda k, p: 'sway time (s)' if (k, p) == ('idle', 'T') else 'lean into the crouch (°)' if (k, p) == ('jump', 'lean') else names[p]
        rep += [f'| {k.title()} | {nm(k, p)} | {a:g} | {b:g} | {m:.3g} |' for k, p, a, b, m in changes]
    else:
        rep += ['No changes this time.']
    rep += ['', '## Motions', '', '| File | Kind | Measured |', '|---|---|---|'] + [f'| `{a}` | {b} | {c} |' for a, b, c in rows]
    open(os.path.join(OUT, 'REPORT.md'), 'w').write('\n'.join(rep) + '\n')
    print(f"{len(files)} motions: {out['counts']}; {len(changes)} setting(s) changed")
    for c in changes:
        print('  %s %s: %g -> %g (collection %.3g)' % c)
    return len(changes)


if __name__ == '__main__':
    main()
