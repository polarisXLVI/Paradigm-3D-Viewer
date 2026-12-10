# Benchmarks

Real-device results, kept so each version can be compared with the last. Newest first.

## How to run a benchmark

1. Open Paradigm and turn on **Performance stats**: in Settings, or press **P** on a keyboard.
2. Open the menu next to **Open** and grow a tree: **Light** (0.5M triangles), **Dense** (5M) or **Extreme** (20M). The tree is grown from a fixed seed, so it is identical on every device and in every version.
3. Leave the camera where it starts, wait a few seconds, and note the stats. Repeat with Vertices and Edges turned on.
4. Keep the browser in the foreground. Browsers slow down background tabs and apps, which makes the numbers wrong.

A frame rate of 60 (or 120 on fast screens) usually means the screen's refresh rate is the limit, not the device. From v4.03, the **GPU time** row shows how long the graphics card itself takes per frame, where the browser allows it, and **GPU limit** estimates how fast it could go.

## v8.14: compressed export

Mosasaurus sample (67,434 triangles, three 2048 × 2048 textures, one animation), exported as GLB from the build machine (headless Chrome, software renderer), then reopened in Paradigm. Graphics memory is from Performance stats.

| Export | File | Textures on the graphics card | Time to export |
|---|---|---|---|
| No compression | 7.3 MB | 67.0 MB | 7 s |
| Meshopt geometry | 5.1 MB | 67.0 MB | 7 s |
| Draco geometry | 4.3 MB | 67.0 MB | 7 s |
| KTX2 ETC1S textures | 6.4 MB | 16.8 MB | 32 s |
| KTX2 UASTC textures | 19.2 MB | 16.8 MB | 92 s |
| KTX2 ETC1S and Meshopt | 4.3 MB | 16.8 MB | 32 s |

What this showed:
- KTX2 cuts texture memory to a quarter whichever mode is used; ETC1S also makes the file smaller than the JPEGs it replaces (2.9 MB of textures became 2.1 MB), UASTC larger (14.8 MB).
- Meshopt halves the geometry and animation data (4.2 MB to 2.0 MB) and is lossless; Draco shrinks the geometry it compresses eightfold (3.4 MB to 427 KB), with rounding.
- In the software renderer, frames with KTX2 textures took about 2 s instead of 0.13 s, because a software renderer unpacks compressed textures on every read. Graphics cards read them directly, which is the point of the format; this still needs measuring on the laptop and the iPhone.

## v6.25: overlapping meshes regrouped by place

Headless Chrome on the build machine (software rendering, WebGL), 900 × 600. Triangles drawn per frame.

| Tree | View | v6.24 | v6.25 |
|---|---|---|---|
| Dense (5M) | from inside the crown | 4,408,040 | 2,275,169 |
| Dense (5M) | close-up at the crown's edge | 1,249,967 (nearest leaves simplified into blobs) | 1,680,806 (nearest leaves in full) |
| Dense (5M) | whole tree | 305,594 | 499,173 |
| Extreme (20M) | middle distance | 4,934,068 | 3,793,082 |
| Extreme (20M) | from inside the crown | 4,934,068 | 4,691,989 |

Regrouping the Extreme tree's 275 leaf meshes into 317 parts runs before it's shown; building the detail levels afterwards took 57 s (67 s in v6.24). Needs measuring on the iPhone, where the Extreme tree close-up ran at 22 fps.

## v6.24: detail levels kept in the Library (stage 3)

Headless Chrome on the build machine (software rendering), Fallen curved tree sample (2,673,000 triangles, 35 dense meshes), opened as a file so it goes into the Library.

| | First open (built) | Reopened from the Library |
|---|---|---|
| Making the detail levels | 12.1 s of simplifying, after the model appears | 18 ms to read them back (5.2 MB, 104 triangle lists) |
| Fingerprinting the 55 MB file (SHA-256) | 77 ms | 77 ms |
| Levels and clusters | 35 meshes | identical (checked list by list) |

On a reopen the read waits for the page to finish showing the model, so the levels arrive with the model rather than 12 seconds later. Needs measuring on a phone, where building takes longest.

## v5.12: detail clusters (stage 2)

Test meshes built in the page, headless Chrome with a software renderer, 900 × 581 canvas. Triangles drawn in one frame:

| Scene and view | Levels only (v5.11) | Levels and clusters (v5.12) |
|---|---|---|
| Terrain (1,036,800 triangles, rough surface) and sphere (502,600), low view over the terrain | 1,044,652 | 570,768 (1.8× fewer) |
| Same, from near the ground | 1,044,652 (1,539,400 with levels off) | 512,074 (2.0× fewer; 3.0× fewer than levels off) |
| Same, close to the sphere | 1,044,652 | 250,837 (4.2× fewer) |
| Light tree merged into one mesh (456,240 leaf triangles plus bark), from inside the crown | 500,004 | 197,148 (2.5× fewer) |
| Light tree as shipped (chunks under 128,000 triangles), any view | unchanged | unchanged |

Draw calls rise only a little: 3 to 16–22 for the terrain views, 3 to 10 inside the merged tree.

Building the clusters took about 1.9 s for the 1.5-million-triangle terrain scene (192 clusters) in headless Chrome. They are built in the background after the whole-mesh levels. Real devices are still to be measured.

## v5.11: automatic detail levels (stage 1)

Light tree (500,004 triangles), default camera, headless Chrome with a software renderer, 900 × 581 canvas.

