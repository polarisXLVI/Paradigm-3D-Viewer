#!/usr/bin/env python3
"""Build one of three-mesh-bvh's generated files from its official template.

three-mesh-bvh ships its casting code as *.template.js files and generates two variants of each at build time
(rollup-templating.config.js upstream, using the "preprocess" package): a direct one and an "_indirect" one.
The npm package contains the generated files, but the GitHub repository doesn't, so Paradigm builds them itself
with this script, and tools/verify_upstream.py rebuilds them from the official repository at the pinned commit
and checks they're byte for byte what's in vendor/.

The templates use only three directives, which this script implements exactly:
  /* @if INDIRECT */ ... /* @else */ ... /* @endif */   keep one branch
  /* @echo INDIRECT_STRING */                           '_indirect' or ''
  /* @echo VERSION */                                   the package version (from v0.10.0, utils/Revision.template.js):
                                                        the publish build ("--environment RELEASE") writes package.json's
                                                        version as it is, so it's read from the checkout's package.json
Anything else in a template is an error, so a change upstream can't slip through unnoticed.

Usage: python3 tools/make_bvh_generated.py <template under src/> <direct|indirect> <upstream checkout> <output file>
Example: python3 tools/make_bvh_generated.py core/cast/raycast.template.js indirect up/three-mesh-bvh out.js
"""
import os, re, sys

DIRECTIVE = re.compile(r'/\*\s*@(if|else|endif|echo)\b\s*([A-Z_]*)\s*\*/')


def build(src, indirect, name, version=None):
    env = {'INDIRECT': indirect, 'INDIRECT_STRING': '_indirect' if indirect else '', 'VERSION': version}
    out, keep, pos = [], [True], 0
    for m in DIRECTIVE.finditer(src):
        if all(keep):
            out.append(src[pos:m.start()])
        kind, arg = m.group(1), m.group(2)
        if kind == 'if':
            if arg not in env:
                raise SystemExit(f'{name}: unknown @if {arg}')
            keep.append(bool(env[arg]))
        elif kind == 'else':
            if len(keep) < 2:
                raise SystemExit(f'{name}: @else without @if')
            keep[-1] = not keep[-1]
        elif kind == 'endif':
            if len(keep) < 2:
                raise SystemExit(f'{name}: @endif without @if')
            keep.pop()
        elif all(keep):
            if arg not in ('INDIRECT_STRING', 'VERSION') or env[arg] is None:
                raise SystemExit(f'{name}: unknown @echo {arg}')
            out.append(env[arg])
        pos = m.end()
    if len(keep) != 1:
        raise SystemExit(f'{name}: @if without @endif')
    out.append(src[pos:])
    if re.search(r'/\*\s*@(?!__PURE__\s*\*/)', ''.join(out)):
        raise SystemExit(f'{name}: a directive this script does not know')
    stars = '*' * len(name)
    return (f'/***********************************{stars}/\n/* This file is generated from "{name}". */\n'
            f'/***********************************{stars}/\n') + ''.join(out)


def main():
    if len(sys.argv) != 5 or sys.argv[2] not in ('direct', 'indirect'):
        raise SystemExit(__doc__)
    tpl, variant, root, dest = sys.argv[1:]
    src = open(os.path.join(root, 'src', tpl), encoding='utf-8').read()
    version = None
    if '@echo VERSION' in src:
        import json
        version = json.load(open(os.path.join(root, 'package.json'), encoding='utf-8'))['version']
    open(dest, 'w', encoding='utf-8').write(build(src, variant == 'indirect', os.path.basename(tpl), version))


if __name__ == '__main__':
    main()
