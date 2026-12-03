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
| Inter | 4.0 (fonts, used from v6.00) | https://github.com/rsms/inter, release `v4.0` (Debian package `fonts-inter`) | SIL Open Font License 1.1 ([`inter-4/OFL.txt`](inter-4/OFL.txt)) |

Each file was taken from the tag above. The 13 files that v3.02 and earlier loaded from CDNs (`cdn.jsdelivr.net/npm/three@0.128.0` and `cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1`) were checked byte for byte against those CDN copies, and all are identical.

## three.js r187 (from v5.00)

`three-r187/` holds the 30 files v5.00 uses, unchanged from tag `r187` (commit `7e89746a687bb88271253698fa108b1dd59825d0`), plus one generated file:
- `build/three.module.js` and `build/three.core.js`. The repository publishes these unminified; GitHub Pages compresses them in transit.
- From `examples/jsm/`: OrbitControls, the GLTF, OBJ, MTL, FBX, STL, PLY, TGA, Draco and KTX2 loaders, and everything they import (BufferGeometryUtils, SkeletonUtils, WorkerPool, NURBS curves, ColorSpaces, fflate, ktx-parse, zstddec, the Meshopt decoder).
- The Draco decoders (`libs/draco/`, full and glTF-only, WebAssembly and JavaScript) and the Basis transcoder (`libs/basis/`).
- `generated/basis_worker.js`: the KTX2 transcoder worker, built by [`tools/make_basis_worker.mjs`](../tools/make_basis_worker.mjs) exactly as KTX2Loader builds it at runtime. It is a file instead of a `blob:` URL so the page's strict policy stays in force (the transcoder evaluates code, which a `blob:` worker would inherit the policy against). The upstream check rebuilds it from the official files and compares it byte for byte.
- `generated/worker/OBJLoader.js`, `STLLoader.js`, `PLYLoader.js` (from v6.03): the official r187 loaders with one line changed, the `import ... from 'three'` now pointing at `../../build/three.core.js`, because workers don't read import maps. Built by [`tools/make_worker_loader.py`](../tools/make_worker_loader.py); the upstream check rebuilds them from the official files and compares them byte for byte. Paradigm's background reader imports them, after the page has fetched each one against its pinned hash.

Only the files reachable from what Paradigm imports are included. `three-r128/` stays for v3.03 to v4.05.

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

  This anchor sits outside this repository, so changing a file here and its checksum below together still fails. The 4 `classic/` files are changed builds, so they're checked by reading, as described above. The check runs on every push, every pull request and weekly.
- **Live site compared with the repository.** [`tools/verify_live.py`](../tools/verify_live.py) downloads every file from GitHub Pages daily and after deployments, and compares it with `main`.

## Inter fonts (from v6.00)

`inter-4/` holds three fonts made from Inter 4.0: Regular and SemiBold for the interface, and Inter Display SemiBold for the wordmark and headings. Each is cut down to the characters Paradigm shows (Latin letters and accents, punctuation, arrows, °, ×, −, ✓) and saved as WOFF with `fontTools`:

```
python3 -m fontTools.subset Inter-Regular.otf --unicodes="U+0020-007E,U+00A0-00FF,U+2010-2027,U+2030-2044,U+20AC,U+2122,U+2190-2193,U+2212,U+2713" --layout-features="kern,tnum,calt,liga,case" --flavor=woff
```

The three files add up to 80 KB. They load from this folder, never from a font service, and the page shows the system font until they arrive.

## SHA-256 checksums

