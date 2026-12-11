# Security policy

## Reporting a vulnerability

Please **do not** open a public issue for security problems. Use GitHub's private reporting instead: go to the repository's **Security** tab, then **Report a vulnerability**. Include the Paradigm version (shown under the logo), your browser and device, the steps to reproduce, and an example file if one is involved.

## How Paradigm protects you

Paradigm runs entirely in your browser:
- Models and textures are opened from your device and never uploaded.
- There are no accounts, cookies or analytics.
- The library is stored only in your browser on your device (IndexedDB).

From **v3.03**:
- **No third-party code at runtime.** three.js and JSZip are served from this repository ([`vendor/`](vendor/README.md)), with recorded sources and checksums, not from public CDNs.
- **Content Security Policy.** Only Paradigm's own scripts can run, and the main script is allowed only by its exact SHA-256 hash. From v3.04, WebAssembly is allowed (`wasm-unsafe-eval`) for the compressed-model decoders; JavaScript `eval` stays blocked on the page. The Basis (KTX2) transcoder runs in a worker served from `vendor/`, which does not inherit the page's policy because its compiled code needs `new Function`. It only processes texture data and has no access to the page. Scripts from other sites and injected inline scripts are blocked. Network access is limited to Paradigm's own site and the files you open (`blob:`/`data:` URLs). Plugins (`object-src`), `<base>` changes and form submissions are disabled.
- **No HTML from your files.** File names, material names and model data are always inserted as plain text, so a crafted file cannot inject code into the page.

From **v4.04**:
- **No framing by other sites.** Paradigm refuses to run inside another website's frame and shows a link to open it directly. This stands in for `frame-ancestors`, which GitHub Pages can't send.
- **File size limit.** Files too large to open safely (800 MB on phones, 2 GB elsewhere) are refused with a message, and running out of memory while opening is explained instead of failing silently.
- **Library privacy.** In Settings, Privacy, you can stop saving opened models to the Library and clear the Library from this device.
- **Automatic checks.** [`tools/verify.py`](tools/verify.py) runs on every push and pull request (GitHub Actions). It checks every vendored library against its recorded SHA-256, every version's inline script against the hash in its policy, and every script loaded from another site against its integrity hash.

From **v4.05**:
- **Service worker (installable app only).** The app at `app/` registers a service worker that caches Paradigm's own page, libraries and icons so the app opens offline. It only handles requests to Paradigm's own site, never other sites, and never stores your models; the Library stays in IndexedDB as before. The numbered version folders do not register one.

- **Dependency integrity.** Every library and decoder file is pinned in the page with a Subresource Integrity hash, so a changed file is refused. The vendored files are compared with the official three.js and JSZip repositories at pinned commits on every change and weekly (`tools/verify_upstream.py`). The live site is compared with `main` daily and after deployments (`tools/verify_live.py`). See [vendor/README.md](vendor/README.md).

