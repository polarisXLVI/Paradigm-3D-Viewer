# Benchmarks

Real-device results, kept so each version can be compared with the last. Newest first.

## How to run a benchmark

1. Open Paradigm and turn on **Performance stats**: in Settings, or press **P** on a keyboard.
2. Open the menu next to **Open** and grow a tree: **Light** (0.5M triangles), **Dense** (5M) or **Extreme** (20M). The tree is grown from a fixed seed, so it is identical on every device and in every version.
3. Leave the camera where it starts, wait a few seconds, and note the stats. Repeat with Vertices and Edges turned on.
4. Keep the browser in the foreground. Browsers slow down background tabs and apps, which makes the numbers wrong.

A frame rate of 60 (or 120 on fast screens) usually means the screen's refresh rate is the limit, not the device. From v4.03, the **GPU time** row shows how long the graphics card itself takes per frame, where the browser allows it, and **GPU limit** estimates how fast it could go.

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

- The same devices on v4.03, with Vertices and Edges on (sampled overlays) and with GPU time.
- Light and Dense trees on the iPhone.
- An Android phone, an iPad and a foldable.
