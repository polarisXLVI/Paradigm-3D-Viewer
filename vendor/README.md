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
| JSZip | 3.10.1 | https://github.com/Stuk/jszip, tag `v3.10.1` | MIT or GPLv3, used under MIT ([`jszip-3.10.1/LICENSE.markdown`](jszip-3.10.1/LICENSE.markdown)) |

Each file was taken from the tag above. The 13 files that v3.02 and earlier loaded from CDNs (`cdn.jsdelivr.net/npm/three@0.128.0` and `cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1`) were checked byte for byte against those CDN copies, and all are identical.

## Decoders for compressed models (added in v3.04)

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
- **Checked against the official sources.** [`tools/verify_upstream.py`](../tools/verify_upstream.py) downloads the official files with git and compares them byte for byte, from:
  - three.js, tag `r128`, commit `d4aa9e00ea29808534a3e082f602c544e5f2419c`
  - JSZip, tag `v3.10.1`, commit `0f2f1e4d0509514417db83fe5b86bde90e0ffe8d`

  This anchor sits outside this repository, so changing a file here and its checksum below together still fails. The 4 `classic/` files are changed builds, so they're checked by reading, as described above. The check runs on every push, every pull request and weekly.
- **Live site compared with the repository.** [`tools/verify_live.py`](../tools/verify_live.py) downloads every file from GitHub Pages daily and after deployments, and compares it with `main`.

## SHA-256 checksums

| File | SHA-256 |
|---|---|
| `jszip-3.10.1/jszip.min.js` | `acc7e41455a80765b5fd9c7ee1b8078a6d160bbbca455aeae854de65c947d59e` |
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

Check them with `sha256sum` (run inside `vendor/`).

## Updating a library

1. Take the file from the library's official repository at a release tag.
2. Put it in a new versioned folder (for example `three-r129/`), so older Paradigm versions keep working.
3. Update the table and checksums above.
4. Test the new Paradigm version in a browser before releasing.
