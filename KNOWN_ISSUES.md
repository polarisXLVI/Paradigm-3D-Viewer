# Known issues and limitations

Status as of v3.04. Limitations are listed here. Bugs and their fixes are logged in [BUGS.md](BUGS.md). Everything below is a limitation found by reading the code, or something not yet verified.

## Not yet verified
- v2.00 has been tried by the maintainer. Wider testing on more iPhone and Android devices is still welcome.
- Tested on a real iPhone in Safari (v3.03): loads, renders and survives app switching and locking. Not yet tested on Android devices.
- Not yet tested with a wide range of real-world FBX, GLB and UDIM texture sets.

## Limitations
- Library: stores the model and the files dropped with it, but not images added later with "Add textures". Limit 200 MB per model in total, and is limited by the browser's storage quota. Sample cards have no preview image.
- Batch export needs the claude.ai download feature; elsewhere use the single image export.
- Frame rate sets animation sampling up to 240 fps, but a screen shows at most its own refresh rate.
- Red night and color-vision correction change the on-screen view only. Exported images are unaffected.
- Compressed models (Draco, KTX2) only open when Paradigm is opened from a web address such as the GitHub Pages site. Opened straight from a file on disk, browsers block the decoders; Paradigm says so. Meshopt-only models are not affected.
- Meshopt and KTX2 need WebAssembly. Draco falls back to JavaScript where WebAssembly is blocked.
- KTX2 only supports 2D textures, as in three.js r128: no cube maps or texture arrays.
- Large KTX2 models take longer to open on devices without GPU texture compression support, because textures are converted on the device.
- Linked textures are found by file name only. Two different textures with the same file name in different folders cannot both be used.
- FBX embedded textures may not display in every hosting environment (unverified).
- "Match by name" needs the image file name to contain the material name (at least 3 letters). Otherwise the image goes to all materials; pick the material in "Apply to" instead.
- Textures: PNG, JPG and WebP only. Each UDIM tile is capped at 2048 px and by the device's maximum texture size.
- Specular maps only affect non-PBR (Phong) materials. On PBR materials, use Roughness or Glossiness instead. Once roughness, metalness or ORM maps upgrade a material to PBR, its specular map is no longer used.
- Displacement moves the mesh's vertices, so it needs a densely subdivided mesh to show detail. On low-poly meshes, use Height as Bump.
- Normal, emission and roughness channels have no effect on unlit (Basic) materials.
- Glossiness is converted to roughness by inverting it. If both a roughness map and a gloss map are given for the same material, the one added last is used.
- Vertices and edges are not drawn on rigged (skinned) meshes. The material highlighter does work on them.
- Phones and tablets have no hover. Tap a material in the list, or choose it in "Apply to", to flash its parts instead.
- Edge counts are estimated (shown with `~`) above about 600,000 triangles.
- Vertex dots keep a fixed pixel size, so they look smaller in 4K exports.
- Image export is scaled down when it exceeds the device's graphics limits (about 16.7 megapixels).
- "Save image" works as a direct download only on claude.ai. Elsewhere it shows the full image to press and hold or right-click.
- From v3.03, libraries are served from the repository, so no internet connection is needed once the page is open. v3.02 and earlier still load three.js from the jsDelivr CDN.

## Fixed in v2.01
- [#22](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/22) "Clear" in the Textures panel broke the 3D view in v1.01 to v2.00. Older version folders are kept unchanged.
- [#21](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/21) Models with several texture files can now be fully textured.