From **v5.00**:
- **three.js r187, pinned as modules.** three.js and its loaders load as ES modules through an import map. The import map lists an integrity hash for each of the 22 modules, and the import map itself is pinned by its SHA-256 in the Content Security Policy, so neither a module nor the map can change unnoticed. The 8 decoder files and JSZip are pinned as before: 31 files in all. If any fails its check, Paradigm stops with a message.
- **The KTX2 worker is generated reproducibly.** three.js builds the Basis transcoder worker at runtime as a `blob:` URL, which the page's policy (rightly) blocks. Paradigm serves the identical text as `vendor/three-r187/generated/basis_worker.js`, made by [`tools/make_basis_worker.mjs`](tools/make_basis_worker.mjs). The upstream check rebuilds it from the official r187 files and compares it byte for byte, so every r187 file, generated or not, is anchored outside this repository.
From **v6.03**:
- **A background reader, held to the same pins.** OBJ, STL and PLY files are read, and detail levels are built, in a worker, so a broken or hostile file can only stop the worker, not the page. The worker is started from a `blob:` URL (allowed by `worker-src`, inheriting the page's policy) and contains no string evaluation. It imports three.core.js, three loaders rebuilt for workers by [`tools/make_worker_loader.py`](tools/make_worker_loader.py) (checked byte for byte against the official r187 files on every push) and the meshoptimizer simplifier. Workers don't read import maps, so before the worker imports a file the page fetches it with its pinned SHA-384 hash, the same safeguard the KTX2 worker has: a changed file fails that check and Paradigm reads the model on the page instead.

From **v6.07 to v6.11** (the Studio):
- **Every new library file is vendored and pinned.** Shadows, post-processing and the HDR loader use unchanged three.js r187 files, pinned in the import map like the rest. Ray-traced stills (v6.11) use three-gpu-pathtracer 0.0.28 and three-mesh-bvh 0.9.18: all 127 of their modules are served from `vendor/` and pinned in the import map, and they're only loaded when you press Render a ray-traced still. The upstream check compares them with the official repositories at pinned commits, and rebuilds the 12 files three-mesh-bvh generates from templates (with [`tools/make_bvh_generated.py`](tools/make_bvh_generated.py)) and compares those byte for byte.
- **HDR images are checked before use.** The six environments are fetched from Paradigm's own site with their SHA-384 hash pinned in the page's script, so a changed image is refused, and only then handed to the HDR reader.
- **Exports only go where you send them (v6.14).** With "A folder you choose", the browser asks you to pick the folder and grant Paradigm permission to write there; Paradigm keeps that permission handle in this browser's storage (IndexedDB) and only ever creates new files in that one folder, never overwriting or reading others. The browser can ask again for permission at any time, and the folder can be changed or the choice switched back to Downloads in the export window.
- **WebGPU uses the same rules (v6.16).** The WebGPU renderer is two more unchanged three.js r187 files, vendored, checksummed, pinned in the import map and compared with upstream like the rest. It generates its shaders inside the page from three.js's own code; no shader or script comes from anywhere else.
- **Saved setups are plain settings.** They're stored in this browser (`localStorage`) and checked when read back: anything that isn't a complete, well-formed setup is ignored, and names are always shown as text.

From **v8.10**:
- **Checked before anything is unpacked.** Every GLB, glTF, FBX, 3MF and USDZ file, and every picture opened with a model, is inspected before a parser touches it. Paradigm refuses, with the reason:
  - wrong or cut-short headers
  - scenes whose geometry would unpack to more memory than the device can safely use (4 GB on computers, 1.5 GB on phones), including Draco, Meshopt and FBX "bombs" whose compressed data is tiny but declares gigabytes
  - textures larger than 32,768 pixels a side or 280 million pixels (16,384 and 140 million on phones), read from the picture's first bytes before it's decoded
  - more than 200,000 objects, objects nested more than 1,000 levels deep, or object trees that loop back on themselves
  - 3MF and USDZ archives whose files would unpack past the memory limit
- **Hostile files are tested on every push.** [`tools/hostile_test.py`](tools/hostile_test.py) makes 25 broken and hostile files (empty, noise, cut short, bombs, loops, oversized textures, lying STL and PLY counts, and names written as HTML) and opens each in the latest version in Chromium. The page must stay responsive, say what happened, raise no uncaught error, and never run code from the file. The files are generated during the test, so none is stored in the repository. [`tools/storage_test.py`](tools/storage_test.py) (v8.18) opens a model with the browser's storage full and then blocked: it must still open, say why it wasn't saved and raise no error.
- **A tighter content policy.** Inline styles are forbidden: the page's one style sheet is pinned by its SHA-256 hash like the scripts, and the markup's former `style` attributes became classes. `file:` is gone from the policy, since pages need a web server since v5.00. `tools/verify.py` checks every new page for both.
- **Requests audited.** Every request Paradigm makes goes to its own site (its libraries, decoders, environments and sample models) or reads the files you open (`blob:` and `data:`). Nothing about your models is sent anywhere. The content policy (`connect-src 'self' data: blob:`) blocks every other site; requests to Paradigm's own site are limited in the code (see v8.16 below).

From **v8.16**:
- **Missing linked files are never fetched.** A glTF opened without its `.bin` (or an OBJ without its textures) used to make the browser ask Paradigm's own site for those files by name, which the content policy allows, so the file names reached the server ([#188](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/188)). Now every file a model links to comes only from the files you opened; anything else fails on the device, and Paradigm says which files to open with it. The hostile-file test opens a glTF with a private file name and fails if that name reaches the site.

From **v8.13 to v8.15**:
- **Three more libraries, held to the same rules.** The KTX2 (Basis Universal 2.50) and Draco (1.5.9) encoders for compressed export, and OpenCascade (occt-import-js 0.0.23) for STEP, IGES and BREP files, are vendored unchanged, checksummed, pinned in the page and compared with their official repositories at pinned commits on every push and weekly. Each is fetched only when it's first needed. The Meshopt encoder comes from the same meshoptimizer release as the simplifier and is pinned in the import map.
- **Two workers, like the KTX2 transcoder's.** The KTX2 encoder and OpenCascade build functions at run time, which the page's policy forbids, so each runs in a worker served as a file from `vendor/` rather than a `blob:` URL. Each worker is the official library file, unchanged, with a short message handler after it, made by a script in `tools/` and rebuilt and compared byte for byte by the upstream check. The page fetches the worker and its WebAssembly against their pinned hashes before starting it and hands it the checked WebAssembly, so the worker loads nothing by itself. The CAD reader is closed after each file. The Draco encoder needs no such thing and runs on the page under its policy.
- **CAD files and VRM avatars are checked too.** STEP, IGES and BREP files must start as their format does before OpenCascade sees them; VRM avatars go through the same glTF checks as GLB files, and their details (names, licences, links) are shown as text, with only `http` and `https` addresses made into links. The hostile-file test gained seven files for these.
- **Exports checked in Blender (v8.13).** `tools/app_check.py` opens the exports in Blender and USD on every push. It's a correctness check rather than a security one, but it runs the Blender scene's setup script exactly as a user would, so a change that broke it would be caught.

- **Fewer hand-made files.** v4.05 depended on four hand-converted `classic/` files that could only be reviewed by reading. v5.00 uses none.

### What this protects against, and what it doesn't

- **Protected:** a library file swapped on its own, whether in the repository, in the deployment, or by anything between GitHub Pages and you. The browser refuses it, and the checks fail.
- **Protected:** a file and its checksum changed together in this repository. The upstream check compares with the official sources, which live outside it.
- **Made visible, not prevented:** someone with full write access to this repository changing a page, its pinned hashes and the checks all at once. Branch protection with required checks, and two-factor authentication on accounts with write access, are the defence there. The live-site check and the pull-request history make such a change visible.
- Import-map integrity is enforced by Chrome and Edge 127+, Safari 18+ and Firefox 138+; older browsers ignore it for the three.js modules (the decoder files are still checked).
- The KTX2 encoder and CAD reader workers (v8.14, v8.15), like the KTX2 transcoder's, are checked when Paradigm fetches them, then started by the browser with a second request (from the same place, or the app's cache) that isn't hash-checked itself. The WebAssembly they run is handed over by the page after its check.
- The service worker script (`app/sw.js`) can't carry an integrity hash, because browsers fetch it themselves. It only caches Paradigm's own files.

## Supported versions

Security fixes go into the latest version. Older versions in `versions/` are otherwise kept unchanged for reference, with one exception: in v4.04, **v1.01 to v3.02** received a security patch (#49). They still load three.js and JSZip from public CDNs, but now:
- each CDN script carries a Subresource Integrity hash (`sha384`) matching the copy verified byte for byte in `vendor/`, so a changed file is refused
- a Content Security Policy allows only those CDN paths and the page's own script (pinned by hash), and blocks injected scripts and inline event handlers

Their features are unchanged.

## Known limits

- A malformed model can still make the tab slow or crash it, because GLB, glTF, FBX and the other scene formats are parsed in the page (OBJ, STL and PLY are read in a worker). The checks from v8.10 catch the common ways to do this before parsing starts. A file cannot read your other data or reach other sites.
- GitHub Pages cannot send security headers, so the policy is set with a `<meta>` tag. Framing is blocked by a script check instead of `frame-ancestors`.
- The Library is stored unencrypted in your browser's storage. Anyone with access to your browser profile on that device can open it. Every version of Paradigm on this site shares the same Library.
