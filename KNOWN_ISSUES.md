# Known issues and limitations

Status as of v2.00. No confirmed bugs have been reported. Everything below is a limitation found by reading the code, or something not yet verified.

## Not yet verified
- v2.00 was syntax-checked but has not been run in a browser or on devices by its author. Check the library, batch export, red night theme, color-vision correction and animation frame rate first.
- Not yet tested on real iPhone and Android devices.
- Not yet tested with a wide range of real-world FBX, GLB and UDIM texture sets.

## Limitations
- Library: stores the model file only (not separately added texture images), up to 200 MB per model, and is limited by the browser's storage quota. Sample cards have no preview image.
- Batch export needs the claude.ai download feature; elsewhere use the single image export.
- Frame rate sets animation sampling up to 240 fps, but a screen shows at most its own refresh rate.
- Red night and color-vision correction change the on-screen view only. Exported images are unaffected.
- Draco and KTX2 compressed glTF files are not supported (those loaders are not included).
- Multi-file `.gltf` models that reference external `.bin` or texture files are not supported. Use `.glb` or a self-contained `.gltf`.
- FBX: external texture files are not read. Embedded textures may not display in every hosting environment (unverified).
- Textures: PNG, JPG and WebP only. Each UDIM tile is capped at 2048 px and by the device's maximum texture size.
- Roughness and metalness maps have no effect on materials that don't support them (for example the Phong materials FBX files usually use).
- Vertices and edges are not drawn on rigged (skinned) meshes.
- Edge counts are estimated (shown with `~`) above about 600,000 triangles.
- Vertex dots keep a fixed pixel size, so they look smaller in 4K exports.
- Image export is scaled down when it exceeds the device's graphics limits (about 16.7 megapixels).
- "Save image" works as a direct download only on claude.ai. Elsewhere it shows the full image to press and hold or right-click.
- Uses three.js r128 from the jsDelivr CDN, so an internet connection is required.
