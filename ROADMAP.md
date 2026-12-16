# Paradigm roadmap

Where Paradigm is going, in the order it's planned. Every line links to a GitHub issue with the full checklist. Versions follow the project's rules: a fix or feature adds 0.01, and a design update or a new workspace starts a new major version (v7.00, v8.00, ...). The order can change; the issues are kept up to date.

Last updated: 16 December 2026 (v9.25).

## What Paradigm is

A private, local-first 3D viewer that runs in the browser and installs as an app. Models never leave the device. It is growing from a viewer into five workspaces:

| Workspace | Main purpose | Status |
|---|---|---|
| **View** | Inspect, navigate and understand 3D models | Done |
| **Lighting** (called Studio until v6.15) | Lights, renders, turntables, screenshots and presentation | Done in v6.00 to v6.11 ([#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116)); live global illumination and reflections on WebGPU in v6.19 |
| **Inspector** | Geometry, UV, texture and material checks | Started in v7.00 ([#8](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/8), [#9](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/9)) |
| **Library** | Organise, compare and manage assets | Planned ([#119](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/119)) |
| **Studio** (planned as the Editor until v6.15) | Arrange, repair, optimise and export | Planned ([#101](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/101)) |

The workspaces themselves are tracked in [#18](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/18).

## Done: v6.x

1. **WebGPU** ([#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138)), one version per step: WebGPU as an opt-in engine (v6.16, done), then the Lighting effects rebuilt for it (v6.18, done), then live global illumination and reflections (v6.19, done), then ray-traced stills on WebGPU (v6.21, done), then WebGPU by default where browsers support it (v6.23, done).
2. **Detail levels** ([#57](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/57)): stage 3, keeping the built levels in the Library (v6.24, done), and sharp close-ups of models made of many overlapping meshes (v6.25, done).

## Now: v7, the Inspector

3. **Model inspection** ([#8](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/8)): done in v7.00 to v7.04: open and non-manifold edges, flipped faces, degenerate triangles, duplicate vertices and faces, loose pieces, missing UVs and normals, broken normals, tangents, quads, a watertight verdict, highlights and a density heat map.
4. **UV, texture and material inspection** ([#9](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/9)): UV viewer, checkerboard, stretching and overlaps, UV channels and UDIM tiles; a texture inspector (resolution, format, colour space, bit depth, channel, size, transparency); a material inspector for every PBR property. UV inspection is in v7.02, textures and materials in v7.03.
5. AI explanations and suggestions come after the exact checks, built on top of them.

## Then: the Library and projects

6. **Asset management** ([#119](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/119)): recently opened, collections, tags, favourites, search, filters, sorting, renaming, notes, duplicate detection, bulk delete, storage usage, and backups. Done in v7.05.
7. **`.paradigm` project files** ([#120](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/120)): a ZIP with a manifest, the models and every setting (scene, cameras, lighting, measurements, export choices), so you can close Paradigm and carry on later, or move a project to another computer. Done in v7.08 (one model per project for now). Several models, edits and saved views in v8.03.

## Now: v8, the Studio (model editing)

8. **Scene and objects** ([#101](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/101)): outliner, several models at once, selection, hide and isolate, transform gizmos, duplicate, group, rename, lock, reset, ground placement, alignment, snapping, and world and local space. Done in v8.00.
9. **Editing and optimisation** ([#121](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/121)): decimation, simplification, normal repair, merge vertices, pivots, apply transforms, collision bounds, LODs, texture resizing and compression, mesh compression, with a side-by-side before-and-after comparison. Done in v8.01; texture compression to KTX2 and mesh compression (Meshopt and Draco) in v8.14.
10. **Model export** ([#123](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/123)): GLB, glTF, OBJ, STL, 3MF and USDZ, choosing original or optimised geometry, the whole scene or a selection, LODs, and embedded or separate textures. Done in v7.06 (plus PLY). Finished in v8.02; FBX added in v8.04 and v8.05 with Paradigm's own writer.

## Later

11. **File formats** ([#122](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/122)): 3MF, USD/USDZ, VRM, COLLADA, STEP/IGES and VDB, and folder import that finds every texture and dependency automatically. 3MF, USD/USDZ, COLLADA and folder import done in v7.07; STEP, IGES, BREP and VRM in v8.15; VDB still to come.
12. **Lighting, advanced** ([#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116)): beyond screen-space light (which comes with WebGPU, #138): light probes and baked lighting for whole scenes.
13. **Your models on all your devices** ([#100](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/100)): optional and off by default, encrypted on your device before it leaves.
14. **Rigging and animation** ([#99](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/99)): auto rigging, bones and an animation engine. Rigging by hand is done in v8.19 ([#219](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/219)): place joints from a person or chain shape, build a skeleton and skin, pose and export. Animating by keys is done in v8.24 ([#229](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/229)). Joints fitted to the model's shape, fingers and single joints are done in v8.25 ([#231](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/231)). Painting weights is done in v9.01 ([#235](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/235)). Editing animations that came with a model is done in v9.03 ([#239](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/239)). Recognising a person and fitting arms in any pose is done in v9.05 ([#246](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/246)). Ready-made animations are done in v9.07 ([#250](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/250)). Four-legged animals are done in v9.08 ([#252](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/252)). Walks and runs that move forward are done in v9.09 ([#253](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/253)). Animating from a video is done in v9.12 ([#259](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/259)). The shared motion collection teaching Walk and Run, and sequences that blend one animation into the next, are done in v9.16 ([#270](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/270), [#271](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/271)). Turning, paths and sequences that turn are done in v9.19 ([#277](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/277), [#278](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/278)). Motion paths you can drag and curves you can edit are done in v9.21 to v9.23 ([#286](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/286), [#289](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/289), [#291](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/291)). Idles and jumps learned from the collection are done in v9.24 ([#295](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/295)). Still to come: hands from video, flying creatures. Feet that step (rather than slide) when turning on the spot are done in v9.25 ([#296](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/296)).
15. **Native export to Unity, Unreal Engine and Blender** ([#150](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/150)), done in v8.09, and checked in Blender on every push from v8.13 (HDRP materials, and checks inside Unity and Unreal themselves, still to come): send a model straight into each one, set up the way it expects: a Unity package with materials mapped to its Lit shaders, an Unreal-ready file with its units, axes and LODs, and a Blender scene with Principled BSDF materials, the Lighting setup, cameras and animation. Builds on Model export (#123) and project files (#120).

## Always on

- **Performance** ([#124](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/124)): more work in background workers, adaptive quality, texture and graphics memory tracking, detail chosen by device speed, and lighter previews for very heavy models. Measured on real devices in [BENCHMARKS.md](BENCHMARKS.md).
- **Security** ([#125](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/125)): pinned dependencies and automated integrity checks (done), plus tests with broken and hostile models, resource limits, more parsers moved out of the page, an audit of every outside request, a tighter content policy, and storage-failure tests (added in v8.18). See [SECURITY.md](SECURITY.md).

## Done recently

- v8.16: a full audit and 21 fixes ([#188](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/188) to [#208](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/208)); first stable release since v6.23
- v8.15: STEP, IGES and BREP from CAD, and VRM avatars ([#122](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/122))
- v8.14: compressed export: KTX2 textures, Meshopt and Draco geometry ([#121](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/121))
- v8.13: exports opened in Blender on every push, and the five bugs that found ([#181](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/181) to [#186](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/186))
- v8.04 and v8.05: FBX export, with skeletons and animation ([#123](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/123))
- v8.06: the WebGPU frozen-view fix ([#164](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/164)), FBX cut-outs, and layout fixes from a check at eight screen sizes
- v8.07: undo and redo buttons for touch screens ([#172](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/172))
- v8.08: bottom tool bars without scrollbars ([#175](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/175))
- v8.09: export set up for Unity, Unreal Engine and Blender ([#150](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/150)); FBX shape keys, cameras and lights
- v8.10: checks before unpacking, a hostile-file test on every push, a tighter content policy ([#125](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/125))
- v8.11: memory fully freed between models, detail chosen by measured speed ([#124](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/124))
- v8.00 to v8.03: the Studio, optimisation, export, projects ([#101](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/101), [#121](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/121), [#123](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/123), [#120](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/120))
- v7.12: Inspector freeze fixed ([#161](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/161))
- v7.11: export icon, tidier phone layout, wrapped tooltips
- v7.10: ray-traced stills at export sizes, transparent background ([#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116))
- v7.09: performance: resolution while moving, texture size limit ([#124](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/124))
- v7.08: .paradigm projects ([#120](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/120))
- v7.07: more formats and folder import ([#122](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/122))
- v7.06: model export ([#123](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/123))
- v7.05: Library asset management ([#119](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/119))
- v7.04: the last model checks ([#8](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/8))
- v7.03: texture and material inspector ([#9](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/9))
- v7.02: UV inspection ([#9](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/9))
- v7.01: mesh density heat map ([#8](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/8))
- v7.00: the Inspector workspace ([#8](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/8)); performance stats count the view's triangles ([#153](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/153))
- v6.25: overlapping meshes regrouped by place, for sharp close-ups ([#57](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/57))
- v6.24: detail levels kept in the Library, so dense models reopen instantly ([#57](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/57))
- v6.23: WebGPU by default, UDIM on WebGPU ([#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138))
- v6.22: more ray-tracing samples ([#147](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/147)), text sizes on iPhone ([#146](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/146))
- v6.21: ray-traced stills on WebGPU ([#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138))
- v6.19: live global illumination and reflections on WebGPU ([#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138))
- v6.18: the Lighting effects and contact shadow on WebGPU ([#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138))
- v6.16: WebGPU (beta) as a second graphics engine ([#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138))
- v6.15: the Studio workspace is renamed Lighting; Studio becomes the model-editing workspace ([#135](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/135))
- v6.14: choose where exports are saved, and open them afterwards ([#134](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/134))
- v6.13: no more crashes from Turntable video and Shot on iPhone; ray tracing survives rotating the phone ([#133](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/133), [#132](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/132))
- v6.12: ray-traced stills work with the built-in studio room ([#131](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/131))
- v6.07 to v6.11: the Lighting workspace (then called Studio) is complete: shadows, post-processing, six HDR environments, saved setups and ray-traced stills ([#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116))
- v6.06: the Library never mixes up models that share a name and size, and says when it can't save ([#117](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/117), [#118](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/118))
- v6.05: model names fit the phone top bar; transparent PNG export checked ([#127](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/127))
- v6.04: vertices and edges on animated models ([#114](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/114))
- v6.03: OBJ, STL and PLY read in the background; detail levels built there too ([#112](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/112))
- v6.02: smooth pop-ups; the library slides down from the top ([#111](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/111))
- v6.00 to v6.01: the Studio, the new look and the geodesic mark ([#6](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/6), [#103](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/103))

Full history: [CHANGELOG.md](CHANGELOG.md).
