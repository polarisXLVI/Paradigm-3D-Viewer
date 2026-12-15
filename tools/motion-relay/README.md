# Motion relay

From v9.12, **Animate from a video** reads a person's movement in the browser and keeps it on the device. With
**Share what's learned** on (the default), the movement alone is also queued to be shared: 33 body points a frame, how
far the feet leave the ground, and the frame rate. No picture, no file name and nothing about the device.

A static site can't hold a GitHub token safely, so the motions go through this small relay, which holds the token and
files each motion in a GitHub repository as `motions/YYYY-MM/<id>.json`. Until the relay is running, motions wait in
the queue on each device and are sent once it is.

From v9.13 the relay runs at `https://paradigm-motions.cycaphelia.workers.dev` and sharing is on ([#261](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/261)) It files motions in the private repository `polarisXLVI/Motion-relay`. Checked end to end from the live site on 15 December 2026: a test motion sent from the app was filed as `motions/2026-12/mtestmxo9y3xd.json`.

From v9.16, `.github/workflows/learn.yml` in Paradigm's repository reads the motions every Monday and teaches them to the ready-made animations (`tools/learn.py`), opening a pull request with the next version. It needs the repository secret `MOTIONS_TOKEN`: a fine-grained token with read-only Contents access to the motions repository.

## Setting it up (once)

1. Create a repository for the motions, for example `polarisXLVI/Paradigm-Motions` (private or public).
2. Create a fine-grained GitHub token with access to that repository only and the permission **Contents: read and
   write**.
3. Create a Cloudflare Worker (the free plan is plenty) from `worker.js`, and add the variables `REPO` (the repository)
   and `ORIGIN` (`https://polarisxlvi.github.io`) and the secret `GITHUB_TOKEN` (the token).
4. Tell Claude the Worker's address (for example `https://paradigm-motions.<you>.workers.dev`). The next version
   then sets it as the share address and allows it in the page's security policy (`connect-src`), and the queued
   motions start arriving.

The relay accepts only POSTs from the Paradigm site, only well-formed motions (checked field by field, at most 600 KB
and 601 frames) and files only the fields Paradigm sends.
