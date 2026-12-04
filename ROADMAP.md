# Paradigm roadmap

Where Paradigm is going, in the order it's planned. Every line links to a GitHub issue with the full checklist. Versions follow the project's rules: a fix or feature adds 0.01, and a design update or a new workspace starts a new major version (v7.00, v8.00, ...). The order can change; the issues are kept up to date.

Last updated: 4 December 2026 (v6.04).

## What Paradigm is

A private, local-first 3D viewer that runs in the browser and installs as an app. Models never leave the device. It is growing from a viewer into five workspaces:

| Workspace | Main purpose | Status |
|---|---|---|
| **View** | Inspect, navigate and understand 3D models | Done |
| **Studio** | Renders, turntables, screenshots and presentation | Started in v6.00 ([#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116)) |
| **Inspector** | Geometry, UV, texture and material checks | Planned ([#8](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/8), [#9](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/9)) |
| **Library** | Organise, compare and manage assets | Planned ([#119](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/119)) |
| **Editor** | Arrange, repair, optimise and export | Planned ([#101](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/101)) |

The workspaces themselves are tracked in [#18](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/18).

## Now: v6.x

1. **Quick fixes**: check transparent PNG export, give model names more room in the phone top bar, make Library thumbnails without holding up the page, update stale docs.
2. **Library bugs**: different models with the same name and size overwrite each other ([#117](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/117)); storage errors are silent ([#118](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/118)).
3. **Studio** ([#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116)): soft shadows on a ground, then optional post-processing (ambient occlusion, bloom, depth of field, vignette, colour grading, sharpening, film grain, chromatic aberration; off by default and kept light on phones), then 4 to 6 free HDR environments, then saved setups.
4. **Detail levels, stage 3** ([#57](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/57)): keep the built levels in the Library so reopening is instant.

## Next: v7, the Inspector

5. **Model inspection** ([#8](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/8)): non-manifold geometry, duplicate vertices, loose parts, degenerate triangles, flipped normals, missing normals and tangents, overlapping geometry, a mesh density heat map, triangle distribution, and a watertight check for 3D printing.
6. **UV, texture and material inspection** ([#9](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/9)): UV viewer, checkerboard, stretching and overlaps, UV channels and UDIM tiles; a texture inspector (resolution, format, colour space, bit depth, channel, size, transparency); a material inspector for every PBR property.
7. AI explanations and suggestions come after the exact checks, built on top of them.

## Then: the Library and projects

8. **Asset management** ([#119](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/119)): recently opened, collections, tags, favourites, search, filters, sorting, renaming, notes, duplicate detection, bulk delete, storage usage, and backups.
9. **`.paradigm` project files** ([#120](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/120)): a ZIP with a manifest, the models and every setting (scene, cameras, lighting, measurements, export choices), so you can close Paradigm and carry on later, or move a project to another computer.

## Then: v8, the Editor

10. **Scene and objects** ([#101](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/101)): outliner, several models at once, selection, hide and isolate, transform gizmos, duplicate, group, rename, lock, reset, ground placement, alignment, snapping, and world and local space.
11. **Editing and optimisation** ([#121](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/121)): decimation, simplification, normal repair, merge vertices, pivots, apply transforms, collision bounds, LODs, texture resizing and compression, mesh compression, with a side-by-side before-and-after comparison.
12. **Model export** ([#123](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/123)): GLB, glTF, OBJ, STL, 3MF and USDZ, choosing original or optimised geometry, the whole scene or a selection, LODs, and embedded or separate textures.

## Later

13. **File formats** ([#122](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/122)): 3MF, USD/USDZ, VRM, COLLADA, STEP/IGES and VDB, and folder import that finds every texture and dependency automatically.
14. **Studio, advanced** ([#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116)): ray-traced stills, and live global illumination on WebGPU.
15. **Your models on all your devices** ([#100](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/100)): optional and off by default, encrypted on your device before it leaves.
16. **Rigging and animation** ([#99](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/99)): auto rigging, bones and an animation engine (to be scoped).

## Always on

- **Performance** ([#124](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/124)): more work in background workers, adaptive quality, texture and graphics memory tracking, detail chosen by device speed, and lighter previews for very heavy models. Measured on real devices in [BENCHMARKS.md](BENCHMARKS.md).
- **Security** ([#125](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/125)): pinned dependencies and automated integrity checks (done), plus tests with broken and hostile models, resource limits, more parsers moved out of the page, an audit of every outside request, a tighter content policy, and storage-failure tests. See [SECURITY.md](SECURITY.md).

## Done recently

- v6.04: vertices and edges on animated models ([#114](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/114))
- v6.03: OBJ, STL and PLY read in the background; detail levels built there too ([#112](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/112))
- v6.02: smooth pop-ups; the library slides down from the top ([#111](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/111))
- v6.00 to v6.01: the Studio, the new look and the geodesic mark ([#6](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/6), [#103](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/103))

Full history: [CHANGELOG.md](CHANGELOG.md).
