# Vendored libraries

From v3.03, Paradigm serves its libraries from this folder instead of public CDNs. This means:
- a compromised or changed CDN cannot alter the code that runs in Paradigm
- Paradigm keeps working if a CDN is slow, blocked or offline
- the app works fully offline when opened from disk

Earlier versions in `versions/` still load these libraries from CDNs and are kept unchanged.

## Sources

| Library | Version | Source | License |
|---|---|---|---|
| three.js | r128 (npm `three@0.128.0`) | https://github.com/mrdoob/three.js, tag `r128` | MIT ([`three-r128/LICENSE`](three-r128/LICENSE)) |
| three.js | r187 (used from v5.00) | https://github.com/mrdoob/three.js, tag `r187` | MIT ([`three-r187/LICENSE`](three-r187/LICENSE)) |
| meshoptimizer | 1.3 (simplifier, used from v5.11) | https://github.com/zeux/meshoptimizer, tag `v1.3` (commit `9e1f07b159d3cb777f1c67ed31fc11fd117986f4`) | MIT ([`meshoptimizer-1.3/LICENSE.md`](meshoptimizer-1.3/LICENSE.md)) |
| JSZip | 3.10.1 | https://github.com/Stuk/jszip, tag `v3.10.1` | MIT or GPLv3, used under MIT ([`jszip-3.10.1/LICENSE.markdown`](jszip-3.10.1/LICENSE.markdown)) |
| three-mesh-bvh | 0.9.18 (used from v6.11, for ray-traced stills) | https://github.com/gkjohnson/three-mesh-bvh, tag `v0.9.18` (commit `1d92383233482f12512ef0804748de45ad7f2f60`) | MIT ([`three-mesh-bvh-0.9.18/LICENSE`](three-mesh-bvh-0.9.18/LICENSE)) |
| three-gpu-pathtracer | 0.0.28 (used from v6.11, for ray-traced stills) | https://github.com/gkjohnson/three-gpu-pathtracer, tag `v0.0.28` (commit `80d188848fd7ca0ae4c565392d0487d9770d5aa6`) | MIT ([`three-gpu-pathtracer-0.0.28/LICENSE`](three-gpu-pathtracer-0.0.28/LICENSE)) |
| three-mesh-bvh | 0.10.0 (used from v6.21, for ray-traced stills on WebGPU) | https://github.com/gkjohnson/three-mesh-bvh, tag `v0.10.0` (commit `92072f8e98ca9756c16530934c5b5391351611c2`) | MIT ([`three-mesh-bvh-0.10.0/LICENSE`](three-mesh-bvh-0.10.0/LICENSE)) |
| three-gpu-pathtracer | 0.0.30 (used from v6.21, for ray-traced stills on WebGPU) | https://github.com/gkjohnson/three-gpu-pathtracer, tag `v0.0.30` (commit `e8247313952f4a1bad7acdce49dbc853990297f3`) | MIT ([`three-gpu-pathtracer-0.0.30/LICENSE`](three-gpu-pathtracer-0.0.30/LICENSE)) |
| HDR environments | 6 images at 1K (used from v6.09) | [Poly Haven](https://polyhaven.com/hdris), the copies in three.js tag `r187` (`examples/textures/equirectangular/`) | CC0 (public domain); see below |
| Basis Universal | 2.50 (KTX2 encoder, used from v8.14) | https://github.com/BinomialLLC/basis_universal, tag `v2_50` (commit `9bebe16726b3a61c8c213eeee3b7cffb462ef34e`) | Apache 2.0 ([`basis_universal-2.50/LICENSE`](basis_universal-2.50/LICENSE)) |
| Draco | 1.5.9 (encoder, used from v8.14) | https://github.com/google/draco, tag `1.5.9` (commit `554628821c3448319d7d4ae48db170b8c63e1aaf`) | Apache 2.0 ([`draco-1.5.9/LICENSE`](draco-1.5.9/LICENSE)) |
| occt-import-js | 0.0.23 (OpenCascade for STEP, IGES and BREP, used from v8.15) | https://github.com/kovacsv/occt-import-js, tag `0.0.23` (commit `c2148e54b456b571238d35cac037d304053d64b2`) | LGPL 2.1 ([`occt-import-js-0.0.23/license.occt-import-js.txt`](occt-import-js-0.0.23/license.occt-import-js.txt)); OpenCascade: LGPL 2.1 with the OCCT exception ([`occt-import-js-0.0.23/license.occt.txt`](occt-import-js-0.0.23/license.occt.txt)) |
| onnxruntime-web | 1.31.1 (runs the picture models that recognise what a model is, used from v9.31) | npm package `onnxruntime-web` version `1.31.1` (https://registry.npmjs.org/onnxruntime-web/-/onnxruntime-web-1.31.1.tgz, integrity `sha512-5GeH+bWQ+HxM10z7erGlsWqryrwMbSvm/1tkIsKTT48g0fI19VXVVC435t4t7VsPdSQeS7NmuZPXrQ73k82URw==`): `dist/ort.wasm.bundle.min.mjs` and `dist/ort-wasm-simd-threaded.wasm` | MIT ([`onnxruntime-web-1.31.1/LICENSE`](onnxruntime-web-1.31.1/LICENSE), from https://github.com/microsoft/onnxruntime) |
| OpenCV Zoo models | NanoDet-Plus (2022 Nov, finds people and animals) and MobileNetV2 (2022 Apr, names what a picture shows), used from v9.31 | https://github.com/opencv/opencv_zoo: `models/object_detection_nanodet/object_detection_nanodet_2022nov.onnx` and `models/image_classification_mobilenet/image_classification_mobilenetv2_2022apr.onnx` | Apache 2.0 ([`opencv-zoo-2022/LICENSE`](opencv-zoo-2022/LICENSE)) |
| MediaPipe Hands | 0.4.1675469240 (finds a hand's 21 points in a video, used from v9.26) | npm package `@mediapipe/hands` version `0.4.1675469240` (https://registry.npmjs.org/@mediapipe/hands/-/hands-0.4.1675469240.tgz, integrity sha512-GxoZvL1mmhJxFxjuyj7vnC++JIuInGznHBin5c7ZSq/RbcnGyfEcJrkM/bMu5K1Mz/2Ko+vEX6/+wewmEHPrHg==) | Apache 2.0 ([`mediapipe-hands-0.4.1675469240/LICENSE`](mediapipe-hands-0.4.1675469240/LICENSE)) |
| MediaPipe Pose | 0.5.1675469404 (finds a person's body in a video, used from v9.12) | npm package `@mediapipe/pose` version `0.5.1675469404` (https://registry.npmjs.org/@mediapipe/pose/-/pose-0.5.1675469404.tgz) | Apache 2.0 ([`mediapipe-pose-0.5.1675469404/LICENSE`](mediapipe-pose-0.5.1675469404/LICENSE)) |
| Inter | 4.0 (fonts, used from v6.00) | https://github.com/rsms/inter, release `v4.0` (Debian package `fonts-inter`) | SIL Open Font License 1.1 ([`inter-4/OFL.txt`](inter-4/OFL.txt)) |

Each file was taken from the tag above. The 13 files that v3.02 and earlier loaded from CDNs (`cdn.jsdelivr.net/npm/three@0.128.0` and `cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1`) were checked byte for byte against those CDN copies, and all are identical.

## three.js r187 (from v5.00)

`three-r187/` holds the 30 files v5.00 uses, unchanged from tag `r187` (commit `7e89746a687bb88271253698fa108b1dd59825d0`), plus one generated file:
- `build/three.module.js` and `build/three.core.js`. The repository publishes these unminified; GitHub Pages compresses them in transit.
- From `examples/jsm/`: OrbitControls, the GLTF, OBJ, MTL, FBX, STL, PLY, TGA, Draco and KTX2 loaders, and everything they import (BufferGeometryUtils, SkeletonUtils, WorkerPool, NURBS curves, ColorSpaces, fflate, ktx-parse, zstddec, the Meshopt decoder).
- The Draco decoders (`libs/draco/`, full and glTF-only, WebAssembly and JavaScript) and the Basis transcoder (`libs/basis/`).
- `generated/basis_worker.js`: the KTX2 transcoder worker, built by [`tools/make_basis_worker.mjs`](../tools/make_basis_worker.mjs) exactly as KTX2Loader builds it at runtime. It is a file instead of a `blob:` URL so the page's strict policy stays in force (the transcoder evaluates code, which a `blob:` worker would inherit the policy against). The upstream check rebuilds it from the official files and compares it byte for byte.
- `generated/worker/OBJLoader.js`, `STLLoader.js`, `PLYLoader.js` (from v6.03): the official r187 loaders with one line changed, the `import ... from 'three'` now pointing at `../../build/three.core.js`, because workers don't read import maps. Built by [`tools/make_worker_loader.py`](../tools/make_worker_loader.py); the upstream check rebuilds them from the official files and compares them byte for byte. Paradigm's background reader imports them, after the page has fetched each one against its pinned hash.

From v6.07 to v6.09, the Studio added these unchanged r187 files:
- v6.07 (shadows): the horizontal and vertical blur shaders, for the soft contact shadow.
- v6.08 (post-processing): `postprocessing/` (EffectComposer, RenderPass, ShaderPass, OutputPass, MaskPass, Pass, GTAOPass, BokehPass, UnrealBloomPass), the shaders they use (Copy, Output, GTAO, Poisson denoise, Bokeh, luminosity high-pass) and `math/SimplexNoise.js`.
- v6.09 (environments): `loaders/HDRLoader.js` and six HDR images from `examples/textures/equirectangular/` (8.8 MB in all, each downloaded only when chosen):

  | File | Name and author on Poly Haven |
  |---|---|
  | `ferndale_studio_04_1k.hdr` | Ferndale Studio 04, by Dimitrios Savva and Jarod Guest |
  | `monochrome_studio_02_1k.hdr` | Monochrome Studio 02, by Grzegorz Wronkowski |
  | `venice_sunset_1k.hdr` | Venice Sunset, by Greg Zaal |
  | `quarry_01_1k.hdr` | Quarry 01, by Sergej Majboroda |
  | `pedestrian_overpass_1k.hdr` | Pedestrian Overpass, by Greg Zaal |
  | `moonless_golf_1k.hdr` | Moonless Golf, by Greg Zaal |

  All six are CC0 on Poly Haven (checked on polyhaven.com), and Paradigm credits each one in the Studio when it's chosen. They are byte for byte the copies in three.js r187, so the upstream check covers them too.

From v6.16, `build/three.webgpu.js` and `build/three.tsl.js` (unchanged r187 files) hold three.js's WebGPU renderer and its node shading language. They share `build/three.core.js` with the WebGL build, and are only downloaded when the WebGPU (beta) engine is switched on in Settings. From v6.18, `examples/jsm/tsl/display/` (SSAONode, depthAwareBlur, BloomNode, DepthOfFieldNode, GaussianBlurNode; unchanged r187 files) hold the WebGPU versions of the Lighting effects, loaded only when an effect is on with WebGPU. From v6.19 they're joined by SSGINode, SSRNode, TRAANode, boxBlur and ImportanceSampledEnvironment, and `tsl/utils/` TAAUtils, RNoise and SpecularHelpers (unchanged r187 files), for live global illumination and reflections.

Only the files reachable from what Paradigm imports are included. `three-r128/` stays for v3.03 to v4.05.

## Ray tracing (from v6.11)

`three-gpu-pathtracer-0.0.28/` holds the 72 files that `core/WebGLPathTracer.js` imports, and `three-mesh-bvh-0.9.18/` the 55 files of three-mesh-bvh's `src/index.js` that it uses, all unchanged from the tags above (the folders mirror each repository's `src/`). Paradigm imports them only when you press Render a ray-traced still, and pins every one of them in the import map.

three-mesh-bvh's repository keeps 6 files as templates (`*.template.js`) and makes a direct and an `_indirect` version of each when it builds. Those 12 `*.generated.js` files are built by [`tools/make_bvh_generated.py`](../tools/make_bvh_generated.py), which implements the three directives the templates use (`@if INDIRECT`, `@else`/`@endif`, `@echo INDIRECT_STRING`) and refuses anything else. The upstream check rebuilds them from the official templates and compares them byte for byte, so these files are anchored outside this repository like the rest.

Version 0.0.28 of three-gpu-pathtracer is the first made for three.js r187. Its WebGL path tracer is marked as deprecated in favour of a WebGPU one, which needs three.js's WebGPU renderer. From v6.21 Paradigm uses that one on the WebGPU engine (below) and keeps 0.0.28 for WebGL.

### Model export (from v7.06)

`three-r187/examples/jsm/exporters/` holds three.js's GLTFExporter, OBJExporter, STLExporter, PLYExporter and USDZExporter from the r187 release, unchanged, used by Export › 3D model.

### The Studio (from v8.00)

`three-r187/examples/jsm/controls/TransformControls.js` is three.js's move, rotate and scale handles from the r187 release, unchanged, used by the Studio workspace. The Studio's simplifier is the vendored meshoptimizer, and Merge vertices uses three.js's `BufferGeometryUtils`, both already here.

### More formats (from v7.07)

`three-r187/examples/jsm/loaders/` adds three.js's 3MFLoader, ColladaLoader (with `collada/ColladaParser.js` and `collada/ColladaComposer.js`) and USDLoader (with `usd/USDAParser.js`, `usd/USDCParser.js` and `usd/USDComposer.js`) from the r187 release, unchanged. They are fetched only when a 3MF, DAE or USD file is opened. The deprecated USDZLoader wrapper is not included; USDLoader reads USDZ, USDA and USDC.

### On WebGPU (from v6.21)

`three-gpu-pathtracer-0.0.30/` holds the 81 files that `webgpu/WebGPUPathTracer.js` imports (not the denoiser or upscaler, which need two more libraries Paradigm doesn't use), and `three-mesh-bvh-0.10.0/` the 73 files of three-mesh-bvh's `src/index.js` and `src/webgpu/index.js` that it uses, unchanged from the tags above. The WebGPU path tracer needs three-mesh-bvh 0.10, so the import map gives it its own: a `scopes` entry maps `three-mesh-bvh` and `three-mesh-bvh/webgpu` to 0.10.0 for modules inside these two folders only, and everything else keeps 0.9.18. Every module is pinned in the import map, and `tools/verify.py` checks scoped entries like the top-level ones.

three-mesh-bvh 0.10.0 has one more template, `utils/Revision.template.js`, which writes the package version (`@echo VERSION`). Its publish build writes `package.json`'s version as it is, so `tools/make_bvh_generated.py` reads it from the official `package.json` at the pinned commit, and the upstream check fetches that file too. Its 13 `*.generated.js` files are rebuilt and compared byte for byte like 0.9.18's.

## Decoders for compressed models (added in v3.04, three.js r128)

Loaded only when a model needs them:
- **Draco:** `examples/js/loaders/DRACOLoader.js`, plus decoders in `examples/js/libs/draco/`.
  - The glTF-only build in `gltf/` is used for `.gltf` and `.glb` files.
  - The full build is used for standalone `.drc` files.
  - Each build comes in WebAssembly and plain-JavaScript versions.
- **Meshopt:** `examples/js/libs/meshopt_decoder.js`.
- **KTX2 / Basis Universal:** `examples/js/loaders/BasisTextureLoader.js` and `examples/js/libs/basis/`, plus the files in `classic/` described below.

These are unmodified files from three.js tag `r128`, except for the `classic/` folder.

## Files in `classic/` (changed from the originals)

In r128, three.js publishes the KTX2 loader and its helpers only as ES modules. Paradigm loads three.js as classic scripts, so these are classic-script builds of the r128 originals. Only the module wiring was changed; no logic was changed.

| File | Original (three.js r128) | Change |
|---|---|---|
| `classic/KTX2Loader.js` | `examples/jsm/loaders/KTX2Loader.js` | The 4 `import` statements became reads from `THREE`, `window.KTXParse` and `window.ZSTDDecoder`, and `export { KTX2Loader }` became `THREE.KTX2Loader = KTX2Loader`. Wrapped in a function. |
| `classic/ktx-parse.js` | `examples/jsm/libs/ktx-parse.module.js` | The final `export {...}` became `window.KTXParse = {...}`. Wrapped in a function. |
| `classic/zstddec.js` | `examples/jsm/libs/zstddec.module.js` | `export class ZSTDDecoder` became `class ZSTDDecoder` plus `window.ZSTDDecoder = ZSTDDecoder`. Wrapped in a function. |
| `classic/basis_worker.js` | Generated | The Basis transcoder worker, built exactly as `BasisTextureLoader._initTranscoder()` builds it at runtime (its constants, `basis_transcoder.js` and its worker function). Saved as a file so the worker is served from `vendor/` instead of a `blob:` URL. The Basis transcoder uses `new Function` internally; a `blob:` worker would inherit the page's strict policy and be blocked, while a worker file does not inherit it. |


## How these files are protected (from v4.05)

- **Pinned in the page.** From v4.05, every page pins each file it loads, all 28 scripts and decoder files, with a Subresource Integrity hash (sha384) written in the page's own script, which the Content Security Policy pins in turn. If a file here changes, the browser refuses it, and Paradigm says a library file failed its integrity check. Opened straight from disk, browsers can't check integrity, so the files load without it there.
- **Pinned in the import map (from v5.00).** v5.00 pins each three.js r187 module with an integrity hash in its import map, and its decoder files in its script.
- **Checked against the official sources.** [`tools/verify_upstream.py`](../tools/verify_upstream.py) downloads the official files with git and compares them byte for byte, from:
  - three.js, tag `r128`, commit `d4aa9e00ea29808534a3e082f602c544e5f2419c`
  - three.js, tag `r187`, commit `7e89746a687bb88271253698fa108b1dd59825d0`
  - JSZip, tag `v3.10.1`, commit `0f2f1e4d0509514417db83fe5b86bde90e0ffe8d`
  - meshoptimizer, tag `v1.3`, commit `9e1f07b159d3cb777f1c67ed31fc11fd117986f4`
  - three-mesh-bvh, tag `v0.9.18`, commit `1d92383233482f12512ef0804748de45ad7f2f60`
  - three-gpu-pathtracer, tag `v0.0.28`, commit `80d188848fd7ca0ae4c565392d0487d9770d5aa6`
  - three-mesh-bvh, tag `v0.10.0`, commit `92072f8e98ca9756c16530934c5b5391351611c2`
  - three-gpu-pathtracer, tag `v0.0.30`, commit `e8247313952f4a1bad7acdce49dbc853990297f3`

  This anchor sits outside this repository, so changing a file here and its checksum below together still fails. The 4 `classic/` files are changed builds, so they're checked by reading, as described above. The check runs on every push, every pull request and weekly.
- **Live site compared with the repository.** [`tools/verify_live.py`](../tools/verify_live.py) downloads every file from GitHub Pages daily and after deployments, and compares it with `main`.

## Inter fonts (from v6.00)

`inter-4/` holds three fonts made from Inter 4.0: Regular and SemiBold for the interface, and Inter Display SemiBold for the wordmark and headings. Each is cut down to the characters Paradigm shows (Latin letters and accents, punctuation, arrows, °, ×, −, ✓) and saved as WOFF with `fontTools`:

```
python3 -m fontTools.subset Inter-Regular.otf --unicodes="U+0020-007E,U+00A0-00FF,U+2010-2027,U+2030-2044,U+20AC,U+2122,U+2190-2193,U+2212,U+2713" --layout-features="kern,tnum,calt,liga,case" --flavor=woff
```

The three files add up to 80 KB. They load from this folder, never from a font service, and the page shows the system font until they arrive.

## Compressed export (from v8.14)

Export › 3D model can compress GLB and glTF files (#121). Three libraries do the work, each fetched only the first time it's needed and checked against its pinned hash:
- `meshoptimizer-1.3/meshopt_encoder.js`: the Meshopt encoder from the same meshoptimizer release as the simplifier (tag `v1.3`), unchanged, pinned in the import map. Lossless: every point comes back exactly.
- `draco-1.5.9/draco_encoder_wrapper.js` and `draco_encoder.wasm`: Google's Draco encoder from tag `1.5.9`, unchanged. The wrapper is loaded as a script with its integrity hash; it builds no code at run time, so it runs on the page under its strict policy.
- `basis_universal-2.50/basis_encoder.wasm` and `generated/basis_encoder_worker.js`: Basis Universal's KTX2 encoder from tag `v2_50`. The worker is the official `webgl/encoder/build/basis_encoder.js`, unchanged, followed by Paradigm's message handler, built by [`tools/make_basis_encoder_worker.py`](../tools/make_basis_encoder_worker.py). Like the KTX2 transcoder's worker it is a file rather than a `blob:` URL, because the encoder's bindings build functions at run time, which the page's policy forbids. The page fetches it against its pinned hash, then starts it (the browser's second request isn't hash-checked, as with the transcoder's worker), and sends it the WebAssembly, which the page has also checked. The upstream check rebuilds the worker from the official file and compares it byte for byte.

Paradigm's own code, in the page, rewrites the GLB that three.js's GLTFExporter writes: KTX2 pictures with `KHR_texture_basisu`, Meshopt views with `EXT_meshopt_compression`, Draco primitives with `KHR_draco_mesh_compression`.

## CAD files (from v8.15)

STEP, IGES and BREP files (#122) are read by OpenCascade, compiled to WebAssembly by occt-import-js (tag `0.0.23`): `occt-import-js-0.0.23/occt-import-js.wasm` (7.6 MB, unchanged) and `generated/occt_worker.js`, the official `dist/occt-import-js.js`, unchanged, followed by Paradigm's message handler, built by [`tools/make_occt_worker.py`](../tools/make_occt_worker.py). occt-import-js ships a worker too, but it loads the WebAssembly by itself; Paradigm's handler takes it from the page, which fetches it against its pinned hash. Both are fetched only when a CAD file is opened, and the upstream check rebuilds the worker and compares it byte for byte. OpenCascade and occt-import-js are under the LGPL 2.1 (OpenCascade with its exception): they are used unchanged, as separate files, and can be swapped for another build of the same version.

VRM avatars (also #122) need no library: a VRM file is a GLB, read by three.js's GLTFLoader, and Paradigm reads the VRM details itself.

## Animating from a video (from v9.12)

Animate from a video (#257) finds a person's body in each frame with Google's MediaPipe Pose, from the npm package `@mediapipe/pose` `0.5.1675469404`, unchanged: `pose.js`, the SIMD WebAssembly build (`pose_solution_simd_wasm_bin.js` and `.wasm`), its packed assets (`pose_solution_packed_assets_loader.js` and `.data`), the graph (`pose_web.binarypb`) and the full landmark model (`pose_landmark_full.tflite`). The package's non-SIMD build and its lite and heavy models are left out. The package has no licence file of its own (its `package.json` says Apache-2.0), so `LICENSE` is the Apache 2.0 text.

Every one of these files is pinned in the page with a SHA-384 hash. The model files are fetched with that integrity check and handed to MediaPipe from memory, and the scripts MediaPipe adds to the page are given their hash before they load, so the browser refuses a changed copy. They are loaded only when someone animates from a video.

## Hands from a video (from v9.26)

Hands from a video (#299) reads each hand with Google's MediaPipe Hands, from the npm package `@mediapipe/hands` `0.4.1675469240`, unchanged: `hands.js`, the SIMD WebAssembly build (`hands_solution_simd_wasm_bin.js` and `.wasm`), its packed assets (`hands_solution_packed_assets_loader.js` and `.data`, which hold the palm finder), the graph (`hands.binarypb`) and the full hand model (`hand_landmark_full.tflite`). The non-SIMD build and the lite model are left out. As with Pose, `LICENSE` is the Apache 2.0 text, since the package has none of its own.

The files are pinned and loaded the same way as Pose's, only when someone animates from a video with **Read the hands and fingers** on. Pose is always loaded first: both packages load their WebAssembly under the same global names, and each keeps the copy it loaded.

## SHA-256 checksums

| File | SHA-256 |
|---|---|
| `basis_universal-2.50/basis_encoder.wasm` | `48d4e39ccaa1e290a17d00c13b353a728227bb439108d5e6c944fe6ab80552db` |
| `basis_universal-2.50/generated/basis_encoder_worker.js` | `0cea7e3032e31529eaa2b81990437cac3f359abbfa4ec6e3b0e06de633c15aa0` |
| `draco-1.5.9/draco_encoder.wasm` | `89579de81b9d64cd1dc8accd57ab0c0793aa045fad851c97f465e99a5948c0fb` |
| `draco-1.5.9/draco_encoder_wrapper.js` | `657b46870d43fa34ba81b524699559d4acebd4972251da026e11422991fe7563` |
| `inter-4/Inter-Regular.woff` | `26720e5b42f0ae8b8428fd4caeef9d19777b26392436bb034bcf4afe9add49c2` |
| `inter-4/Inter-SemiBold.woff` | `3377830ba06d14c9b3f6f1b654d6abe99466fb9c4b737c5a8a2a2a516fad8018` |
| `inter-4/InterDisplay-SemiBold.woff` | `d832644238224e0952aee4c71172e38d6a0ea1fc372e82348433ebaf8cad807c` |
| `jszip-3.10.1/jszip.min.js` | `acc7e41455a80765b5fd9c7ee1b8078a6d160bbbca455aeae854de65c947d59e` |
| `onnxruntime-web-1.31.1/LICENSE` | `2f07c72751aed99790b8a4869cf2311df85a860b22ded05fa22803587a48922c` |
| `onnxruntime-web-1.31.1/ort-wasm-simd-threaded.wasm` | `4b884c203b0fa48d057be3332c65513ff85aa3c5bddd6946acc0fab7ecda001d` |
| `onnxruntime-web-1.31.1/ort.wasm.bundle.min.mjs` | `51bd7168175767324ab0acfcfc4ca94a096a3826e3ebac9ccc4f195eb865f8dd` |
| `opencv-zoo-2022/LICENSE` | `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4` |
| `opencv-zoo-2022/image_classification_mobilenetv2_2022apr.onnx` | `c0c3f76d93fa3fd6580652a45618618a220fced18babf65774ed169de0432ad5` |
| `opencv-zoo-2022/object_detection_nanodet_2022nov.onnx` | `4b82da9944b88577175ee23a459dce2e26e6e4be573def65b1055dc2d9720186` |
| `mediapipe-hands-0.4.1675469240/hand_landmark_full.tflite` | `8c026882c9ec059ce0f8e75266bee5a9a23c341a40e0000df755374d3d1b9b68` |
| `mediapipe-hands-0.4.1675469240/hands.binarypb` | `ab76c4215fca99cc2db1b5885cb8398d210e59ebe685245f72e692b4b58421e4` |
| `mediapipe-hands-0.4.1675469240/hands.js` | `a68b21c9553d614384f7f459622e46e02e3c9cfdf7392915a2fa1d615e338473` |
| `mediapipe-hands-0.4.1675469240/hands_solution_packed_assets.data` | `bdce7b66bfc5b39ba86a47775c98e0b186fe73f8308c2279f852af4c89ffdf42` |
| `mediapipe-hands-0.4.1675469240/hands_solution_packed_assets_loader.js` | `d05c073a62a0c8d2d21c18bc8f158424ece0078ea00a636e9527083b10ca1e17` |
| `mediapipe-hands-0.4.1675469240/hands_solution_simd_wasm_bin.js` | `7720172e0775636e64955fb1091958c8294e01aa100c3272b59b2a543c028cb5` |
| `mediapipe-hands-0.4.1675469240/hands_solution_simd_wasm_bin.wasm` | `78ef7eb86ebc6424ac06b13f89b9a1fc01ff35e07520e37de98887cf88c06653` |
| `mediapipe-pose-0.5.1675469404/pose.js` | `fcb703afcce65d0a1c540f6a70c3bb45fc84521498c21a9d4160265dde648ab4` |
| `mediapipe-pose-0.5.1675469404/pose_landmark_full.tflite` | `e9a5c5cb17f736fafd4c2ec1da3b3d331d6edbe8a0d32395855aeb2cdfd64b9f` |
| `mediapipe-pose-0.5.1675469404/pose_solution_packed_assets.data` | `a63c614bef30d35947f13be361820b1e4e3bec9cfeebf4d11216a18373108e85` |
| `mediapipe-pose-0.5.1675469404/pose_solution_packed_assets_loader.js` | `d7aa29b7d8e11b5c97a58d719e982dd15c2de72995d95112d60492b854840a36` |
| `mediapipe-pose-0.5.1675469404/pose_solution_simd_wasm_bin.js` | `3983d1dca31d945d81abb70b18dd61f28ef4736e112463d7cfb1cbadef588127` |
| `mediapipe-pose-0.5.1675469404/pose_solution_simd_wasm_bin.wasm` | `195a929430e2ce130b3efb82e64ba27c8e68cb0f6bad870b715688060ea6f7e2` |
| `mediapipe-pose-0.5.1675469404/pose_web.binarypb` | `dc8efd1c2d62007b34278467407fda5f70847f41310e0e39f0f59fc17b1d01f7` |
| `meshoptimizer-1.3/meshopt_encoder.js` | `22c128be3e22b187e2d2661882fc62f51e995f409c0fe14c9f6358cfbaff1611` |
| `meshoptimizer-1.3/meshopt_simplifier.js` | `c3098ee4cb4fc242b84f064c88898e76e44bf58b0e1f693507f323c08cdbb5ed` |
| `occt-import-js-0.0.23/generated/occt_worker.js` | `f170775a5dc0a25ea92a4708d4e388ffe89744ddccf661701b93b6082d974095` |
| `occt-import-js-0.0.23/occt-import-js.wasm` | `33391fc9d94ea5c869a6718488bf0a9a464222bac9bdc764dfe1690cef281952` |
| `three-gpu-pathtracer-0.0.28/core/PathTracingRenderer.js` | `7b858e9d9cc4e0e2181b1d8c8ad5571e81fdca9ff4a78a662388a1accc4fa49e` |
| `three-gpu-pathtracer-0.0.28/core/PathTracingSceneGenerator.js` | `b22494c75c8a8304795d1005d86ca9c43b60e31a095c79549f48c897c0265110` |
| `three-gpu-pathtracer-0.0.28/core/WebGLPathTracer.js` | `3d0f8b8c47571d3af7717919097118663e70569e4510d4a0c27f975686b3247d` |
| `three-gpu-pathtracer-0.0.28/core/utils/BakedGeometry.js` | `abdf1aa133f0a58ff8d8dace4591a68da7de7e329db99684aca46e4d0fc396e0` |
| `three-gpu-pathtracer-0.0.28/core/utils/BufferAttributeUtils.js` | `d800e714c5806ebb983164f385f9850d0a3ca58fe98b69092bab2818d609ea7a` |
| `three-gpu-pathtracer-0.0.28/core/utils/GeometryPreparationUtils.js` | `157bf759942eb6f262f13c595c59787add3f7400f136f26197708c43a899dff6` |
| `three-gpu-pathtracer-0.0.28/core/utils/MeshDiff.js` | `12c0450110b884ca73a7c7bfae8fd2ae608b85bacdc4b3d55dab1520374e3e47` |
| `three-gpu-pathtracer-0.0.28/core/utils/StaticGeometryGenerator.js` | `1f90e69fc741042aacde8ade6e174b5ec594119574c4aa9e82a6b03b94e8921a` |
| `three-gpu-pathtracer-0.0.28/core/utils/convertToStaticGeometry.js` | `4831d543863a20d88543a8efb0770286c03b5d6b17a82401741091bff034a926` |
| `three-gpu-pathtracer-0.0.28/core/utils/mergeGeometries.js` | `2c1f5ded2245f1910b6e41ce5240bd38ab5d9da9d19d0bc446f298b4405d6611` |
| `three-gpu-pathtracer-0.0.28/core/utils/sceneUpdateUtils.js` | `8519eed8471038607cfee9a448761cc94681cb1ecbd3e0845bcbe5649434dfd2` |
| `three-gpu-pathtracer-0.0.28/materials/MaterialBase.js` | `3b34a08c4bd3be2c5462040d119dc3c6a034cc1f82e7259dc8db5ba62b5db74b` |
| `three-gpu-pathtracer-0.0.28/materials/fullscreen/BlendMaterial.js` | `fa82379f06db4c877748a79596671a044da7fd8e3051f1481339936eedcd18b1` |
| `three-gpu-pathtracer-0.0.28/materials/fullscreen/ClampedInterpolationMaterial.js` | `ed70fe70bfa8923575fca16e9aeac12d6ce7caa83ea0a222893633cacff37de1` |
| `three-gpu-pathtracer-0.0.28/materials/pathtracing/PhysicalPathTracingMaterial.js` | `22f148d1b7e68bef10b0e57c6d1924c96311b36ec4c22bc3b2747c330b48ae91` |
| `three-gpu-pathtracer-0.0.28/materials/pathtracing/glsl/attenuate_hit_function.glsl.js` | `c7b02aaf74d536aec75b056757a74e76471f6a9cd5836414adeda66d5e84fd5b` |
| `three-gpu-pathtracer-0.0.28/materials/pathtracing/glsl/camera_util_functions.glsl.js` | `83b4f8f74e73d2cc5463c45e2e8071c42408f5596705f6ff91229c5cb93dcaba` |
| `three-gpu-pathtracer-0.0.28/materials/pathtracing/glsl/direct_light_contribution_function.glsl.js` | `69232f83e78841236df2fee66bc7a5dcacf9ea922d85d1aac6b4c5daad13fafa` |
| `three-gpu-pathtracer-0.0.28/materials/pathtracing/glsl/get_surface_record_function.glsl.js` | `44439dd8b4f6d0a38bb627001795e6e85ebeadc0c7fe23071466587f709d2762` |
| `three-gpu-pathtracer-0.0.28/materials/pathtracing/glsl/index.js` | `5742f3db3aab2a832a2608c1b0f7b05f0701fa0f706447923a241b7c5fbf6edd` |
| `three-gpu-pathtracer-0.0.28/materials/pathtracing/glsl/render_structs.glsl.js` | `48ecade01ec37bd9c9c9e7d8d005af6da5dc0c2f1e918fe4983aac66ab716622` |
| `three-gpu-pathtracer-0.0.28/materials/pathtracing/glsl/trace_scene_function.glsl.js` | `d94bdd88fcdd1f4756f319f038033f8392a5a8e17bd55c4110767d746fc963d9` |
| `three-gpu-pathtracer-0.0.28/objects/PhysicalCamera.js` | `b1789705289c0587107f1ffdca2e5da4d797666b0467cc1f81a78587af5020bd` |
| `three-gpu-pathtracer-0.0.28/shader/bsdf/bsdf_functions.glsl.js` | `948a2a42d6a43ef6c7c3649f14a4c487232651a451cd8cdb3b9403dcee7e2736` |
| `three-gpu-pathtracer-0.0.28/shader/bsdf/fog_functions.glsl.js` | `0be16171d376d640dcf6fbb1b2ef9c4303e2baa52c0417b8b4e4faa8ab302426` |
| `three-gpu-pathtracer-0.0.28/shader/bsdf/ggx_functions.glsl.js` | `bbd8771bcf828e472a7f1c343b3fb14a744379cdd3430c4c6267506c65d85c5f` |
| `three-gpu-pathtracer-0.0.28/shader/bsdf/index.js` | `eed382ca0fd2636356d5102e39389db7a3f74bceacd8edac18ef2eeba4aa2465` |
| `three-gpu-pathtracer-0.0.28/shader/bsdf/iridescence_functions.glsl.js` | `45c2eb4ce32f454b5a2a9060d9eebfdfdd144f75953651c81f85c7ad2219c5d6` |
| `three-gpu-pathtracer-0.0.28/shader/bsdf/sheen_functions.glsl.js` | `a9feebe6a243a607d75e3ef904e23987a565f0e142093e2c60d8b213b778b5c8` |
| `three-gpu-pathtracer-0.0.28/shader/bvh/index.js` | `fdff59a61ef2e04ced6dd4bbcc7234bc44f83a78b324ff15b871a95146c2ee8a` |
| `three-gpu-pathtracer-0.0.28/shader/bvh/inside_fog_volume_function.glsl.js` | `e16aec80f9496e099ffb38ff696caf6c66f7647b268bc117c487fd0409bbb1e3` |
| `three-gpu-pathtracer-0.0.28/shader/bvh/ray_any_hit_function.glsl.js` | `0fd5db0062a4d539b05713f503c106fbb2e7320ad25acdae04ea99f8c97574ed` |
| `three-gpu-pathtracer-0.0.28/shader/common/fresnel_functions.glsl.js` | `53cfefc4c71029cd8315c85e1e887e23e6161cbadf5ca71983c5fa69e23b9d2e` |
| `three-gpu-pathtracer-0.0.28/shader/common/index.js` | `761aa4c54e7652315b36c59cf20bd6e6c1d1818cdddd9528677dcee86af4041d` |
| `three-gpu-pathtracer-0.0.28/shader/common/math_functions.glsl.js` | `cd5044ba3e23f03fd97ee66a821777d7a7b06f2cdc24110a6948dd0837d6e37a` |
| `three-gpu-pathtracer-0.0.28/shader/common/shape_intersection_functions.glsl.js` | `82712be5ebe74e151815581ca054e3ddccc941437c197410c9d4e812be0bb5a8` |
| `three-gpu-pathtracer-0.0.28/shader/common/texture_sample_functions.glsl.js` | `a21d29106e8f71db7b2d71767678fd67f59207fcb6ec0b86a293f483b4abcaf7` |
| `three-gpu-pathtracer-0.0.28/shader/common/util_functions.glsl.js` | `66c6c7693c3c692e6fa75f9291e2c7ff4803f148a513629528f78f90661f75b9` |
| `three-gpu-pathtracer-0.0.28/shader/rand/index.js` | `b32dce59631b0b1e9cf99bf9cd8c6f6d429fd749c00a5a3b066b3b162d6e4b38` |
| `three-gpu-pathtracer-0.0.28/shader/rand/pcg.glsl.js` | `ed81594cde7038b63ddbe4822082e3ecdf1a2888f9ec4ab3cbe7e50b0d7b1b52` |
| `three-gpu-pathtracer-0.0.28/shader/rand/sobol.glsl.js` | `7e6c1800737a1de2dc794dd6f023219098d3a84f89e1e05ccbb890c2856fe49f` |
| `three-gpu-pathtracer-0.0.28/shader/rand/stratified.glsl.js` | `44219b54f1f67f49e6e684852492c521a7417f8f0d73b3653b9c2e6b54c92bf3` |
| `three-gpu-pathtracer-0.0.28/shader/sampling/equirect_sampling_functions.glsl.js` | `d65b58a8362a812382d76d2dd3884c8f2a0fe0d7fbdd2467e35764ea68606353` |
| `three-gpu-pathtracer-0.0.28/shader/sampling/index.js` | `9befff9fc73e742463efe7d2f98b18ae7eef35c834380cf7b61f86bf230621bf` |
| `three-gpu-pathtracer-0.0.28/shader/sampling/light_sampling_functions.glsl.js` | `f50f432cd1a148bcd47360c6a9d82bfcc4216ed7d2e4d11932085aa9572ca1bc` |
| `three-gpu-pathtracer-0.0.28/shader/sampling/shape_sampling_functions.glsl.js` | `475bb5016fc54108b40e90bbe69c408639e78bd36e604034b33e057ba369f57d` |
| `three-gpu-pathtracer-0.0.28/shader/structs/camera_struct.glsl.js` | `7701f1ac13eba3056446ac3c83f7ca3597fff35c5d165e0dd177661b83a4511f` |
| `three-gpu-pathtracer-0.0.28/shader/structs/equirect_struct.glsl.js` | `c9d2688e5810ee2d133943c587dde4234b392dc0a6b376f12565035b45bb44a4` |
| `three-gpu-pathtracer-0.0.28/shader/structs/index.js` | `6fb5a5816165b50452772757ed392afb2f388e64121f41a9da20f445783721c3` |
| `three-gpu-pathtracer-0.0.28/shader/structs/lights_struct.glsl.js` | `d5c973da20468ae84fe6ef39e7f8f6c339da0fa78f532f8da5c90bd2289e67dc` |
| `three-gpu-pathtracer-0.0.28/shader/structs/material_struct.glsl.js` | `6d94cb70101d93c05425769993421ac8065d8da6cf0c318b7e79e20ee4aeeb2f` |
| `three-gpu-pathtracer-0.0.28/shader/structs/surface_record_struct.glsl.js` | `0af446f9d18a78e018dd898405ce74ce808f507d5140c9a957228a2e19219bd8` |
| `three-gpu-pathtracer-0.0.28/textures/BlueNoiseTexture.js` | `390450c1ba8276b6da6649344fa8f93ee2792d35030ae13176fb76ac377ac2f9` |
| `three-gpu-pathtracer-0.0.28/textures/GradientEquirectTexture.js` | `618929c30ea6d411b6fe9317051368ce2bf31dc102b90f1ed9e16e34516cbb7a` |
| `three-gpu-pathtracer-0.0.28/textures/ProceduralEquirectTexture.js` | `253942972eabea6b5b0760deda0bdc795574209994c7c1f4feb972dfb461c394` |
| `three-gpu-pathtracer-0.0.28/textures/blueNoise/BlueNoiseGenerator.js` | `294a24077d3201e3c12607b01953c50120a29d75667da2a58d0cdabf1a0934a8` |
| `three-gpu-pathtracer-0.0.28/textures/blueNoise/BlueNoiseSamples.js` | `4d3a3207c739f464207d91cd582d096a9d500c2646bed35851686a02382ac729` |
| `three-gpu-pathtracer-0.0.28/textures/blueNoise/utils.js` | `d8bb06299274b450b911da96df5861b42b51aea3cfb521eb0e60a3c0b2e76d8a` |
| `three-gpu-pathtracer-0.0.28/uniforms/AttributesTextureArray.js` | `3b57131bf0b15c421a7582d6b42420448dfdec6fead7a4851816ea7e3349c5b5` |
| `three-gpu-pathtracer-0.0.28/uniforms/EquirectHdrInfoUniform.js` | `f9c9863be62cf5aae90b9b32d94306b7490a5680a2c7d0f58cfc91d16996b64c` |
| `three-gpu-pathtracer-0.0.28/uniforms/FloatAttributeTextureArray.js` | `2b045c4ac53a7b4e927a27994ac82f6ddb52b958bb2388d41bdb3e0f968f5699` |
| `three-gpu-pathtracer-0.0.28/uniforms/LightsInfoUniformStruct.js` | `087cade2c691330f1c72622e1fb28f5aa9db2fdfa793b4fb089abf904cc5a484` |
| `three-gpu-pathtracer-0.0.28/uniforms/MaterialsTexture.js` | `d490fdee2d775feba5dab4571c8255c1093db78204aad298f959e35efa34fab1` |
| `three-gpu-pathtracer-0.0.28/uniforms/PhysicalCameraUniform.js` | `f39c61e90369c400e4890022054462e6c05e8df12004e209b3d5370f210a115d` |
| `three-gpu-pathtracer-0.0.28/uniforms/RenderTarget2DArray.js` | `9cd6423b2e5cb57527fac3952f07bd7f21e48e58b0ca3f2c9b789197ea6e68b6` |
| `three-gpu-pathtracer-0.0.28/uniforms/StratifiedSamplesTexture.js` | `5aff54b5857a855c4bd986ac76f296ee253ab4a661875e78740432956ebb9144` |
| `three-gpu-pathtracer-0.0.28/uniforms/stratified/StratifiedSampler.js` | `5282278e0821d94e09575f51c649a1c59bdbe6a689ee97e360aec56ba0d8fc38` |
| `three-gpu-pathtracer-0.0.28/uniforms/stratified/StratifiedSamplerCombined.js` | `a717f164a66c613c28d2e39d2b2f645feaf99d48a3f296bb22432d09801b75c0` |
| `three-gpu-pathtracer-0.0.28/utils/CubeToEquirectGenerator.js` | `b28ebbbb7c384e026e3694f911e3f0fcf999a963785b99cb2d5b06b0c110c71d` |
| `three-gpu-pathtracer-0.0.28/utils/SobolNumberMapGenerator.js` | `135d012c5a483cbd2a33893a4fcc760d52f6c3b0cfe6db00e71942da4fba1fdd` |
| `three-gpu-pathtracer-0.0.28/utils/TextureUtils.js` | `78a6c0d3ed64cd8afa7666d6cff34cb4e1246a3039d574485668186716d7b852` |
| `three-gpu-pathtracer-0.0.28/utils/bufferToHash.js` | `62248407ba0873b19c11ce5dee31b2eb30822ab52d0d11ff6393fb50f00bf70f` |
| `three-gpu-pathtracer-0.0.30/core/utils/GeometryPreparationUtils.js` | `405143a62f50f4a080cc09a31bc38545147cacec29f370ed2680e97670c8ff23` |
| `three-gpu-pathtracer-0.0.30/core/utils/sceneUpdateUtils.js` | `13eb36fb4733d1876a9b04676acc9fb9bf09768a851a9d5b706d154f730d1fe5` |
| `three-gpu-pathtracer-0.0.30/textures/BlueNoiseTexture.js` | `390450c1ba8276b6da6649344fa8f93ee2792d35030ae13176fb76ac377ac2f9` |
| `three-gpu-pathtracer-0.0.30/textures/blueNoise/BlueNoiseGenerator.js` | `294a24077d3201e3c12607b01953c50120a29d75667da2a58d0cdabf1a0934a8` |
| `three-gpu-pathtracer-0.0.30/textures/blueNoise/BlueNoiseSamples.js` | `4d3a3207c739f464207d91cd582d096a9d500c2646bed35851686a02382ac729` |
| `three-gpu-pathtracer-0.0.30/textures/blueNoise/utils.js` | `d8bb06299274b450b911da96df5861b42b51aea3cfb521eb0e60a3c0b2e76d8a` |
| `three-gpu-pathtracer-0.0.30/uniforms/LightsInfoUniformStruct.js` | `087cade2c691330f1c72622e1fb28f5aa9db2fdfa793b4fb089abf904cc5a484` |
| `three-gpu-pathtracer-0.0.30/uniforms/MaterialsTexture.js` | `32be4e99fafaee1b41a56f1e0dfc9c4838904810dbee19612502d4791661410a` |
| `three-gpu-pathtracer-0.0.30/utils/CubeToEquirectGenerator.js` | `1303ac26958b0d3ffaff59e3c1604f69e18f21a104c0bb3169be4b6e5397cb17` |
| `three-gpu-pathtracer-0.0.30/utils/FrameWatchdog.js` | `c511854e6a4312dd3f2979844ef5903ed48bb6a38306df19430558405fd8d309` |
| `three-gpu-pathtracer-0.0.30/utils/TextureUtils.js` | `78a6c0d3ed64cd8afa7666d6cff34cb4e1246a3039d574485668186716d7b852` |
| `three-gpu-pathtracer-0.0.30/utils/bufferToHash.js` | `62248407ba0873b19c11ce5dee31b2eb30822ab52d0d11ff6393fb50f00bf70f` |
| `three-gpu-pathtracer-0.0.30/webgpu/AtlasTexture.js` | `9544639b76a1284997090076d5db5860a5c220788a4ac2a3d0ab4384c1aa992d` |
| `three-gpu-pathtracer-0.0.30/webgpu/BlurredEnvMapGenerator.js` | `22fb2891471478b7080daa723df2bf34ccd2252c4eb8c41f0630131d7b25ae1e` |
| `three-gpu-pathtracer-0.0.30/webgpu/EmissiveTrianglesInfo.js` | `ce18655199c66524bb36023f6b7d8168e1a43c92cdceb63f02057a81f064270c` |
| `three-gpu-pathtracer-0.0.30/webgpu/EnvironmentCdfTexture.js` | `ef925eef5fbd983857a0a814df5ffc87516effa1d2d8fb90d5159b85a5dd3ce3` |
| `three-gpu-pathtracer-0.0.30/webgpu/EquirectBackgroundInfo.js` | `7bc16b1f6fecb64d34b1e3aa1575200aed9e14f513d7ea9e2ec6571719e430b1` |
| `three-gpu-pathtracer-0.0.30/webgpu/EquirectHdrInfoNode.js` | `2aa42666220f4039adcd0c01792b1e830ff8457d225ebf80ee2cdb445d05b9e5` |
| `three-gpu-pathtracer-0.0.30/webgpu/LightTreeBVH.js` | `1f104f90e7d2b40dde7af552986f89eee5419b4632e69fecbc67125f3f957cb0` |
| `three-gpu-pathtracer-0.0.30/webgpu/LightsInfoNode.js` | `0d409fd886c05525bd771b9270568241104ded92e984c2ec07c681f8e9eb0983` |
| `three-gpu-pathtracer-0.0.30/webgpu/LinearDataTexture.js` | `22e4319d66ebf547bf5817bd8115b2e87c5c20e197a67679499c136096162ff6` |
| `three-gpu-pathtracer-0.0.30/webgpu/MegaKernelPathTracer.js` | `bb4eb3b2fc8939b9475cd095c0e101e2fa015a13379bd97ad7f3bdd504cbf52c` |
| `three-gpu-pathtracer-0.0.30/webgpu/PathTracerBackend.js` | `c0490ef04eae131c3109cd67657590a85ce821955d4967bbe4c6945c4534b944` |
| `three-gpu-pathtracer-0.0.30/webgpu/TurquinTexture.js` | `00302b2e8018a00f3d052b3d2c3cb154271edbce2a76069bce5568641c30a6fd` |
| `three-gpu-pathtracer-0.0.30/webgpu/WaveFrontPathTracer.js` | `022ce6198eacfb18a5629dc214f1e45d5fc2132cd9cc2700886c3a769d905939` |
| `three-gpu-pathtracer-0.0.30/webgpu/WebGPUPathTracer.js` | `8382a5bdf486aea7100fbbf49d4c73cb430fc5efb60e7307fd19d1df9776221b` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/ComputeKernel.js` | `813bcc3fe0d2a9543503b9705cc5317eb706dc01b7cd7aa46121171540785aba` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/CopyBufferKernel.js` | `f74837066bd5059b6b47f5c9cbb08153b5207df0dd458e9c731aaa294e6573c7` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/PathTracerMegaKernel.js` | `547fd7441b54dfc94d4ad7d4693ec5a9a8f9cea43a2f33f9def3cc3af5f14c38` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/TallySampleCountsKernel.js` | `b420714b8a5c0a052d09e33881bf136d2380ab262862755f3aac1e1aee1d7ec1` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/ZeroOutBufferKernel.js` | `a72c24102af83504b802e831cdcdc371afe2a44abd5f487bd7c4a1200935aeb4` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/ZeroOutKernel.js` | `e889a8d651f4b558bbc35fd47351a9e9d26b628fcde3f231903de449ff220e53` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/targets.js` | `a365db41191f3a450465201c99cc8533cab75dc24ed591c538da6794f04b3e0c` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/CameraMediumKernel.js` | `903a23bd2c0a752d710f485dd28a6ecc0f2b3b2ff20bd2b25a889719d8878261` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/CameraRayKernel.js` | `1e4760f912dad5b7f463b42329e9bb6aa501c3c145d1564c2e8691ad17bfe6bc` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/LogicKernel.js` | `8dbd8e544f4d15397645ffde8b1c078b2013f1b189c5536ff694c62ca84dcf29` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/MaterialKernel.js` | `bf91cdcbcd190c0d19d74d7f0245825681dbe925d27be5ddd5c7d3e3659a6a55` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/PixelQueueRebuildDispatchKernel.js` | `e5a7f5a6381f36dbd5f19de0a45f7f5c12ae4bbf36cd73d0d244874bde3543a9` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/PopulatePixelIndicesKernel.js` | `33b3d590167dcef2d353bb7dc898607301e6ca6eb2a8525031c219de2e38531d` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/QueueLengthToDispatchKernel.js` | `e912e581118865fb89e3afda9c859b34cc5a86a6e8520b772bc0fdd67b475415` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/QueueMediumWalksKernel.js` | `634aeec698192cc83a9b351d0a1225746ccfec6bede0737949ddaafca6f8ac8c` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/RebuildPixelQueueKernel.js` | `795abf36ad0412a2725dc15fee8122801267df60605db03204d0aa12534acd1f` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/ResetSlotsKernel.js` | `493249b0c69d0b348e1a66007d3e54e8ba2d94e79399a7a194bec6613fd4df72` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/SortByMaterialKernel.js` | `3b6ad90351d6dd220ba96c42edd26c44e40c0beb6880eb95acfb8905da89b2cf` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/SubsurfaceKernel.js` | `93b27f17feadfdf3479628d97d435cd7cbfa5c6f993dec200b608cea11f49ffb` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/TraceRayKernel.js` | `a1851b47d7e5239fed38929e9ee0d5b19a398d3e3fde65b122990120e50a030a` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/TraceShadowRayKernel.js` | `7a91694ad2e5ba934313b0d9a310fce6e0e057875637f58d8e6a3ce80bcd7254` |
| `three-gpu-pathtracer-0.0.30/webgpu/compute/wavefront/structs.js` | `eca9b0e0f9fb196580eac9a103c2c204454460659d1bdaabf354de261a83de22` |
| `three-gpu-pathtracer-0.0.30/webgpu/constants.js` | `344107c940db69d93a91ecb03a9ea018be094307e5221ca1550f4e5742f1e693` |
| `three-gpu-pathtracer-0.0.30/webgpu/materialGraphs/MaterialGraphBuilder.js` | `4bd4f9d15ad2f38c0e6b30d7c5e08d064cc0526cf363714c85a322d596309bfc` |
| `three-gpu-pathtracer-0.0.30/webgpu/materialGraphs/MaterialGraphs.js` | `63b91ddc2742789605d6630aab2ad46603f895eeb75752fdc13749408223900f` |
| `three-gpu-pathtracer-0.0.30/webgpu/materialGraphs/materialGraph.wgsl.js` | `9911ac951963760c504b14f3a4d28bc758cadf6ccd694f045e66b67f4d4ec9da` |
| `three-gpu-pathtracer-0.0.30/webgpu/materials/RenderToScreenMaterial.js` | `336ca2f32c1df0fe003940178fae578c76c2bab6972947e2efd5af05b8177d30` |
| `three-gpu-pathtracer-0.0.30/webgpu/materials/debug/AtlasDebugMaterial.js` | `ed17698ae8d8ad6eb324a1debab95469a6fbfacc858090417983f01bf9c4d69b` |
| `three-gpu-pathtracer-0.0.30/webgpu/materials/debug/AuxDebugMaterial.js` | `dfec7fcbd7936bc177965f0edf9de4162d07d528ece4cf16ebabdf960fc3a743` |
| `three-gpu-pathtracer-0.0.30/webgpu/materials/debug/SampleDensityMaterial.js` | `2ccd5f163fb1728000bfce40897ea9f5c174165e0764eb338f4aa2e1d50d486f` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/DependentStructTypeNode.js` | `884a8fe768ca151dde506f38481a88feba223ae3471d9a997ece6a4cd0198ee8` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/NodeProxyObject.js` | `bc92ead68739b40329bc4035d6df580299262b0c144809f121320f85ac979dcd` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/PathtracerBVHComputeData.js` | `59a4e3d2799ec9b43a90ded8df232c911c79600ab44b9ed0964d08229347b771` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/auxiliary.wgsl.js` | `65751358061120798b3b623233575d872dd682cbccebe0b90ae93d52029d0038` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/cdf.wgsl.js` | `261786ba547a8abbc4c2e9ca524e65ade9b9f0ab66a4368a1c9c19980564fa9b` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/debugBounds.wgsl.js` | `23acbb3a709ff6a80091c147771f834d40b1eb880e030094bd18f0952f38dafc` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/eon.wgsl.js` | `5ba539a3e576d51483bfca78ed22fe08ef40db5dc84927c9de71ec18294e0066` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/features.js` | `70fca01f0c6df5c167c28443e37c6c26214efa1f092cdd1c9a8d2f38c3275ff7` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/ggx.wgsl.js` | `050646f8533a243c74de6855bea1958d1da42b080db5f1b8216877de7a90e049` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/lights.wgsl.js` | `756c4d469bb01124e4d2f0e111cc537ef858eaaf423326c82e15cc300f7b721b` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/material.wgsl.js` | `eb92c63f7001f66a97c422ed07f1f2f5e3efb2fde0cc2dc5a6b3421aa556621d` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/medium.wgsl.js` | `184ed01a957eda7f050d2555dd2bcb4af42117ecf9f54e1de83a10bb9badc2f8` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/output.wgsl.js` | `ea80422229f904de905d02935ccecba97bab06c42f5422dca753969be25e00c8` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/rand/bluedither.wgsl.js` | `b51bb75db8816d74b6f257eb89a70ba814d22c8c2216a4411aded52a13a13788` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/rand/pcg.wgsl.js` | `275588e8494e03e0ddc706b7c49e96dc685ac0c60916f0ba84678468b80391c6` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/rand/sobol.wgsl.js` | `12557c8d054f319b844c5929cba04303ed292abe4f4d0f3de363a959ab0cdeb1` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/random.wgsl.js` | `d2a6124ffbf39934f1f67d03e85a996a9548a54364453f5d1a564a8b03b595e6` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/sampling.wgsl.js` | `aef137942fe2d882676414e978b2f75a7c51cc20a31c0733c0264996da2b7a37` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/sheen.wgsl.js` | `3b6d36aaf8eb50887963dd3f229a90e8b7874e674b9bebe564f25a37f2a12702` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/structs.wgsl.js` | `edaf4013627ddfa790f2797c15e3f7cbc13c5e380704d9788028241cf22d7b0d` |
| `three-gpu-pathtracer-0.0.30/webgpu/nodes/utils.wgsl.js` | `f95a5ac5f262da39b77ced295a514a4a06e541f6a0e1254a05d7f7fe374714b2` |
| `three-gpu-pathtracer-0.0.30/webgpu/shadingModels/GLTFShadingModel.js` | `a297d6340d1c8979127fc98c50ab42dc8debb052fca4df9ac51e50f5c92937fa` |
| `three-gpu-pathtracer-0.0.30/webgpu/shadingModels/ShadingModel.js` | `43022bd25f76e217528965323280e662e69b574eb1f16785aaefdff425c70df2` |
| `three-gpu-pathtracer-0.0.30/webgpu/shims/MaterialGraphShims.js` | `5a811649b84efc111ca7f076607517ccb5a3673099a10d3dc632adcebb273ba7` |
| `three-gpu-pathtracer-0.0.30/webgpu/shims/nearPlaneBounds.js` | `e78fd7dd997d810cd835866d35ff8ef54fce5e126a93d541d5524d13d6ce7e28` |
| `three-mesh-bvh-0.10.0/core/BVH.js` | `405b5d67565c833a297d5375d5d3207b9f46147adece003d856df8a020cbc466` |
| `three-mesh-bvh-0.10.0/core/BVHTraversalHelper.js` | `68959d21d75001e2fdb345b4890821991c2044c9d9fd938132fc926b3035f2db` |
| `three-mesh-bvh-0.10.0/core/Constants.js` | `e90ef67390dd02a67c3d26a1308475c91b8f4436c1a987f207aa334731c08f48` |
| `three-mesh-bvh-0.10.0/core/GeometryBVH.js` | `9fe83530a0fbd55b7512afaa0b9670879d0986f9283c96669f0b5ba6a5c00259` |
| `three-mesh-bvh-0.10.0/core/LineBVH.js` | `6c72049d8337a68d66fe0d63d79dc70bea9c99a003eb0566f2ed56155e13ee5f` |
| `three-mesh-bvh-0.10.0/core/MeshBVH.js` | `de87efcd3e0b49f1a06e346dbe7f775adc15ec5f702b53fbfa3cfb96a933968b` |
| `three-mesh-bvh-0.10.0/core/ObjectBVH.js` | `e1f7f05fbf72bb0d8f5fa1f2f61c857ed4d8903d64ae83a985e9ba4f5836550b` |
| `three-mesh-bvh-0.10.0/core/PointsBVH.js` | `7fe0d0dc8b0f9477547d999e0aa09fb2cb5f2c0b162ed1eb7c340d8e5bb930b9` |
| `three-mesh-bvh-0.10.0/core/SkinnedMeshBVH.js` | `8305377bc8fb72d597418b0e708754a2e452f00ddeec405356f0926542c837d0` |
| `three-mesh-bvh-0.10.0/core/build/buildTree.js` | `c312a7fea22f54b7bf86190b62a95404eca925eed6d4c0b4b58c8f745f0a8fa2` |
| `three-mesh-bvh-0.10.0/core/build/computeBoundsUtils.js` | `b0596bd329f99f9dcc5f33c3af909ca853726c07d7d7ced42ca974319a46b3e4` |
| `three-mesh-bvh-0.10.0/core/build/geometryUtils.js` | `dedc70c09e82c82b07ce291d8af383c05ca49ea2438d9bfefe002b025b551c79` |
| `three-mesh-bvh-0.10.0/core/build/sortUtils.js` | `54923f99e4d5e779943b0c211b12a2c65b3a9f5579da6e1d589b1088128a3add` |
| `three-mesh-bvh-0.10.0/core/build/splitUtils.js` | `cade001dfba2da5761706105a4b65908ca7d4413085d91a54b6974f4c9752067` |
| `three-mesh-bvh-0.10.0/core/cast/bvhcast.js` | `be889ce017e3fb0d2758a40082969fbbc3db6d0a1bdb098a88e4f404e5e20ddd` |
| `three-mesh-bvh-0.10.0/core/cast/closestPointToGeometry.generated.js` | `7223621cf40f1224adfb69b5b86f4444673a60c4565b32121968b26e4ecaa5ee` |
| `three-mesh-bvh-0.10.0/core/cast/closestPointToGeometry_indirect.generated.js` | `3181baa07d8903d655a47a07595c3748198796cc75c95b8ec79184951424c83a` |
| `three-mesh-bvh-0.10.0/core/cast/closestPointToPoint.js` | `296711939d33aab99c7b887fedd97dae5a53a35ff6bb2ad9f9ecb181a5badcd4` |
| `three-mesh-bvh-0.10.0/core/cast/intersectsGeometry.generated.js` | `5d65956daf2a8dd6dc203a4841697ec3d6ddda3fd579b1c2491ca033f5f23753` |
| `three-mesh-bvh-0.10.0/core/cast/intersectsGeometry_indirect.generated.js` | `e74e14ebe59fdf1c7638830023e4c3b91255d10953c73009f94c12035bdb3d78` |
| `three-mesh-bvh-0.10.0/core/cast/raycast.generated.js` | `f1a048c24c35254c0391ab89cb6028762c848c3dec2d0a6328260c699d0c6bf2` |
| `three-mesh-bvh-0.10.0/core/cast/raycastFirst.generated.js` | `8f0905acbc31bcd6a88c5535c745ba14292f7d984460ceb4a94c63508519f0f6` |
| `three-mesh-bvh-0.10.0/core/cast/raycastFirst_indirect.generated.js` | `8f684dac324d470dfc2753b45fc1d6faccb9856ed817d874549d6b5ff24cf4a4` |
| `three-mesh-bvh-0.10.0/core/cast/raycast_indirect.generated.js` | `e1950c91a46783d03d091c5054c15368526181a80205f1f0a673e33c04b4b765` |
| `three-mesh-bvh-0.10.0/core/cast/refit.generated.js` | `34b83fc00940d94f51461a6dc694bd589521cf82684b57067853c084b8493815` |
| `three-mesh-bvh-0.10.0/core/cast/refit_indirect.generated.js` | `9bc345c2eee48c50773eadd2cb6e00a7650a21a9d28e4d3557e5cdd3798750ae` |
| `three-mesh-bvh-0.10.0/core/cast/shapecast.js` | `9fa4aed17f4e2895c2b1a34cb0f072c37acc8ded99868066d4f07fa0e2f570a2` |
| `three-mesh-bvh-0.10.0/core/utils/BufferStack.js` | `c94b20fde61b58d10596ff4c969667eb19ac19f09c7397f3f4fc06449abc0375` |
| `three-mesh-bvh-0.10.0/core/utils/intersectUtils.js` | `b98f82110a9c6c45a3b29a9e79583a4f35f0f1f4bd7d126c8fc072112546540c` |
| `three-mesh-bvh-0.10.0/core/utils/iterationUtils.generated.js` | `ecde74642c9ae89f4ea68309319d8ad0f0451e845da9af12f5add6627fb5ee25` |
| `three-mesh-bvh-0.10.0/core/utils/iterationUtils_indirect.generated.js` | `4e09a215b926a70e89cce43399ec050e214fd74e413fbb6c03d9327beeb3a1c9` |
| `three-mesh-bvh-0.10.0/core/utils/nodeBufferUtils.js` | `8632a4444c086c1984a471bc75f0902964cbcd52013aba06c73df4403401b0b2` |
| `three-mesh-bvh-0.10.0/debug/Debug.js` | `89e23aed54b12ad28e92b32aa3a6fad8388946d1eb621e1036b44352a0c789de` |
| `three-mesh-bvh-0.10.0/index.js` | `9e39835086b719e895bbbdf56ccaaea43e7b55771a71a6a26ce996ca479c3856` |
| `three-mesh-bvh-0.10.0/math/ExtendedTriangle.js` | `20e6af81044d9c5d095da0e838ea7d9f1c1ecb129f1280bc7ddd71ff43c8f6c5` |
| `three-mesh-bvh-0.10.0/math/MathUtilities.js` | `9b1f8facd181b29506c32dda303097c3c2515b95c19ac1f5121e8d8a9946154b` |
| `three-mesh-bvh-0.10.0/math/OrientedBox.js` | `5e4a4b7f842842dd7a276a268be3aa9aa155506a835400fb92172df196347e84` |
| `three-mesh-bvh-0.10.0/math/SeparatingAxisBounds.js` | `3e608a7bb5acc71d1f09af9a3b169518ea4de7cc436f11f7d868f5823ac09434` |
| `three-mesh-bvh-0.10.0/objects/BVHHelper.js` | `64941bff784413c2c3f6dfef781c4a8ecfd9a99313e102927900642c03310d02` |
| `three-mesh-bvh-0.10.0/utils/ArrayBoxUtilities.js` | `56c502a363c0ad7890f341c18ffb39339ab2a4df29a263427944c790349bca33` |
| `three-mesh-bvh-0.10.0/utils/BufferUtils.js` | `27d8346035643cfb2f7303aa0aee7315ea35b80df643976c034591ca9f001746` |
| `three-mesh-bvh-0.10.0/utils/ExtendedTrianglePool.js` | `b6bf7e421537d4cb7be66f6d7a60a87eb8a96b45b41e51e89e344f81f4295a37` |
| `three-mesh-bvh-0.10.0/utils/ExtensionUtilities.js` | `bfd3997c8350432e4388e799e93c4dff8b84fa26094558f2f083272ae1f9859b` |
| `three-mesh-bvh-0.10.0/utils/GeometryRayIntersectUtilities.js` | `cbb52046616cc9e0c9c5d20e309b8ce5d0b1c7695937a5cf1db8baebdc5b5a34` |
| `three-mesh-bvh-0.10.0/utils/InstanceUtilities.js` | `b28cc9aa8168f8e5e90b8a5caf5b90590a275d202a3c9204affea20e3bc82f20` |
| `three-mesh-bvh-0.10.0/utils/PrimitivePool.js` | `91c2510b6414084634479cacb9af1dee2f56114025108d68ab0ae01814ba329a` |
| `three-mesh-bvh-0.10.0/utils/Revision.generated.js` | `3534914aea0c9ca55d31aa6b46477184cb05b1db2980c7b2290d2ef9f5092d2b` |
| `three-mesh-bvh-0.10.0/utils/StaticGeometryGenerator.js` | `1449a338f92c7c0fe90a41917b991782091b469ccbd94ce052c9a3a157ab0fd2` |
| `three-mesh-bvh-0.10.0/utils/ThreeRayIntersectUtilities.js` | `157bed8831521365f325ed5c4c1827f6d7b7afa0a6cf2b0cbc2ec34df0043240` |
| `three-mesh-bvh-0.10.0/utils/TriangleUtilities.js` | `1b6118e427f613160570f22da94b1016420d1b692610aaade00d74a83736b8ce` |
| `three-mesh-bvh-0.10.0/webgl/BVHShaderGLSL.js` | `1680ce1b28a7eee5db9f339378c90b2eaffe64b3aa66badad3ab401e8fd4cf1c` |
| `three-mesh-bvh-0.10.0/webgl/MeshBVHUniformStruct.js` | `44ecf9812b1cf6855863dcef9075edac426ea7697a5f1e723ccd8ba395c71970` |
| `three-mesh-bvh-0.10.0/webgl/VertexAttributeTexture.js` | `92faf674385c53a00b53d04f07418caf74dcd7d9c355b68556e2b1d85472c68e` |
| `three-mesh-bvh-0.10.0/webgl/glsl/bvh_distance_functions.glsl.js` | `e8b716d9cf0740a9c0a898d9f6498ba7bc33bc09add5e4fb7f0279092f86e855` |
| `three-mesh-bvh-0.10.0/webgl/glsl/bvh_ray_functions.glsl.js` | `1da5da042843d879e1170086a7f479b70ba89b600603ae3eaceeeafd648475a5` |
| `three-mesh-bvh-0.10.0/webgl/glsl/bvh_struct_definitions.glsl.js` | `e196322216da3954a5bace7c091cd19308b78c0988650ef71a790a5d8c88c97c` |
| `three-mesh-bvh-0.10.0/webgl/glsl/common_functions.glsl.js` | `19ee249214138a0d9aba7712121cccd06780640e53a3f0edb7f80c61780e0bae` |
| `three-mesh-bvh-0.10.0/webgpu/BVHComputeData.js` | `e7612137519c7f16e94385c9a80ab66c3afcd4632f17429d848ba7fc47a7bd5f` |
| `three-mesh-bvh-0.10.0/webgpu/ClusteredBVH.js` | `2f73c106db9522e8755654f5ffc6d0dcc1fd90d095b1bb1d64a3ec92fc29c52f` |
| `three-mesh-bvh-0.10.0/webgpu/index.js` | `8846f52c0af5d7a0b1f48b8c65c371bf9f040eec2bee5598d35bf0bc4eb7046e` |
| `three-mesh-bvh-0.10.0/webgpu/nodes/NodeProxy.js` | `e968309da42cc23716d1c886ebb70a082b9ca9cee571e7baa541a57ce6b7692a` |
| `three-mesh-bvh-0.10.0/webgpu/nodes/WGSLTagFnNode.js` | `b4eb3db59e0ceaff2a3119b2a6210850276c4a4d50732c2f79ec4c405bc76891` |
| `three-mesh-bvh-0.10.0/webgpu/shapecastFns/getClosestPointToPointFn.js` | `38a30de599e0bd230b294f0394af92577af2d41d9e2590c26566f32d4962e60d` |
| `three-mesh-bvh-0.10.0/webgpu/shapecastFns/getRaycastAnyHitFn.js` | `049af397adb6dfc7e220a39289e81ace112674d49180249c6921d128a2facf42` |
| `three-mesh-bvh-0.10.0/webgpu/shapecastFns/getRaycastFirstHitFn.js` | `17758fcb8c96b14ee7ecf2c42579fa42f4125905b6491672292ff9307bd8b473` |
| `three-mesh-bvh-0.10.0/webgpu/shapecastFns/getSampleTrianglePointFn.js` | `1b0bf818782355b2a40e0d3d2fd6d1382f0b74341eb1bcf3260d8a090d6b54ac` |
| `three-mesh-bvh-0.10.0/webgpu/shapecastFns/getShapecastFn.js` | `f8c6cce50a08189e140585eb59171f13085479bc706e96cdd71ecf7f2dc0dcf9` |
| `three-mesh-bvh-0.10.0/webgpu/shapecastFns/getVertexFn.js` | `38fc2d92130481b3f2d32a3cec8ab463fbfd08037b10ea4ef3f1dec0fcd0fb32` |
| `three-mesh-bvh-0.10.0/webgpu/shapecastFns/rayShapecastUtils.js` | `87fa2012ecb2957c864016df7db65fba2dd6ddad34448b89b540f0a17649e51b` |
| `three-mesh-bvh-0.10.0/webgpu/tsl/constants.js` | `d241d2d9dc4b7527fb08243bcfe355d4636151201f19e88fc31dffcdde0b45e2` |
| `three-mesh-bvh-0.10.0/webgpu/tsl/fns.js` | `8197bc127c2cf906e2797f46a8ee873a042b37fcb3e3b718ea4c0868842fd2a0` |
| `three-mesh-bvh-0.10.0/webgpu/tsl/structs.js` | `868943e477e8350ce031a156ce93e60823175b798e2106c2727d1eb624ba5502` |
| `three-mesh-bvh-0.10.0/webgpu/utils/packBVHBufferUtils.js` | `ceb92ab039148243bd602bf2dc36480bd81e2c0ddc02bb75a0105610b8171d61` |
| `three-mesh-bvh-0.9.18/core/BVH.js` | `2a0813bf437c245e14937bb929776b7106f48d94bc98cf96cc106f54356b8a34` |
| `three-mesh-bvh-0.9.18/core/BVHTraversalHelper.js` | `68959d21d75001e2fdb345b4890821991c2044c9d9fd938132fc926b3035f2db` |
| `three-mesh-bvh-0.9.18/core/Constants.js` | `e90ef67390dd02a67c3d26a1308475c91b8f4436c1a987f207aa334731c08f48` |
| `three-mesh-bvh-0.9.18/core/GeometryBVH.js` | `1ce7464e1f77be01e69029ffbb3d76b182b38f6a10947763e46891696888bf7f` |
| `three-mesh-bvh-0.9.18/core/LineBVH.js` | `5e494eeab88a8f473081ef206c854d5c72a6139e50866e047ff06ab9fbdb67f3` |
| `three-mesh-bvh-0.9.18/core/MeshBVH.js` | `fd1f0e3413bb9d76eead54e58d74e3a87ae12e6e293c2e52ceef1be013469e80` |
| `three-mesh-bvh-0.9.18/core/ObjectBVH.js` | `01b3cac6e88d72bbea2c1dd04f9f10393a5364049d2d2496448752a488f3aea3` |
| `three-mesh-bvh-0.9.18/core/PointsBVH.js` | `8abcd7a85bbb9621b13837ef9ef2e431de21548f582b97a87dcbea7022e73d0e` |
| `three-mesh-bvh-0.9.18/core/SkinnedMeshBVH.js` | `8305377bc8fb72d597418b0e708754a2e452f00ddeec405356f0926542c837d0` |
| `three-mesh-bvh-0.9.18/core/build/buildTree.js` | `c312a7fea22f54b7bf86190b62a95404eca925eed6d4c0b4b58c8f745f0a8fa2` |
| `three-mesh-bvh-0.9.18/core/build/computeBoundsUtils.js` | `b0596bd329f99f9dcc5f33c3af909ca853726c07d7d7ced42ca974319a46b3e4` |
| `three-mesh-bvh-0.9.18/core/build/geometryUtils.js` | `ae71dfbadf9e6a3a8963b0784aaf4d3f1b12a7ee8a8f3bccc9b251c838360e3e` |
| `three-mesh-bvh-0.9.18/core/build/sortUtils.js` | `54923f99e4d5e779943b0c211b12a2c65b3a9f5579da6e1d589b1088128a3add` |
| `three-mesh-bvh-0.9.18/core/build/splitUtils.js` | `b15849b6a8cfcd729b458e47b124c23907c3a5d88f694fdf59f9c0c2ca7eb93d` |
| `three-mesh-bvh-0.9.18/core/cast/bvhcast.js` | `be889ce017e3fb0d2758a40082969fbbc3db6d0a1bdb098a88e4f404e5e20ddd` |
| `three-mesh-bvh-0.9.18/core/cast/closestPointToGeometry.generated.js` | `7223621cf40f1224adfb69b5b86f4444673a60c4565b32121968b26e4ecaa5ee` |
| `three-mesh-bvh-0.9.18/core/cast/closestPointToGeometry_indirect.generated.js` | `3181baa07d8903d655a47a07595c3748198796cc75c95b8ec79184951424c83a` |
| `three-mesh-bvh-0.9.18/core/cast/closestPointToPoint.js` | `296711939d33aab99c7b887fedd97dae5a53a35ff6bb2ad9f9ecb181a5badcd4` |
| `three-mesh-bvh-0.9.18/core/cast/intersectsGeometry.generated.js` | `5d65956daf2a8dd6dc203a4841697ec3d6ddda3fd579b1c2491ca033f5f23753` |
| `three-mesh-bvh-0.9.18/core/cast/intersectsGeometry_indirect.generated.js` | `e74e14ebe59fdf1c7638830023e4c3b91255d10953c73009f94c12035bdb3d78` |
| `three-mesh-bvh-0.9.18/core/cast/raycast.generated.js` | `f1a048c24c35254c0391ab89cb6028762c848c3dec2d0a6328260c699d0c6bf2` |
| `three-mesh-bvh-0.9.18/core/cast/raycastFirst.generated.js` | `8f0905acbc31bcd6a88c5535c745ba14292f7d984460ceb4a94c63508519f0f6` |
| `three-mesh-bvh-0.9.18/core/cast/raycastFirst_indirect.generated.js` | `8f684dac324d470dfc2753b45fc1d6faccb9856ed817d874549d6b5ff24cf4a4` |
| `three-mesh-bvh-0.9.18/core/cast/raycast_indirect.generated.js` | `e1950c91a46783d03d091c5054c15368526181a80205f1f0a673e33c04b4b765` |
| `three-mesh-bvh-0.9.18/core/cast/refit.generated.js` | `34b83fc00940d94f51461a6dc694bd589521cf82684b57067853c084b8493815` |
| `three-mesh-bvh-0.9.18/core/cast/refit_indirect.generated.js` | `9bc345c2eee48c50773eadd2cb6e00a7650a21a9d28e4d3557e5cdd3798750ae` |
| `three-mesh-bvh-0.9.18/core/cast/shapecast.js` | `9fa4aed17f4e2895c2b1a34cb0f072c37acc8ded99868066d4f07fa0e2f570a2` |
| `three-mesh-bvh-0.9.18/core/utils/BufferStack.js` | `c94b20fde61b58d10596ff4c969667eb19ac19f09c7397f3f4fc06449abc0375` |
| `three-mesh-bvh-0.9.18/core/utils/intersectUtils.js` | `b98f82110a9c6c45a3b29a9e79583a4f35f0f1f4bd7d126c8fc072112546540c` |
| `three-mesh-bvh-0.9.18/core/utils/iterationUtils.generated.js` | `ecde74642c9ae89f4ea68309319d8ad0f0451e845da9af12f5add6627fb5ee25` |
| `three-mesh-bvh-0.9.18/core/utils/iterationUtils_indirect.generated.js` | `4e09a215b926a70e89cce43399ec050e214fd74e413fbb6c03d9327beeb3a1c9` |
| `three-mesh-bvh-0.9.18/core/utils/nodeBufferUtils.js` | `8632a4444c086c1984a471bc75f0902964cbcd52013aba06c73df4403401b0b2` |
| `three-mesh-bvh-0.9.18/debug/Debug.js` | `89e23aed54b12ad28e92b32aa3a6fad8388946d1eb621e1036b44352a0c789de` |
| `three-mesh-bvh-0.9.18/index.js` | `efadf3334005a46ea097f2b9d05b5c7aa5082ec873ee83ca95c2e967831795f9` |
| `three-mesh-bvh-0.9.18/math/ExtendedTriangle.js` | `20e6af81044d9c5d095da0e838ea7d9f1c1ecb129f1280bc7ddd71ff43c8f6c5` |
| `three-mesh-bvh-0.9.18/math/MathUtilities.js` | `9b1f8facd181b29506c32dda303097c3c2515b95c19ac1f5121e8d8a9946154b` |
| `three-mesh-bvh-0.9.18/math/OrientedBox.js` | `023cb8751d0b14541904f831b85c2935e01f6c311077a8d93b03c3d15db1504d` |
| `three-mesh-bvh-0.9.18/math/SeparatingAxisBounds.js` | `3e608a7bb5acc71d1f09af9a3b169518ea4de7cc436f11f7d868f5823ac09434` |
| `three-mesh-bvh-0.9.18/objects/BVHHelper.js` | `31938e93768bbfad44bcb1bdf5a05201c354e413f96b5d47e477accd5113d609` |
| `three-mesh-bvh-0.9.18/utils/ArrayBoxUtilities.js` | `56c502a363c0ad7890f341c18ffb39339ab2a4df29a263427944c790349bca33` |
| `three-mesh-bvh-0.9.18/utils/BufferUtils.js` | `b83540dd60363892ce18082c5910a8e2cc87f37d6e811768830a0f34863b5658` |
| `three-mesh-bvh-0.9.18/utils/ExtendedTrianglePool.js` | `b6bf7e421537d4cb7be66f6d7a60a87eb8a96b45b41e51e89e344f81f4295a37` |
| `three-mesh-bvh-0.9.18/utils/ExtensionUtilities.js` | `bfd3997c8350432e4388e799e93c4dff8b84fa26094558f2f083272ae1f9859b` |
| `three-mesh-bvh-0.9.18/utils/GeometryRayIntersectUtilities.js` | `cbb52046616cc9e0c9c5d20e309b8ce5d0b1c7695937a5cf1db8baebdc5b5a34` |
| `three-mesh-bvh-0.9.18/utils/PrimitivePool.js` | `91c2510b6414084634479cacb9af1dee2f56114025108d68ab0ae01814ba329a` |
| `three-mesh-bvh-0.9.18/utils/StaticGeometryGenerator.js` | `1449a338f92c7c0fe90a41917b991782091b469ccbd94ce052c9a3a157ab0fd2` |
| `three-mesh-bvh-0.9.18/utils/ThreeRayIntersectUtilities.js` | `157bed8831521365f325ed5c4c1827f6d7b7afa0a6cf2b0cbc2ec34df0043240` |
| `three-mesh-bvh-0.9.18/utils/TriangleUtilities.js` | `1b6118e427f613160570f22da94b1016420d1b692610aaade00d74a83736b8ce` |
| `three-mesh-bvh-0.9.18/webgl/BVHShaderGLSL.js` | `1680ce1b28a7eee5db9f339378c90b2eaffe64b3aa66badad3ab401e8fd4cf1c` |
| `three-mesh-bvh-0.9.18/webgl/MeshBVHUniformStruct.js` | `44ecf9812b1cf6855863dcef9075edac426ea7697a5f1e723ccd8ba395c71970` |
| `three-mesh-bvh-0.9.18/webgl/VertexAttributeTexture.js` | `92faf674385c53a00b53d04f07418caf74dcd7d9c355b68556e2b1d85472c68e` |
| `three-mesh-bvh-0.9.18/webgl/glsl/bvh_distance_functions.glsl.js` | `e8b716d9cf0740a9c0a898d9f6498ba7bc33bc09add5e4fb7f0279092f86e855` |
| `three-mesh-bvh-0.9.18/webgl/glsl/bvh_ray_functions.glsl.js` | `1da5da042843d879e1170086a7f479b70ba89b600603ae3eaceeeafd648475a5` |
| `three-mesh-bvh-0.9.18/webgl/glsl/bvh_struct_definitions.glsl.js` | `e196322216da3954a5bace7c091cd19308b78c0988650ef71a790a5d8c88c97c` |
| `three-mesh-bvh-0.9.18/webgl/glsl/common_functions.glsl.js` | `19ee249214138a0d9aba7712121cccd06780640e53a3f0edb7f80c61780e0bae` |
| `three-r128/build/three.min.js` | `9274bbcec8d96168626c732b5d31c775aa8cfb7eaa0599bec0c175908a2c1ce2` |
| `three-r128/classic/KTX2Loader.js` | `5d526452d0644f2d8504925032ab19b58aa2bf6ed211803870fab9deef8a957d` |
| `three-r128/classic/basis_worker.js` | `6bdeda1afcdf6abde3399329c15a52d5b9d8374ee615aa90447860a524020e97` |
| `three-r128/classic/ktx-parse.js` | `49db222c8bedda81b574d6430dcf7e8be6ffcbbba5066aec620a2b8f8556f725` |
| `three-r128/classic/zstddec.js` | `99724c378a8a901e2edffaf93311a3c868452218cdbd7d75dc2a8d2f37085e70` |
| `three-r128/examples/js/controls/OrbitControls.js` | `02bb4ade710f3e607329e37a21f098bc3ac70eb6e33daf8a65e79f4db785e7b2` |
| `three-r128/examples/js/curves/NURBSCurve.js` | `6bea9d35591160847730a5c799716b87f49ba012ebd9dc5d355bc7c7fe1abeb3` |
| `three-r128/examples/js/curves/NURBSUtils.js` | `775f543054208238176c9471c67015b68e24c45c2e60de9d2c59e3eadb5c47ee` |
| `three-r128/examples/js/libs/basis/basis_transcoder.js` | `b352d4fb1b2b5f66877a37c418d061693cee99245bdaf38e6b6ba17c9f34a964` |
| `three-r128/examples/js/libs/basis/basis_transcoder.wasm` | `e7dcac729b9e38208a1382f17da3d64a3108a8390e95c912d24bd95b7bc2fb5b` |
| `three-r128/examples/js/libs/draco/draco_decoder.js` | `11798da0910b6fa2de7b85c48ff8512debf5e766b6bf29b6f66adcec94d04d1b` |
| `three-r128/examples/js/libs/draco/draco_decoder.wasm` | `92322d1cabaa55c8e216c983e58670043b063af59d86a7b6ae8201452ff7987f` |
| `three-r128/examples/js/libs/draco/draco_wasm_wrapper.js` | `172082724384a06e30a97760835a1723f14ac31b6b5cecb4a5ac82b1deae121a` |
| `three-r128/examples/js/libs/draco/gltf/draco_decoder.js` | `bafef89650284d70a1c51bce232cbeffb3f3f57394e7b695908406baf816edc4` |
| `three-r128/examples/js/libs/draco/gltf/draco_decoder.wasm` | `32b19d590ca48d4478f74788170c7b713e0addf1f8dbab5cb07e3b2ad5f6e32e` |
| `three-r128/examples/js/libs/draco/gltf/draco_wasm_wrapper.js` | `fc724571efc24138ffb7e430fb1c5c59a9760e64c1c3fdb98cc2503d110a3846` |
| `three-r128/examples/js/libs/fflate.min.js` | `798b397d482f2ff743452362e880f1be4b683c43d7b2db3e8751f7412e7d5f4b` |
| `three-r128/examples/js/libs/meshopt_decoder.js` | `849c1e7c10ee574b7948b5e14fa774f839dbcaf499b00b6d8dff93dce56f7957` |
| `three-r128/examples/js/loaders/BasisTextureLoader.js` | `912c6d7b4c1bc110f6e7c4f75f47902ce5e2b662ace029566d9538bd970bb34c` |
| `three-r128/examples/js/loaders/DRACOLoader.js` | `bbd4a1bb08f05d9c8df1b411644a1fc31a32fdcd36489e5bcdfe6c4fa2b8e4e9` |
| `three-r128/examples/js/loaders/FBXLoader.js` | `a5732b0dcdf530ecfd5ff21eb96e9343fc8e40dd75e548730352e6cfb79342b1` |
| `three-r128/examples/js/loaders/GLTFLoader.js` | `5c15967ba830918a9caea6338712c994c354bccd4edc4569bde411c3ec06a3e6` |
| `three-r128/examples/js/loaders/MTLLoader.js` | `cc11c50f0a3c2a9d92b0447378718819b6d6d8ab92a872062d9e6926e94c648f` |
| `three-r128/examples/js/loaders/OBJLoader.js` | `e3c4cf3a6b061b6956e8e8d5cc360cf95da456dcced32961f859c8be6849a579` |
| `three-r128/examples/js/loaders/PLYLoader.js` | `0a75d83753f655fb8c1ab50ef2eacb1e31cd685aadfce31a9c5f6dc60a275961` |
| `three-r128/examples/js/loaders/STLLoader.js` | `c392b93d1331e64082cbd76deb850fe5de11385472a3f4c5b7fe82ba216cb49e` |
| `three-r128/examples/js/loaders/TGALoader.js` | `919899fb923e9c2f09e0bada9a5d9d0de1f4fffdedd91ca3d981abfeeaab1d1c` |
| `three-r187/build/three.core.js` | `613e370f76638fdef83926642bf256dc9615684922de1ce1f63a8583e5d78578` |
| `three-r187/build/three.module.js` | `104f56145899722094556490d787aae0617cc2fc3382f31df02d724ea1aee341` |
| `three-r187/build/three.tsl.js` | `d8f3cdb8b85b799a5631bd9a8d77e185d88ce1eb1bb051f48b332728a5423e3f` |
| `three-r187/build/three.webgpu.js` | `eafead3154ec06093f3108bddceab360f048a6fcebd7c085d5aae0ab5404bd25` |
| `three-r187/examples/jsm/controls/OrbitControls.js` | `e7fca2fe9e7670a828af9b28084669a5909445b7f36f1f26cee9bf8f2961c32c` |
| `three-r187/examples/jsm/controls/TransformControls.js` | `151befe25bb0d68626f9a6b033625b7b0cf6848e39ba71623b7bed8e3df565d6` |
| `three-r187/examples/jsm/curves/NURBSCurve.js` | `f5aaeff3ed9b659c3d9c599878ede3106d93665e3243e502a09375f2edaed7fa` |
| `three-r187/examples/jsm/curves/NURBSUtils.js` | `c6bd7c4137d585098923f189687898ea3e8762ea3ecbe255d749a56353894379` |
| `three-r187/examples/jsm/exporters/GLTFExporter.js` | `569793baeba62baeb4ab0b3619b6b1495b45d4b2ba9690430497adb58307bdf2` |
| `three-r187/examples/jsm/exporters/OBJExporter.js` | `07ff71681b4aaba69561a6a272f20fd3e16c49ded3329fa361d1c93aa9fcc769` |
| `three-r187/examples/jsm/exporters/PLYExporter.js` | `3459f884884b21051e122ae25c7c7ba744825f9adc1449818ce42f565db14151` |
| `three-r187/examples/jsm/exporters/STLExporter.js` | `6508e5f79d120c7fdb677430342179609b27f59942dd6a2e215eef3ff60a7e60` |
| `three-r187/examples/jsm/exporters/USDZExporter.js` | `06e27fd44bab2172929717aa076a7c264dd24a9071357aea415028aaad2df794` |
| `three-r187/examples/jsm/libs/basis/basis_transcoder.js` | `8478b5b6d6b74e7d3082b89f6417321d8d1dc0307f2b30d4484bb11b441696a1` |
| `three-r187/examples/jsm/libs/basis/basis_transcoder.wasm` | `6cf17dc889352c42e9acf8897107978d127005fe3386c36a0e3845e27967630a` |
| `three-r187/examples/jsm/libs/draco/draco_decoder.js` | `30e4d486fa020737af10e3c56197693e5b904bdc05b8bfa5d7b06751dec6da04` |
| `three-r187/examples/jsm/libs/draco/draco_decoder.wasm` | `c55a594e8ffd18426d36b27fea9618af3df5e173640a3e56d46f09d76f0574f2` |
| `three-r187/examples/jsm/libs/draco/draco_wasm_wrapper.js` | `e8049906ef3f8f75d3456c22a3f31bfdfe5b5b5bd09ccdec613b9e9a49d554d8` |
| `three-r187/examples/jsm/libs/draco/gltf/draco_decoder.js` | `8625489da79a805f4f2a7d511c3e52d8b4085608a9d2a4d5f4f9de5db0aea04f` |
| `three-r187/examples/jsm/libs/draco/gltf/draco_decoder.wasm` | `a680d927bed9cb864ddbd63521868891af2bfbe755092761b4837487618df8ac` |
| `three-r187/examples/jsm/libs/draco/gltf/draco_wasm_wrapper.js` | `8bb2952d2ba7d67e1414f8df819410cb0434a666be53f671fff75f68843d76f6` |
| `three-r187/examples/jsm/libs/fflate.module.js` | `4ab9828cf361a8009b71094ea251e076168de20f72eaa1e745da8aba88c725ac` |
| `three-r187/examples/jsm/libs/ktx-parse.module.js` | `f40c491f6c44dde511268121f778a0050e73b1a15fd844c1ae2c78c73213eafc` |
| `three-r187/examples/jsm/libs/meshopt_decoder.module.js` | `d428e73a000057c6c94bfcedc3412d0c2dc14ca8800e88553aab05113ad2bf19` |
| `three-r187/examples/jsm/libs/zstddec.module.js` | `5cbf818e842628a4464e748594a6deae18ceddda3c2f541e7b3a0ff5fc7611e2` |
| `three-r187/examples/jsm/loaders/3MFLoader.js` | `154d7cb43f9fd3f936350209c99e591f4dbe2f61f014862043f9e151b047e1c6` |
| `three-r187/examples/jsm/loaders/ColladaLoader.js` | `539406f55a8b7aaafecb00672d0a76f9f393b81c1eacb6131b8ee9431f0d14ac` |
| `three-r187/examples/jsm/loaders/DRACOLoader.js` | `344684542690b7381d86970bbc428a87c89293730f9e9ec8be592b9e5b3263a9` |
| `three-r187/examples/jsm/loaders/FBXLoader.js` | `04daa9a7054f17838b78a114e7d400c05d08d72afa7b62f2fc1d508909a6df3c` |
| `three-r187/examples/jsm/loaders/GLTFLoader.js` | `532ac726e120039acbcd6cf54328c57acbf7b438176afaa6951257126d11bff1` |
| `three-r187/examples/jsm/loaders/HDRLoader.js` | `0986b578f9acd14cec74e5ee85e07f45e681b40bcd229a601a0391201f9b5ff1` |
| `three-r187/examples/jsm/loaders/KTX2Loader.js` | `468143c5e5e6a3103eb262963c80a19c0e1a6490df4b6cdf383420b59c450942` |
| `three-r187/examples/jsm/loaders/MTLLoader.js` | `19ea5563d215d4b2bb4ac2f8d84a6f2cb208d0ef560c7c4946e09ac6c29a919e` |
| `three-r187/examples/jsm/loaders/OBJLoader.js` | `355484026ac163fdeceececaa943b0473a2e169444015cd2209cc7d27b5b894d` |
| `three-r187/examples/jsm/loaders/PLYLoader.js` | `751ff866f793ba1fc9181425748d88b7f9234c6e9983386fdaf2e664221340f2` |
| `three-r187/examples/jsm/loaders/STLLoader.js` | `a07441b8cd812faf8049741fe5e95373b19547e4038694753dfec26fe230a7eb` |
| `three-r187/examples/jsm/loaders/TGALoader.js` | `034c95f0a27380ec2ce14aa0a5eb2a937444fd90ccc95f6be58c4cf3c283a2b4` |
| `three-r187/examples/jsm/loaders/USDLoader.js` | `f19f955bd67c9d672f1e9f4f8fd8247f4d2530bc238a5c9362572771f80ae170` |
| `three-r187/examples/jsm/loaders/collada/ColladaComposer.js` | `eb262d262790a59d3e3b3c50abc56d565f6d97a34a3979151321da73ab9846a1` |
| `three-r187/examples/jsm/loaders/collada/ColladaParser.js` | `d9532ab17f1d9e2919deba8029d759d5dcaed2f21195ded9e29491f719b1a0c6` |
| `three-r187/examples/jsm/loaders/usd/USDAParser.js` | `3e5e8064b51b6ba46572dff547c167174bb18fcfa4530e3183239ec4f0a544ef` |
| `three-r187/examples/jsm/loaders/usd/USDCParser.js` | `636747f63b4e118d67f0b6336cb0986cee616e87951e368b1c14948018d5df8e` |
| `three-r187/examples/jsm/loaders/usd/USDComposer.js` | `0c8a742cd6f9d4152f7a0bdd1643d1b8f55e1a9feeb72c9c9ecd69222ff8865c` |
| `three-r187/examples/jsm/math/ColorSpaces.js` | `cc35c01c793cd17ccded7bc8142abffd3ce0d60dd6de8d5d216983bd05aee262` |
| `three-r187/examples/jsm/math/SimplexNoise.js` | `4b1455617135e6b477de76244de07547d95570643379b72f4758e50161b06072` |
| `three-r187/examples/jsm/postprocessing/BokehPass.js` | `3e1b0b0077a190fcea7f728c3929d1b33fb182bbac15549635e113193d868f45` |
| `three-r187/examples/jsm/postprocessing/EffectComposer.js` | `4e079a5886152d7e529a59aef644e968ab4d32c6a33ce016b36bf29b2eac26f7` |
| `three-r187/examples/jsm/postprocessing/GTAOPass.js` | `78f278563029f53a97c662bf9bcc5bf89b12b3e9ab2b80270dbb53c2d0a81162` |
| `three-r187/examples/jsm/postprocessing/MaskPass.js` | `7cd08eee9d5d6f5578beaddbdcbe9c384f6873810af27f22ab7db3ceeb127aa3` |
| `three-r187/examples/jsm/postprocessing/OutputPass.js` | `02e4a261af34de71338185e9e87f0cbe5cba9115608d984363e1269dec1d2272` |
| `three-r187/examples/jsm/postprocessing/Pass.js` | `444b409c235ead986893c472e720da1b779a56985c7d10b279c7944b52bd61c5` |
| `three-r187/examples/jsm/postprocessing/RenderPass.js` | `817f6c3cdcd0fd41515d112359ea0532568eefb5aabd3b33903957ebca1b8a6a` |
| `three-r187/examples/jsm/postprocessing/ShaderPass.js` | `e2500a5913b26bbf5148ceaae644c6edcff06a18b01494ee37bf856353d2ab9d` |
| `three-r187/examples/jsm/postprocessing/UnrealBloomPass.js` | `ba8f2fcadfa6588384c9473498f974d81d120f02f0e63a0e59c265202a006b5a` |
| `three-r187/examples/jsm/shaders/BokehShader.js` | `bd8525158e3574a803f2e2ce5d5e263349a80ee41bf789e71446b9caa256aa9a` |
| `three-r187/examples/jsm/shaders/CopyShader.js` | `a33057d5ac91c43304c186ac0e8816e62bb2ed471d3a00ff3018dfd5c0389718` |
| `three-r187/examples/jsm/shaders/GTAOShader.js` | `f7663d7726e884cee748d9b86ddc7416a99f81a181342cfbaa0845d993ea09cc` |
| `three-r187/examples/jsm/shaders/HorizontalBlurShader.js` | `a155715ca3bfe4fd1f9efc51f189fecd5c53160df47dd571a7d5936dc436ab0c` |
| `three-r187/examples/jsm/shaders/LuminosityHighPassShader.js` | `5044f780b6e6cf863947f64c36fe1587132f7fbe395ada863cd1e5f0388dcf1e` |
| `three-r187/examples/jsm/shaders/OutputShader.js` | `353479f77a8d7e2629d49ccac9fc2f5dbfdda5442e0adf867b00377a2fcb0cb2` |
| `three-r187/examples/jsm/shaders/PoissonDenoiseShader.js` | `b07ccfcdcd74f83cffd6d48834b18873545806421204a4d75143bd09756bc92d` |
| `three-r187/examples/jsm/shaders/VerticalBlurShader.js` | `67792abdf08ba2305fc2a2f45ca151f55b66a82f5aebbe45230246cdb72181d7` |
| `three-r187/examples/jsm/tsl/display/BloomNode.js` | `e7a39bf41581b5ada6463dfd2e571c6fff27648e459cc0d7fd13d64bbcf0f6ea` |
| `three-r187/examples/jsm/tsl/display/DepthOfFieldNode.js` | `4f01cf44b4dbaa4d66b391ffb82cc7f911bd3253f43a10f5277150b516e048c2` |
| `three-r187/examples/jsm/tsl/display/GaussianBlurNode.js` | `7da1d6c70f4af9f601d6a7714fbcc43330fb1d03c8ce73d15554c1d4657c7c7a` |
| `three-r187/examples/jsm/tsl/display/ImportanceSampledEnvironment.js` | `bdc3178097fef93fb5f55e46658e85b3762028964b0b617b10ba58b79cf841d9` |
| `three-r187/examples/jsm/tsl/display/SSAONode.js` | `fb4d8b406d4f22de5a5f1eab4f4f565a9bc8b26a49827d2e18aa5e61f25c9f59` |
| `three-r187/examples/jsm/tsl/display/SSGINode.js` | `3385643e022570e0b9998342952528ee2a39e8b36a5e0d0440b67f70a6c824d8` |
| `three-r187/examples/jsm/tsl/display/SSRNode.js` | `3f59131d1682a9f0738e7e84060d526286c43566df141239d11401e87a8d2480` |
| `three-r187/examples/jsm/tsl/display/TRAANode.js` | `c1e253f9953b90534b1604e4e8afd8a0a7f4865ecc29697068df050c2e1c25e2` |
| `three-r187/examples/jsm/tsl/display/boxBlur.js` | `fa6f4ce3c9b1205fa3cc8a9da7783e57405402b6aa62a4bd984a8b0ac5ded115` |
| `three-r187/examples/jsm/tsl/display/depthAwareBlur.js` | `63adcf205b903ca202a0a2c3b0ed4d230ddac1e761b580e76e23ab3ed18cf80e` |
| `three-r187/examples/jsm/tsl/utils/RNoise.js` | `a235650eba39528ff10f987c497552c65a3affc4633591f34aae24b4ae98a20b` |
| `three-r187/examples/jsm/tsl/utils/SpecularHelpers.js` | `55b5b399aa03e5b384dee384a57e8bcc17372a1c200ccf11634ac3317f9b5bed` |
| `three-r187/examples/jsm/tsl/utils/TAAUtils.js` | `f1a9b0530383c20bbeceda2c4276d6e676130ca9bea71c74a3373bf35a637bb7` |
| `three-r187/examples/jsm/utils/BufferGeometryUtils.js` | `7bda2a8ba836b2bcf67cb938d4b9e1bb5d1b1bc616817103ed858c0b58296ce7` |
| `three-r187/examples/jsm/utils/SkeletonUtils.js` | `b1632a703206c3d830de9fcbe515696770d04b71a15ee6b50afa6d2c3298c86f` |
| `three-r187/examples/jsm/utils/WorkerPool.js` | `5ac7095fd566bc9ae48376055fd66edf27cb9ebbf9e1269dc206bfd4933ae9eb` |
| `three-r187/examples/textures/equirectangular/ferndale_studio_04_1k.hdr` | `71e136500f8b0227ac287ebf00a68d83773ea4eb11d84f54ead1af4a73d5937a` |
| `three-r187/examples/textures/equirectangular/monochrome_studio_02_1k.hdr` | `c8e142f3dbeb5d3f3dc42921b61481269bf9c6f29f3e28330f284c478f3c7e6e` |
| `three-r187/examples/textures/equirectangular/moonless_golf_1k.hdr` | `4f597078024bd81429431e872d466d8808653ad62a8bc8c61d8052af7466c3aa` |
| `three-r187/examples/textures/equirectangular/pedestrian_overpass_1k.hdr` | `3d2c4068676cfead5dce9a12896cf1ebcac4e97914938e3c2987b70cad4e4c4a` |
| `three-r187/examples/textures/equirectangular/quarry_01_1k.hdr` | `a3101f0ae89ed847dbed88da3ffa3ddb17b5acf8063099b26ceae08f640eea9b` |
| `three-r187/examples/textures/equirectangular/venice_sunset_1k.hdr` | `0e72ed46b5316cb5fb67fc81ff85b024a09146fd89ef3811a8d2299647ada118` |
| `three-r187/generated/basis_worker.js` | `a28fb722d2673693c04edc96ca252ee4056e01836e851f2927c578a671ceec66` |
| `three-r187/generated/worker/FBXLoader.js` | `0c1b8ce4827b78dc83bf79e9a53283e6cefadd5524fe7322c55dc0cffff330c9` |
| `three-r187/generated/worker/NURBSCurve.js` | `2aecfff2fab7c62d0201314c70b673f19b85bdd7efcefe210da03f40794b6b72` |
| `three-r187/generated/worker/NURBSUtils.js` | `7cdc7e30fe65110f4ee9b1cb6453d4130effb399e8c80e5cd6f6accb127421e0` |
| `three-r187/generated/worker/OBJLoader.js` | `88433ff1741cb2983c35c736e6cba468c49dfabb8af2028980c3ab3c4bcf6753` |
| `three-r187/generated/worker/PLYLoader.js` | `00b00b6f1bf744cb01354a3d5f163ad732d6a57862817c96d63732cfb5e337b6` |
| `three-r187/generated/worker/STLLoader.js` | `af384017ad8ac98e60defdb3631ac96bb445e60f66da8b479fe295be8b74923a` |

Check them with `sha256sum` (run inside `vendor/`).

## Updating a library

1. Take the file from the library's official repository at a release tag.
2. Put it in a new versioned folder (for example `three-r129/`), so older Paradigm versions keep working.
3. Update the table and checksums above.
4. Test the new Paradigm version in a browser before releasing.
