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

## Supported versions

Security fixes go into the latest version. Older versions in `versions/` are kept unchanged for reference. Versions before v3.03 load libraries from public CDNs and have no Content Security Policy.

## Known limits

- A malformed or extremely large model can still make the tab slow or crash it, because files are parsed in the page. It cannot read your other data or reach other sites.
- GitHub Pages cannot send security headers, so the policy is set with a `<meta>` tag. This covers everything above except `frame-ancestors` (blocking the page from being embedded in other sites).
