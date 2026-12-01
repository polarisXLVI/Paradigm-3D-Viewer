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

Each file was taken from the tag above and checked byte for byte against the CDN copy that v3.02 and earlier load (`cdn.jsdelivr.net/npm/three@0.128.0` and `cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1`). All 13 files are identical.

## SHA-256 checksums

| File | SHA-256 |
|---|---|
| `jszip-3.10.1/jszip.min.js` | `acc7e41455a80765b5fd9c7ee1b8078a6d160bbbca455aeae854de65c947d59e` |
| `three-r128/build/three.min.js` | `9274bbcec8d96168626c732b5d31c775aa8cfb7eaa0599bec0c175908a2c1ce2` |
| `three-r128/examples/js/controls/OrbitControls.js` | `02bb4ade710f3e607329e37a21f098bc3ac70eb6e33daf8a65e79f4db785e7b2` |
| `three-r128/examples/js/curves/NURBSCurve.js` | `6bea9d35591160847730a5c799716b87f49ba012ebd9dc5d355bc7c7fe1abeb3` |
| `three-r128/examples/js/curves/NURBSUtils.js` | `775f543054208238176c9471c67015b68e24c45c2e60de9d2c59e3eadb5c47ee` |
| `three-r128/examples/js/libs/fflate.min.js` | `798b397d482f2ff743452362e880f1be4b683c43d7b2db3e8751f7412e7d5f4b` |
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
