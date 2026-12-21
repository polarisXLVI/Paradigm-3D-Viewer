# Features (v9.00)

## New in v9.00
- Rig › Recognise automatically: tells a person from other things, finds the neck and shoulders from the outline, and traces each arm to its hand in any pose (T-pose, A-pose or hanging) to place the elbow and wrist.
- Rig › Animal (four legs): spine, neck, head, tail and four legs fitted to the model; Recognise automatically picks it for four-legged models; Idle, Walk (one foot at a time), Run (a trot) and Sway for animals.
- Rig › Joint size: draw the joints from 20% to 300% of their usual size, remembered between visits.
- Rig › Paint weights: paint how strongly each bone holds the skin, on a red-to-blue heat map, with Add, Remove and Smooth brushes, brush size and strength, left and right mirrored, and undo. Every vertex keeps adding up to 100%, and the weights go out with every rigged export.
- Animate › Make it: one-click Idle, Walk, Run, Wave and Jump for a person and Sway for any skeleton, fitted to the skeleton's size, facing and rest pose, as ordinary keys you can change.
- Animation self-check (v9.28, v9.32): every generated animation is checked joint by joint and along the paths of its hands, feet, head and tail tips, and loops are joined, before it is shown. Learning (v9.32): walks and runs in opened models are measured on this device and steer the Walk and Run Paradigm makes.
- Rig › Remove skeleton (v9.40): back to ordinary meshes in their rest shape, undoable.
- Controls (v11.00; own window from the gear beside the workspaces since v11.03): rebind any of 24 actions to one or two keys and choose the drags that turn, pan and zoom, starting from Paradigm, Blender or Maya; clashes flagged; kept as Custom.
- Right-click menus (v11.00): object, scene and view menus in the view; object menu in the Outliner.
- Studio (v11.00): one top bar with the menus, tabs and workspaces; rounded cards; a blur when switching to or from Studio.
- Animate › Drive (v11.06): a car's wheels are found by shape and turn about their own axles, exported with the model.
- Right-click menus by press and hold on touch screens (v11.06). Flying birds get leg joints (v11.06).
- Rig › Auto rig (v10.05): one button places the joints and builds the skeleton; Place joints, Add / Remove joint and Build skeleton stay for doing it by hand (v11.05).
- Settings › Controls › Mouse and keys (v10.00): Paradigm, Blender or Maya / 3ds Max / Unity (Alt + click) navigation and keys, remembered on the device.
- Rig: an elephant's trunk gets its own joint chain and swings in Idle, Walk and Run (v10.00).
- A consistent settings panel on every screen size: one control height, label and control columns, equal-width button rows, folded help text (v10.00).
- Rig › Fish or sea mammal and Animate › Swim (v9.30): a spine from snout to tail tip and front fins; the head end and whether the tail beats sideways (fish, sharks) or up and down (dolphins, whales) are found from the shape; Swim is a body wave that grows towards the tail, timed from reference videos.
- Rig › Bird (wings) and Animate › Flap, Glide (v9.29): four joints a wing (shoulder, elbow, wrist, tip), the body found from the bird's symmetry; Flap folds on the upstroke, Glide banks.
- Animate › self-check (v9.28): every animation Paradigm makes is checked bone by bone for pops (keys far off the smooth path between their neighbours) and smoothed, across the loop seam too; the message says what was fixed.
- Rig › Recognise automatically: looks at four pictures of the model on this device (MobileNetV2 and NanoDet in onnxruntime-web, v9.31) and its shape to tell a person, a four-legged animal, a two-legged animal with a tail, a bird, a fish or sea mammal, or a chain from the model's shape (v9.30 stopped reading names, v9.27–v9.29); a T-pose's arms are found even when held a little high, and a person lying down gets a tip to stand them up.
- Animate › From a video › Read the hands and fingers (v9.26): each hand is read close up (MediaPipe Hands, 21 points a hand) from a square around the wrist the body reader found, and the hand turns and each finger bends as theirs do on a skeleton with finger bones.
- Animate › From a video: reads a person’s movement from a video in the browser (MediaPipe Pose, 33 body points a frame) and puts it on any person’s skeleton: body turns, limbs, feet on the floor and jumps. Learned motions are kept on the device for any model and are shared (movement only, while Share is on) to Paradigm’s motion collection to improve the Animator (v9.13).
- Animate › Curves: how a bone turns (or moves) over the whole animation, keys as dots, tap to go to a moment (v9.20).
- Animate › Curves editing: drag a key up or down to change it, sideways to move it in time; each key moves into the next Straight, Smooth or Hold (v9.23).
- Animate › Motion paths: drag the path of any part a file animates, not only bones; a dragged hand or foot keeps its elbow or knee pointing the way it did (v9.23).
- Animate › Ghost frames: see-through copies a few frames before and after, how many and how far apart you choose (v9.20).
- Animate › Motion paths: the route of the hips, hands and feet (or the bones you pick) through the animation, a dot per frame and a bigger one per key; tap a dot to go to that moment (v9.21).
- Animate › Motion paths: trace every bone and moving part, any dot size, also for animations that came with the file; drag a dot to change the movement there, easing into the moments around it (v9.22).
- Message log (Settings, or Help in the Studio desk): every message shown, newest first, kept on the device (v9.20).
- (Switched off from v10.04, #344, until it's wanted again; the code is kept.) Animate › Follow it: lays any animation that covers ground along a curve, circle, S-bend or a path drawn on the floor, facing the way it goes, or turns one on the spot; sequences carry each piece's turn into the next (v9.19).
- Two-legged animals with a tail (v9.18): dinosaurs and birds are recognised and rigged (hips, back, neck, head, tail, toe-standing legs) and get Walk, Run and Idle. A file holding several figures rigs the one you click, every part of it.
- Four-legged animals (v9.17): Walk in a dog's lateral order, Trot in diagonal pairs, Run as a rotary gallop with the back arching and stretching, and an Idle with a wagging tail; fore paws fold at the wrist and hind paws at the hock.
- Animate › Sequence: line up animations (each played one or more times) and make them one, each blending into the next over a set time, with the ground covered carried on and the hips’ speed blended at each hand-over (v9.16).
- The ready-made Walk and Run learn from the shared motion collection: a weekly study measures the shared motions, moves the settings part of the way towards them within limits, and opens a pull request with the next version and a report (v9.16).
- Idle and Jump learn from the collection too: weight shift, sway, knee ease and hip drop; crouch, flight height and time, landing and lean (v9.24).
- Animate › From a video › Loop: finds the repeating cycle in a video’s movement (same pose, moving the same way), trims to it and blends the seam so it loops forever. With Walks move forward, it travels: the ground covered comes from the planted feet, so it works from treadmill, on-the-spot or following-camera videos too.
- Animate › Walk and Run move forward: four walk or six run cycles that travel, a stride per cycle worked out from the legs so the planted foot stays put.
- Animate can edit the animations a model came with as well as your own: their keys show on the timeline and dope sheet, they play exactly as before until changed, and the edited version goes out with every export that carries animation.
- On a computer screen the Studio is laid out like Maya, Blender and 3ds Max: a menu bar, a status line, shelf tabs with tool buttons, the tool box and Outliner (with search) on the left, the Channel Box and the tab's settings on the right, the viewport's own View, Shading and Show menus, and a timeline with a dope sheet and a help line along the bottom. Q W E R pick the tools, S keys the pose, comma and full stop step between keys, Space plays. Animate has its own tab. Phones and tablets keep the Studio as it was.

## New in v8.25
- Rig: with Fit on, Paradigm finds the hips, knees, feet, shoulders, elbows, hands, neck and head in the model's own shape. Fingers adds a thumb and four fingers to each hand. Add a joint and Remove joint change the skeleton one joint at a time, mirrored, with undo.

## New in v8.24
- Studio › Rig › Animate: make an animation by keying poses at moments on a time strip. Paradigm moves smoothly between keys; scrub, step from key to key, play and loop it, and undo any change. The animation joins the model's own in View › Animation and goes out with GLB, glTF, FBX, Unity, Unreal and Blender exports.

## New in v8.23
- Open a .zip or a Unity package: the model inside opens with its textures and other files, as if you'd dropped the folder. That covers Sketchfab downloads and Paradigm's own glTF, OBJ, Blender, Unreal and detail-level exports. Archives are checked for size before anything is unpacked.

## New in v8.22
- Models added in the Studio get automatic detail levels too, so scenes of several big models stay smooth.
- Scenes heavier than the device draws smoothly start with lighter detail far from the camera (close-ups stay sharp), and Paradigm says so.

## New in v8.21
- Edges and vertices are counted in the background, exactly at every size, and opening a model no longer waits for the count.

## New in v8.20
- Rig: press on a joint and drag. While placing joints it moves the joint; after building it swings the bone to point at the pointer. The view no longer turns underneath.

## New in v8.19
- Studio › Rig: give a model a skeleton. Place joints from a shape (a person, or a chain for tails, ropes and plants), drag them into place with left and right mirrored, and build the skeleton: bones, and skin weights worked out from each vertex's distance to the bones. Pose any bone in the view, go back to the rest pose, undo every step, and export it rigged to GLB, glTF, FBX, Unity, Unreal or Blender. Posing also works on skeletons that come with a model.

## New in v8.18
- Binary FBX files are read in the background, so the view keeps moving while big ones open (the longest pause on four test files dropped by 35 to 70%).
- Studio: Add model warns when the scene gets heavier than the device handles smoothly (about 8 million triangles on a computer, 2 million on a phone or tablet).
- A new test on every push opens a model with the browser's storage full, then blocked, and checks it still opens and says why it wasn't saved.

## New in v8.17
- Studio: added models play their animations and come in at their real size; copies of animated models have their own skeleton; Show differences on animated meshes.

## New in v8.16
- A full audit of every workspace, format, export and screen size, and 21 fixes: missing linked files are never asked for over the network, exports keep JPEG textures as JPEG (up to 8 times smaller), vertex counts match across formats, white materials keep their shading, an "Effects on" chip outside Lighting, and layout fixes for iPad, foldables and landscape phones.

## New in v8.15
- STEP, IGES and BREP files from CAD programs open (OpenCascade, in the background), with part names, assembly structure and colours.
- VRM avatars (1.0 and 0.x) open, with their details and terms of use in Model.

## New in v8.14
- Compressed GLB and glTF export: KTX2 textures (Basis ETC1S or UASTC), and Meshopt (lossless) or Draco geometry. Studio › Optimise › Export compressed.

## New in v8.13
- Exports opened in Blender 5.3 on every push. Fixes: animated models in FBX, Unity and Unreal exports; animated models in OBJ, STL, PLY, 3MF and USDZ; the Blender scene's environment and lights; sample units; the workspace button's colour.

## New in v8.12
- Fix: the key light's shadow reaches its natural end at any light height.

## New in v8.11
- Detail levels that adapt to the device's measured speed; opening another model frees all of the old one's graphics memory.

## New in v8.10
- Files checked before unpacking (bombs, oversized textures, broken headers, absurd scenes), a hostile-file test on every push, and inline styles forbidden by the content policy.

## New in v8.09
- Export set up for Unity (package with URP or Built-in materials, LOD Group, colliders), Unreal Engine (FBX in centimetres, collision boxes, LOD files) and Blender (scene with camera and lights, environment, setup script).
- FBX: shape keys and their animation, cameras and lights.

## New in v8.08
- Fix: tooltips on the bottom tool bars open above them, without scrollbars.

## New in v8.07
- Undo and redo buttons in Studio on phones and tablets.

## New in v8.06
- Fixes: WebGPU view freezing with global illumination or reflections (#164), FBX cut-out materials (#171), header on laptops and tablets, iPad tab labels, messages behind the ray-tracing bar.

## New in v8.05
- FBX export with skeletons, skinning and every animation.

## New in v8.04
- FBX export (binary 7.4): objects, meshes, materials, embedded textures and units.

## New in v8.03
- Saved views; projects keep an edited scene (several models, moves, groups, edits, hidden and locked objects).

## New in v8.02
- Export the selection only; glTF and OBJ (with MTL) as ZIPs of separate files; lighter detail levels.

## New in v8.01
- Optimise: simplify, merge vertices, normals, flip faces, pivot, apply transforms, collision box, shrink textures, with a side-by-side before and after.

## New in v8.00
- The Studio workspace: outliner, several models, selection, move/rotate/scale handles, hide, isolate, lock, rename, duplicate, group, align, ground, snapping, undo.

## New in v7.11
- Export icon; tidier phone layout with one workspace button and a Persp/Ortho toggle.

## New in v7.10
- Ray-traced stills at 1080p, 1440p, 4K or the Export size, with an optional transparent background.

## New in v7.09
- Lower resolution while moving, sharp when still.
- Texture size limit (4096 to 512 px); exports keep full-size textures.
- Texture memory counts every texture.

## New in v7.08
- .paradigm projects: the model plus camera, lighting, material changes, measurement, animation, display and export settings, in one file (Ctrl+S).

## New in v7.07
- Opens 3MF, DAE (COLLADA), USDZ, USDA and USDC.
- Open a folder: the main model and the files it needs are found for you.

## New in v7.06
- Model export: GLB, glTF, OBJ, STL, 3MF, PLY and USDZ, in the model's own units, at full detail.

## New in v7.05
- Library asset management: search, filters, sorting, names, collections, tags, favourites, notes, thumbnails, duplicates, bulk delete, storage use, backup and restore.

## New in v7.04
- Inspector checks for duplicate faces, broken normals, objects without normals, normal maps without tangents and triangle pairs that could be quads.

## New in v7.03
- Texture and material inspector: every texture with its resolution, format, colour space, bit depth, use, transparency, file size and memory; every material with all its settings.

## New in v7.02
- UV inspection: UV map viewer, checkerboard preview, stretched and overlapping UVs, UV channels, UDIM tiles and which texture uses which channel.

## New in v7.01
- Density heat map in the Inspector, with the densest objects compared with the model's average.

## New in v7.00
- The Inspector workspace (Inspect, or I): open edges, non-manifold edges, flipped faces, degenerate triangles, duplicate vertices, small loose pieces and objects without UVs, with a watertight verdict, highlights on the model and a list of objects by triangle count.
- Performance stats count the triangles drawn for the view; other passes show as All passes.

## New in v6.25
- Overlapping meshes (like a tree's leaf chunks) are regrouped into compact parts, so close-ups draw nearby detail in full and distant detail simplified.

## New in v6.24
- Detail levels and clusters are kept with the model in the Library, so dense models reopen instantly.

## New in v6.23
- WebGPU is the default engine wherever the browser has it; UDIM tiles work on WebGPU.

## New in v6.22
- Ray-traced stills with 2,048, 4,096 or a custom number of samples (up to 65,536).

## New in v6.21
- Ray-traced stills on the WebGPU engine, with three-gpu-pathtracer's WebGPU path tracer.

## New in v6.20
- Dynamic resolution for the WebGPU effects, and GPU time on WebGPU in the performance stats.

## New in v6.19
- Live global illumination and reflections in Lighting (WebGPU, off by default).

## New in v6.18
- The Lighting effects and the contact shadow work on WebGPU (beta).

## New in v6.17
- Vertex size and colour work on WebGPU, and the dots follow animated models there.

## New in v6.16
- Graphics engine in Settings: WebGPU (the default where the browser has it, from v6.23) or WebGL. Everything works on both, except live global illumination and reflections, which need WebGPU.

## New in v6.15
- The Studio workspace is now called Lighting (shortcut L). "Studio" is saved for the model-editing workspace on the roadmap.

## New in v6.14
- Save to: Downloads, ask where each time, a folder you choose (remembered), or the share sheet on phones (Save to Files). Open shows the file you just exported.

## New in v6.13
- The export window previews quickly at a small size and renders the full size when you save, so big exports with effects no longer close the app on iPhone.
- Ray tracing restarts at the new shape when you rotate a phone.

## New in v6.12
- Ray-traced stills work with the built-in studio room, not only the HDR environments.

## New in v6.11
- Ray-traced stills in the Studio: 64, 256 or 1,024 samples, with the Studio's lights, environment, background and ground; saved as PNG at screen size, cropped to the Present frame.

## New in v6.10
- Saved setups: name and save your own Studio look (lights, environment, ground and shadows, effects, tone mapping, guides, frame). They appear next to the presets, up to 24, kept on this device.
- A Studio setup per model: a model you tick opens with its own look every time.

## New in v6.09
- Six free HDR environments (Ferndale studio, Monochrome studio, Venice sunset, Quarry midday, City overpass, Night golf course), downloaded on first use and checked against a pinned hash.
- Show the environment as the background, with adjustable blur.

## New in v6.08
- Post-processing in the Studio, off by default: ambient occlusion, bloom, depth of field, vignette, contrast, saturation, warmth, sharpening, film grain and chromatic aberration. Included in shots, batch export and video; transparent PNGs stay transparent.

## New in v6.07
- Ground and shadows in the Studio: a contact shadow under the model and a real shadow from the key light, with strength, softness and quality. Kept in exports.

## New in v6.06
- The Library tells you when it can't save a model, and never mixes up two models that share a name and size.

## New in v6.05
- On phones, Library sits in the Open menu so model names fit in the top bar.

## New in v6.04
- Vertices and edges on animated (skinned) models, following the animation.

## New in v6.03
- OBJ, STL and PLY files are read in a background worker, and automatic detail levels and clusters are built there too, so the page keeps responding while big models open.

## New in v6.02
- Smooth pop-ups: the Open menu drops from its button, the export dialog rises into place, and the library slides down from the top. Each one plays in reverse when it closes.

## New in v6.00 (design update)
- Studio workspace, opened with the Studio button in the top bar or S: key, fill and rim lights placed with a dial, each with brightness, colour temperature and on/off; lights follow the camera, the model or the world; ambient light.
- Six Studio presets (Standard, Studio softbox, Product white, Dramatic, Outdoor, Night), and your own setup remembered on this device.
- Environment reflection strength and turn, and Studio background colours.
- Tone mapping (Neutral, AgX, ACES filmic) and exposure.
- Present: composition guides, a frame that exports capture exactly, and a clean view for presenting.
- Studio dock: turntable on and off, Shot, Video.
- New look: geodesic sphere mark, violet accent, deeper dark theme, Inter type from Paradigm's own files.


## New in v5.17
- Rests when unused: no drawing while the view is still or the app is hidden, at most 24 fps when the window is in the background, and a frame rate limit (screen's rate, 60 or 30 fps).


## New in v5.14
- Turntable: spin the model or orbit the camera, anticlockwise or clockwise, at a constant speed (2 to 120 s per turn), with smooth start and stop and a pause while you drag.
- Turntable video export, up to 4K at 240 fps, rendered frame by frame into a seamless loop: MP4 (H.264, HEVC, AV1), MOV (H.264, HEVC), WebM (VP9, AV1), MKV (H.264, HEVC), or PNG frames in a ZIP with transparency.
- Still-camera video (v11.11): no turning; the view stays put and the model's animation plays, for 1 to 5 seamless loops of it or 3 to 60 seconds.
- Bones button (v11.11): the skeleton and its joints drawn over the model in every Studio tab, each joint clickable to pick its bone.
- Welcome tour (v11.13): a short first-run tour of Open, looking around, the four workspaces, Auto rig/Animate/Bones, Export, the Library and the controls; replay it from the Open menu, Help in Studio or the home screen.


## New in v5.13
- Mosasaurus sample (animated) and Fallen curved tree sample (2.7 million triangles, a real dense foliage model), with download progress and their creators credited.
- The Info panel shows a model's title, author, licence and source link when the file includes them (as Sketchfab downloads do).


## New in v5.12
- Detail clusters: huge meshes are split into clusters, so close-ups draw full detail only where it's needed and skip what's behind the camera.


## New in v5.11
- Automatic detail levels: dense models draw simplified versions of distant parts (Settings → Automatic detail levels).


## New in v5.10
- Triceratops sample (animated); Ortho views lock rotation until tapped again.


## New in v5.09
- A logo intro covers loading and fades out when the app is ready.


## New in v5.07
- Turning the phone: the 3D view blurs while the interface slides out and back in around it.


## New in v5.06
- Rotation blurs while the phone turns and comes back into focus on the new layout.

## New in v5.05
- Landscape stats on the pills' row.


## New in v5.04
- Stats in the side rail on landscape phones; smooth rotation and folding; display modes switch without a stutter.
- Vertex dots round and complete again, and 6 times cheaper to draw.


## New in v5.02
- Edge-to-edge 3D view on phones; in landscape the button rail moves to the camera cut-out's side.

## New in v5.01
- Accurate colours: three.js colour management, so material, sample and picked colours show as designed.

## New in v5.00
- three.js r187, the current release (from r128): every loader and decoder is the 2026 version, loaded as ES modules and pinned by integrity.
- More glTF material and scene features: clearcoat, sheen, iridescence, transmission, volume, IOR, specular, anisotropy, dispersion, emissive strength, animation pointers, GPU instancing, AVIF textures and KHR Meshopt compression.
- Ambient occlusion maps work on OBJ and FBX models; rigged models are framed around their posed skeleton.

## New in v4.05
- Installable app at `app/`: home screen on iPhone, iPad and Android, desktop app in Chrome and Edge, works offline, always the latest version.
- Draws only when something changes, which saves battery and heat.

## New in v4.04
- Privacy settings: stop saving models to the Library, and Clear Library.
- Security hardening: frame protection, file size limits, patched old versions, automatic security checks.

## New in v4.03
- Vertices and Edges stay readable and fast on dense models: an even sample sized to the screen, growing as you zoom in, with a Show all switch.
- GPU time and an estimated GPU frame-rate limit in the performance stats, where the browser allows it.
- [BENCHMARKS.md](BENCHMARKS.md) with real-device results.

## New in v4.02
- Dense tree sample in three sizes (0.5, 5 and 20 million triangles), grown in code from a fixed seed, for stress tests and fair performance comparisons.

## New in v4.00 (design update)
- Layouts for phones (portrait and landscape), unfolded foldables and tablets, picked from the screen's size, shape and touch input. They switch live when you rotate, fold or unfold. Desktop is unchanged.
- Settings as a resizable bottom sheet on phones, a docked pane on foldables and tablets in landscape, and a floating card on tablets in portrait.
- Labelled settings tabs with a More tab, switches for on/off settings, and touch-sized controls.
- One-line performance stats on touch screens.

## New in v3.05
- Progress card with step, bar, percentage, details and time estimate when opening large models, adding textures and exporting. The view blurs behind it, and it appears before any moment when the page has to pause.
- Export time estimates that learn from your device, and clear "download started" messages.
- Batch export and "Save image" download directly everywhere, not only on claude.ai.
- Performance stats overlay (P): FPS, frame times, draw calls, triangles and estimated memory.
- Faster edge counting that no longer blocks the page.

## New in v3.04
- Opens compressed glTF and GLB models: Draco and Meshopt geometry, quantized meshes and KTX2 / Basis Universal textures.
- Opens standalone Draco .drc files.
- Shows a model's compression in the Model panel.

## New in v3.03
- Libraries are served from the repository, not from CDNs, so Paradigm works offline and cannot be changed by a third party.
- Content Security Policy that blocks outside and injected scripts.
- Automatic recovery when the browser drops the 3D view, with a Reload button if recovery fails.

## New in v3.02
- Materials list in the Textures tab. Hover a material to highlight its parts on the model, including hidden and animated parts. Click or tap to choose it as the texture target.
- "Highlight on hover" switch, remembered on this device.

## New in v3.01
- Every industry-standard texture channel: base color, normal (OpenGL or DirectX), roughness, glossiness, metalness, ambient occlusion, packed ORM/ARM, opacity (blend or cutout), emission/luminance, height (bump or displacement) and specular.
- Automatic channel detection from common file names, including single-letter suffixes.
- Strength controls for normal, emission, occlusion and height. Each appears only when that channel is used.
- UDIM tile sets on every channel.
- Non-PBR materials are upgraded to PBR when needed, and Clear restores them.

## New in v3.00
- App icon for the browser tab and the iPhone and Android home screens, plus a logo in the top bar.
- One consistent single-colour icon set throughout the interface. It follows every colour theme, including Red night.
- The browser address-bar colour matches the theme.

## New in v2.01
- Multi-texture models: drop or select the model with its texture images, `.mtl` and `.bin` files, or a whole folder. OBJ+MTL, multi-file glTF and FBX with external textures (including TGA) all load with each part textured.
- Missing linked textures are named in a message.
- Textures panel "Apply to": match images to materials by file name, apply to all materials, or pick one material.
- The library remembers a model's linked files.

## New in v2.00
- Home screen with a library carousel of previously opened models (kept in this browser), plus drag and drop.
- Icon tab panel: one group of controls at a time, with hover descriptions.
- Animation speed 0.1x to 4x and frame rate up to 240 fps.
- Batch export of seven standard views as a zip, with configurable resolution, shape and quality.
- Red night theme and color-vision correction for protanopia, deuteranopia and tritanopia.
- Focal length changes no longer move the camera.

Everything below is carried over from earlier versions.

## Loading
- File picker and drag and drop for GLB, GLTF, FBX, OBJ, STL, PLY. Drop a model and its texture images together.
- Built-in torus knot and animated samples, so it works with no files.

## Viewing
- Orbit, pinch or scroll zoom, two-finger or right-drag pan.
- Perspective and orthographic cameras.
- Focal length 12 to 200 mm with presets.
- Front, Back, Left, Right, Top, Bottom and Iso views.
- Auto-rotate with speed control. Grid, axes and bounding box toggles.
- Full screen where the browser supports it.

## Shading and geometry
- Solid, Wire, X-ray and Normals modes.
- Faces, Vertices and Edges toggles with face, vertex and unique-edge counts.
- Round vertices with adjustable size. Vertex and edge colour pickers.

## Textures
- Add textures by picker or drop. Map type is detected from the file name, or chosen manually.
- UDIM tile sets named like `name.1001.png` or `name_u1_v1.png` are placed automatically.
- Base color, normal, roughness and metalness maps. glTF orientation (flip V) option. Clear restores the original materials.

## Tools
- Measure distance between two tapped points.
- Cross-section along X, Y or Z.
- Animation playback with clip picker and pause.
- Light intensity and background presets, including green screen.
- Model info: file size, vertices, triangles, size, materials, animations.

## Export
- Image export up to 4K or manual width and height.
- Aspect presets: 1:1, 4:5, 9:16, 16:9, 4:3, 3:4, 3:2, 2:3, 21:9, 1.91:1, match view or free.
- PNG or JPEG with quality, transparent background, optional grid and guides, custom file name.

## Interface
- Works on desktop, iPhone and Android. Light, dark or system theme.
- Keyboard shortcuts: R reset, W shading, G grid, A rotate, M measure, O ortho, 1 to 4 views, Space play or pause, L Lighting, I Inspector.

- glTF/GLB: older specular-glossiness materials (KHR_materials_pbrSpecularGlossiness) open, translated to modern materials.