| File | SHA-256 |
|---|---|
| `inter-4/Inter-Regular.woff` | `26720e5b42f0ae8b8428fd4caeef9d19777b26392436bb034bcf4afe9add49c2` |
| `inter-4/Inter-SemiBold.woff` | `3377830ba06d14c9b3f6f1b654d6abe99466fb9c4b737c5a8a2a2a516fad8018` |
| `inter-4/InterDisplay-SemiBold.woff` | `d832644238224e0952aee4c71172e38d6a0ea1fc372e82348433ebaf8cad807c` |
| `jszip-3.10.1/jszip.min.js` | `acc7e41455a80765b5fd9c7ee1b8078a6d160bbbca455aeae854de65c947d59e` |
| `meshoptimizer-1.3/meshopt_simplifier.js` | `c3098ee4cb4fc242b84f064c88898e76e44bf58b0e1f693507f323c08cdbb5ed` |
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
| `three-r187/examples/jsm/controls/OrbitControls.js` | `e7fca2fe9e7670a828af9b28084669a5909445b7f36f1f26cee9bf8f2961c32c` |
| `three-r187/examples/jsm/curves/NURBSCurve.js` | `f5aaeff3ed9b659c3d9c599878ede3106d93665e3243e502a09375f2edaed7fa` |
| `three-r187/examples/jsm/curves/NURBSUtils.js` | `c6bd7c4137d585098923f189687898ea3e8762ea3ecbe255d749a56353894379` |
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
| `three-r187/examples/jsm/loaders/DRACOLoader.js` | `344684542690b7381d86970bbc428a87c89293730f9e9ec8be592b9e5b3263a9` |
| `three-r187/examples/jsm/loaders/FBXLoader.js` | `04daa9a7054f17838b78a114e7d400c05d08d72afa7b62f2fc1d508909a6df3c` |
| `three-r187/examples/jsm/loaders/GLTFLoader.js` | `532ac726e120039acbcd6cf54328c57acbf7b438176afaa6951257126d11bff1` |
| `three-r187/examples/jsm/loaders/KTX2Loader.js` | `468143c5e5e6a3103eb262963c80a19c0e1a6490df4b6cdf383420b59c450942` |
| `three-r187/examples/jsm/loaders/MTLLoader.js` | `19ea5563d215d4b2bb4ac2f8d84a6f2cb208d0ef560c7c4946e09ac6c29a919e` |
| `three-r187/examples/jsm/loaders/OBJLoader.js` | `355484026ac163fdeceececaa943b0473a2e169444015cd2209cc7d27b5b894d` |
| `three-r187/examples/jsm/loaders/PLYLoader.js` | `751ff866f793ba1fc9181425748d88b7f9234c6e9983386fdaf2e664221340f2` |
| `three-r187/examples/jsm/loaders/STLLoader.js` | `a07441b8cd812faf8049741fe5e95373b19547e4038694753dfec26fe230a7eb` |
| `three-r187/examples/jsm/loaders/TGALoader.js` | `034c95f0a27380ec2ce14aa0a5eb2a937444fd90ccc95f6be58c4cf3c283a2b4` |
| `three-r187/examples/jsm/math/ColorSpaces.js` | `cc35c01c793cd17ccded7bc8142abffd3ce0d60dd6de8d5d216983bd05aee262` |
| `three-r187/examples/jsm/utils/BufferGeometryUtils.js` | `7bda2a8ba836b2bcf67cb938d4b9e1bb5d1b1bc616817103ed858c0b58296ce7` |
| `three-r187/examples/jsm/utils/SkeletonUtils.js` | `b1632a703206c3d830de9fcbe515696770d04b71a15ee6b50afa6d2c3298c86f` |
| `three-r187/examples/jsm/utils/WorkerPool.js` | `5ac7095fd566bc9ae48376055fd66edf27cb9ebbf9e1269dc206bfd4933ae9eb` |
| `three-r187/generated/basis_worker.js` | `a28fb722d2673693c04edc96ca252ee4056e01836e851f2927c578a671ceec66` |
| `three-r187/generated/worker/OBJLoader.js` | `88433ff1741cb2983c35c736e6cba468c49dfabb8af2028980c3ab3c4bcf6753` |
| `three-r187/generated/worker/PLYLoader.js` | `00b00b6f1bf744cb01354a3d5f163ad732d6a57862817c96d63732cfb5e337b6` |
| `three-r187/generated/worker/STLLoader.js` | `af384017ad8ac98e60defdb3631ac96bb445e60f66da8b479fe295be8b74923a` |

Check them with `sha256sum` (run inside `vendor/`).

## Updating a library

1. Take the file from the library's official repository at a release tag.
2. Put it in a new versioned folder (for example `three-r129/`), so older Paradigm versions keep working.
3. Update the table and checksums above.
4. Test the new Paradigm version in a browser before releasing.