| | Detail levels off | Detail levels on |
|---|---|---|
| Triangles drawn | 500,004 | 116,776 (4.3× fewer) |
| GPU time per frame | 1,099 ms | 413 ms (2.6× less) |
| Draw calls | 9 | 9 |
| Time to build the levels | | 5.9 s (in the background) |

Dense tree (5,000,000 triangles) on the maintainer's laptop (NVIDIA T1200), live site, default camera, in the Claude app's browser pane (capped at 30 fps there, so frame rates aren't comparable):

| | Detail levels off | Detail levels on |
|---|---|---|
| Triangles drawn | 5,000,000 | 1,222,274 (4.1× fewer) |
| Time to build the levels | | 1.9 s for 69 meshes (in the background) |

iPhone 17 Pro Max, installed app, reported by the maintainer on 2 December 2026 (screenshots):

| | Detail levels off | Detail levels on |
|---|---|---|
| Dense tree (5M), landscape, default camera | 51 fps, 19.5 ms, 5.0M triangles drawn | **60 fps** (screen cap), 16.7 ms, 1.2M triangles drawn |
| Extreme tree (20M), portrait, default camera | 26 fps (v4.02) | **49 fps**, 20.2 ms, 1.2M triangles drawn |
| Extreme tree (20M), landscape, close-up | 22 fps, 44.8 ms, 20.0M triangles drawn | |

The Extreme tree went from 26 to 49 fps on the iPhone at the default view, drawing 1.2 million of its 20 million triangles. In close-ups the tree's chunks (each spread through the whole crown) stay at full detail; stage 2 (clusters) addresses that.

## v5.00: three.js r187 compared with r128 (v4.05)

Headless Chrome with a software renderer (no graphics card), 1000 × 661 canvas, default camera. These show relative cost only; real graphics cards are many times faster.

| Test | v4.05 (r128) | v5.00 (r187) |
|---|---|---|
| Light tree: GPU time per frame | 944 ms | 1,073 ms (+14%) |
| Dense tree: GPU time per frame | 4,551 ms | 5,386 ms (+18%) |
| Light tree: CPU time to issue a frame | 0.40 ms | 0.30 ms |
| Dense tree: CPU time to issue a frame | 1.00 ms | 1.10 ms |
| Draw calls (Light / Dense) | 9 / 70 | 9 / 70 |
| coffeemat.glb (Meshopt + KTX2, 4.8 MB): open to ready | 21.5 s | 21.7 s |
| LittlestTokyo.glb (Draco, 4 MB): open to ready | 5.8 s | 4.9 s |
| Draw calls in 5 s idle | 10 | 10 |

### What these showed
- **CPU cost is the same.** Issuing a frame takes the same time, so phones won't feel slower to orbit from JavaScript work.
- **Per-pixel shading costs a little more.** r187's lighting model (multiple scattering, a lookup texture) is more detailed, and a software renderer pays for every pixel. On real graphics cards this is usually far smaller; please measure on the laptop and the iPhone with the steps above.
- **Opening models is unchanged**, and Draco models open slightly faster.

## v4.05: drawing on demand

Torus knot, 900 × 600 view, headless Chrome with a software renderer, nothing moving for 5 seconds. Counted with the browser's own draw calls.

| Version | Draw calls in 5 s idle | Frames |
|---|---|---|
| v4.04 | 266 | about 133 (every screen refresh) |
| v4.05 | 10 | 5 (one per second) |

When you drag, rotate, animate or hover a material, v4.05 draws every frame as before (32 draw calls in 0.6 s while dragging; 110 in 2 s with auto-rotate on).

## v4.02: Extreme tree (20,000,004 triangles)

Default camera. Reported by the maintainer on 2 December 2026.

| View | iPhone 17 Pro Max (Chrome) | Laptop, NVIDIA T1200 4 GB |
|---|---|---|
| Solid | 26 fps (38.2 ms) | 60 fps (16.7 ms, refresh-rate cap) |
| Solid + Edges | 10 fps (105 ms) | 22 fps (45.5 ms) |
| Solid + Vertices | 6 fps (156 ms) | 11 fps (87.3 ms) |
| Solid + Vertices + Edges | 5 fps (221 ms) | 8 fps (118.5 ms) |
| Estimated graphics memory | 543 MB | 548 MB |
| Draw calls (Solid) | | 277 |
| CPU time to issue a frame | | 1.4 ms |
| Canvas | | 1920 × 892 |

Laptop: Intel Core i7-11850H, 32 GB RAM, NVIDIA T1200 Laptop GPU (4 GB).

### What these showed

- **Drawing the model itself is not the problem on a laptop-class graphics card.** 20 million triangles ran at the 60 fps cap with no stutter: the worst frame matched the average.
- **The iPhone is where detail levels would help.** Most of the 20 million triangles are smaller than a pixel on a phone screen, and the iPhone reached 26 fps.
- **The Vertices and Edges overlays were the bottleneck** on both devices, and unreadable at this density. v4.03 fixes this with sampled overlays ([#47](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/47)).
- **The memory estimate held:** 543 to 548 MB, as predicted from the geometry (523 MB) plus the screen.

## Still to measure

- v5.12 detail clusters on the laptop and the iPhone, with a single-mesh foliage export (for example a Nanite tree exported from Unreal Engine) and a photogrammetry scan, close-up and far away.
- v5.00 (three.js r187) on the laptop and the iPhone, Light, Dense and Extreme trees, to compare with v4.02.

- The same devices on v4.03, with Vertices and Edges on (sampled overlays) and with GPU time.
- Light and Dense trees on the iPhone.
- An Android phone, an iPad and a foldable.
