# Known issues and limitations

Status as of v7.01. Limitations are listed here. Bugs and their fixes are logged in [BUGS.md](BUGS.md). Everything below is a limitation found by reading the code, or something not yet verified.

## Not yet verified
- The v4.00 layouts were tested in Chrome with emulated phone, foldable and tablet screens, not yet on real devices. The maintainer has checked Android and iPhone (Safari and Chrome) with v4.01. Foldables and iPad are still to be tried on real devices.
- v2.00 has been tried by the maintainer. Wider testing on more iPhone and Android devices is still welcome.
- Tested on a real iPhone in Safari (v3.03): loads, renders and survives app switching and locking. Not yet tested on Android devices.
- Not yet tested with a wide range of real-world FBX, GLB and UDIM texture sets.

## Limitations
- Studio (v6.00): lighting and look set in the Studio stay on when you go back to View, until you choose Back to standard. The Present frame and guides show only in the Studio.
- Studio effects (v6.08): ambient occlusion and depth of field are the heaviest effects. On phones and laptops without a separate graphics card they can slow the view down, so they're best turned on for shots. Depth of field focuses on the point the camera orbits around.
- HDR environments (v6.09): each is downloaded the first time you choose it (about 1.5 MB), so it needs a connection then; the installed app keeps the ones you've used. They're 1K images, sharp enough for lighting and a blurred background, not for a crisp backdrop.
- Saved setups (v6.10) stay in this browser on this device. A per-model setup matches models by file name and size, so two different files with the same name and size share it.
- Ray-traced stills (v6.11) render at the size of the screen, not the export sizes, and are always opaque (no transparent background). They use the Studio's lights and environment; the soft ambient light is approximated, effects aren't applied, and the shadow-only ground becomes a real floor in the background colour; with an environment shown as the background there is no floor, so the model casts no shadow on the ground. They freeze an animated model in its current pose. A very dense model takes a few seconds to prepare and needs extra memory. On phones they can be slow.
- Exports on phones (v6.13) are limited to 3.7 megapixels with effects on and 8.9 without, so a portrait 4K image with effects comes out smaller; the export window says when.
- Save to (v6.14): a web page can't open a folder in Finder, Explorer or Files, so after saving, Open shows the file instead. Ask where each time and A folder you choose need Chrome or Edge on a computer; on iPhone and Android use Share or Save to Files. A chosen folder may ask for permission again after the browser restarts.
- WebGPU (the default from v6.23): the effects on WebGPU (v6.18) use three.js's WebGPU versions, so they look a little different from WebGL: ambient occlusion is SSAO instead of GTAO, and bloom is softer on bright highlights. On very dense animated models (over 500,000 triangles), the sampled edges don't follow the animation on WebGPU. Its speed hasn't been measured on real devices yet (Paradigm's tests use a software graphics card), so it may be slower than WebGL on some. UDIM tiles on WebGPU (v6.23) are placed by scaling the texture coordinates, without the tiny inset WebGL uses at tile edges, so a faint seam can show where two tiles meet. Starting on WebGPU loads three.js's WebGPU build too (about 2.4 MB more the first time; the installed app keeps it).
- Ray-traced stills on WebGPU (v6.21) use a newer path tracer than WebGL (three-gpu-pathtracer's WebGPU one), so the same scene can come out slightly different between the engines. Before the first sample it builds the scene and compiles its shaders, which can take several seconds on a big model. It has been tested in a software renderer, not yet on real graphics cards or phones.
- Live global illumination and reflections (v6.19) need WebGPU, and only use what's on screen: light from something behind the model or off the edge of the view doesn't reach it. They settle over a moment after you move, so fast turns can show a little smearing, and they're the most demanding effects in Paradigm.
- Background reading (v6.03): OBJ, STL and PLY are read in a background worker. FBX and glTF are still read on the page, and sending a model to the graphics card still pauses the view briefly.
- Detail levels in the Library (v6.24) are only kept for models in the Library, not for samples. They're saved a few seconds after a dense model opens, once they're built, so closing the page straight away skips saving them; the next open builds them again. If the browser refuses to store them (storage full), Paradigm builds them each time, as before.
- Density heat map (v7.01): it always draws objects at full detail (detail levels don't apply while it's on), so very large models can be slower to turn while it's showing. Density is measured per vertex, from the triangles around it, so it blends smoothly across an object rather than showing each triangle on its own. Animated models are coloured at rest.
- Inspector (v7.00): objects over 6 million triangles skip the edge checks (open, non-manifold and flipped), which would need too much memory; the other checks still run. Highlights show at most 200,000 places per check and object. On animated models, highlights sit where the model is at rest. Models made of separate cards, like tree leaves, are correctly reported as not watertight, with many open edges. The model name in the top bar has less room on narrow desktop windows now that there are three workspace buttons.
- Regrouped parts (v6.25): overlapping meshes that share a material are rebuilt into compact parts named after the first one ("Leaves 1 · part 3"), so the original mesh names and the number of meshes aren't kept for those meshes. Regrouping a very large model adds a few seconds to opening it (about 9 seconds including growing the 20M-triangle Extreme tree on the build machine).
- Library entries saved by v6.05 or earlier keep their old name-and-size key until the model is opened again (v6.06).
- From v5.00, Paradigm can't be opened straight from a file on disk (`file://`), because browsers block ES modules there; it says so and links to the website. Use the installed app offline, or serve the folder locally (for example `python3 -m http.server`). v4.05 and earlier still open from disk, where their libraries load without integrity checks.
- Import-map integrity is enforced by Chrome and Edge 127+, Safari 18+ and Firefox 138+. Older browsers still run v5.00 but don't check the three.js modules' hashes; the decoder files are checked everywhere.
- The KTX2 worker file is checked when Paradigm fetches it, then started by the browser with a second request from the same place (or the app's cache), which isn't hash-checked itself. The same applied in v4.05.
- Versions v3.03 to v4.04 load the same vendored files without integrity hashes in the page. The upstream and live-site checks still cover the files themselves.
- In software rendering (no graphics card), r187's more detailed lighting model takes about 15% longer per frame than r128. Not yet measured on real graphics cards.
- Installing: only the app at `app/` can be installed, not the numbered version folders. Firefox on desktop can't install web apps. On iPhone and iPad installing is manual (Share, then Add to Home Screen), because Apple offers no install button to websites.
- Offline: the compressed-model decoders (Draco, Meshopt, KTX2) are only available offline after they've been used once while online.
- Drawing on demand: if something changes in the view without any input or texture load, it can take up to a second to appear. Turning on Performance stats keeps the view drawing every frame.
- File size: files over 800 MB (phones) or 2 GB (elsewhere) are refused. A smaller file can still use more memory than the device has once it is decompressed. Paradigm then explains the error, but the tab may need reloading.
- Sampled overlays: on models with more than 500,000 vertices or faces, Vertices and Edges show a sample, not every one. Turn on Show all to see them all, which can be slow. The sample is sized to the view on screen, so image exports at a higher resolution show the same number of points and lines, spread more thinly.
- GPU time needs the browser's GPU timer. It is offered by Chrome and Edge on most desktops, but not by Safari or most phone browsers; there the stats say "not available".
- Tree sample: Extreme (20 million triangles) needs close to 1 GB of memory in total and can run out on phones. Timings so far are from a software renderer (no graphics card), where drawing Dense takes several seconds per frame; real graphics cards are far faster but not yet measured.
- Installed on iPhone in portrait, iOS can leave a dark band below the app (about the height of the status bar), which the page can't draw into. It is iOS's area, not part of Paradigm's page.
- Display-mode shaders are prepared in the background for the first 48 materials of a model; very large multi-material models may still pause briefly the first time X-ray or Normals is chosen.
- Detail clusters (v5.12) are built only for meshes of 128,000 triangles or more. Models made of many smaller meshes, like the built-in tree (chunks of about 71,000 triangles, each spread through the whole crown), still switch each mesh as a whole, so their close-ups keep full detail. Regrouping small meshes into clusters is the next step (#57 stage 3). Meshes without an index (every triangle with its own three vertices) get whole-mesh levels but no clusters.
- Building detail levels and clusters takes time on very dense models (several seconds for the Light tree on a laptop; longer for Extreme on a phone). The model shows at full detail until they're ready, and clusters are built after the levels.
- With flat shading, a simplified version can show its larger facets slightly (visible on very smooth flat-shaded surfaces up close). The shape stays within about 1.5 screen points of the original.
- iPhone cut-out side: iPhones report the same safe area on both sides in landscape, so Paradigm uses the rotation to find the camera cut-out. If the browser doesn't say which way the phone is turned, the rail stays on the left with room on both sides, as in v5.01.
- Layouts are chosen from the screen's size, shape and touch input. A touchscreen laptop used with a mouse gets the desktop layout. A desktop browser window made very small (under 500 px on its short side) gets the phone layout.
- A foldable counts as unfolded when its screen is close to square (width-to-height between 3:4 and 4:3). Unusual screen shapes may get the tablet layout instead.
- Library: can be turned off, and cleared, in Settings, Privacy. Stores the model and the files dropped with it, but not images added later with "Add textures". Limit 200 MB per model in total, and is limited by the browser's storage quota. Sample cards have no preview image.
- Frame rate sets animation sampling up to 240 fps, but a screen shows at most its own refresh rate.
- Red night and color-vision correction change the on-screen view only. Exported images are unaffected.
- v4.05 and earlier: compressed models (Draco, KTX2) only open when Paradigm is opened from a web address. Opened straight from a file on disk, browsers block the decoders.
- glTF models that require `KHR_materials_pbrSpecularGlossiness` are refused from v5.00 (three.js dropped the extension in r147).
- Meshopt and KTX2 need WebAssembly. Draco falls back to JavaScript where WebAssembly is blocked.
- KTX2 cube maps and texture arrays are supported by three.js r187 but not yet tested in Paradigm.
- Large KTX2 models take longer to open on devices without GPU texture compression support, because textures are converted on the device.
- Linked textures are found by file name only. Two different textures with the same file name in different folders cannot both be used.
- FBX embedded textures may not display in every hosting environment (unverified).
- "Match by name" needs the image file name to contain the material name (at least 3 letters). Otherwise the image goes to all materials; pick the material in "Apply to" instead.
- Textures: PNG, JPG and WebP only. Each UDIM tile is capped at 2048 px and by the device's maximum texture size.
- Specular maps only affect non-PBR (Phong) materials. On PBR materials, use Roughness or Glossiness instead. Once roughness, metalness or ORM maps upgrade a material to PBR, its specular map is no longer used.
- Displacement moves the mesh's vertices, so it needs a densely subdivided mesh to show detail. On low-poly meshes, use Height as Bump.
- Normal, emission and roughness channels have no effect on unlit (Basic) materials.
- Glossiness is converted to roughness by inverting it. If both a roughness map and a gloss map are given for the same material, the one added last is used.
- Phones and tablets have no hover. Tap a material in the list, or choose it in "Apply to", to flash its parts instead.
- Edge counts are estimated (shown with `~`) above about 600,000 triangles.
- Vertex dots keep a fixed pixel size, so they look smaller in 4K exports.
- Image export is scaled down when it exceeds the device's graphics limits (about 16.7 megapixels).
- v3.04 and earlier: "Save image" and batch export download directly only on claude.ai. From v3.05 they download everywhere. On iPhone and iPad, downloads go to the Files app, in Downloads.
- Time estimates are predictions. They start from typical speeds and learn from your device's real exports, so the first few may be off. Model-opening estimates only appear once a step has run long enough to measure.
- Some steps can't report progress from inside, such as reading a big OBJ, FBX, STL or PLY, or uploading textures to the GPU. For those the card shows a moving bar instead of a percentage. From v6.03, OBJ, STL and PLY are read in the background, so the view keeps running; FBX files and uploading to the GPU still pause the view.
- The 3D view is not redrawn while the progress card covers it. It updates as soon as the task finishes.
- Performance stats: graphics memory is an estimate from the sizes of geometry, textures and the screen, not a reading from the graphics card. JavaScript memory shows only in Chrome and Edge. Frame rates drop when the tab or app is in the background, because the browser slows it down.
- From v3.03, libraries are served from the repository, so no internet connection is needed once the page is open. v3.02 and earlier still load three.js from the jsDelivr CDN.

## Fixed in v2.01
- [#22](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/22) "Clear" in the Textures panel broke the 3D view in v1.01 to v2.00. Older version folders are kept unchanged.
- [#21](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/21) Models with several texture files can now be fully textured.
- Fallen tree sample: a 54.8 MB download, so it takes a while on a phone connection (the installed app keeps it after the first time). Its 36 meshes are each under 128,000 triangles, so it gets whole-mesh detail levels but not clusters.
- The mosasaurus sample is licensed for non-commercial use only (CC BY-NC 4.0). Paradigm is free; if that changes, the sample has to be removed or licensed from its creator.
- Turntable video: which formats are offered depends on the browser and device. HEVC needs hardware support (Apple devices, most recent Windows PCs, some Android phones); AV1 encoding is slow on devices without hardware support. Firefox and older Safari may offer fewer formats; PNG frames always work. Rendering is limited by the device: a 4K 240 fps turn takes minutes on a laptop, longer on a phone.
- Turntable video keeps the whole video in memory until it's saved, so very long, very large videos can run out of memory on phones. The estimate shown before rendering helps pick a size; PNG frames are capped at about 3.8 GB per ZIP.
- Camera turntable does not move the camera while an orthographic view is locked (Front, Top and so on); model spin still works there.
