# Changelog

Format: newest first. Version rules are in the README.

## v11.15 - 2026-12-22

### Fixed
- [#398](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/398) **Ray-traced stills on tablets and phones, again.** After v11.14 a Samsung tablet (Snapdragon 8 Gen 2) no longer stopped, but its still finished at once and came out black: the WebGPU ray tracer doesn't run on that chip. Tablets and phones now ray trace with the WebGL ray tracer, in a canvas of its own over the view, which works on those chips. On computers, a black WebGPU result is now caught and redone with WebGL.

![A ray-traced still made through the new WebGL canvas](docs/screenshots/v11.15-raytrace-webgl-canvas.png)

## v11.14 - 2026-12-22

### Fixed
- [#398](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/398) **Ray-traced stills on tablets and phones.** On a Samsung tablet a ray-traced still stopped the graphics chip ("WebGPU device lost") before the first sample. The ray tracer now gives tablets and phones small steps, one at a time, sized from how long the last ones took, so it never queues more work than the chip can finish. If a chip still stops, the message says why, and the next still on that device starts lighter.

![The report](docs/screenshots/v11.13-samsung-device-lost.jpg)

## v11.13 - 2026-12-21 (stable release)

### Added
- [#395](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/395) **Welcome tour.** The first time you close the home screen, a short tour lights up each part of the app in turn, with a card about it: opening a model, looking around, the four workspaces (View, Lighting, Inspect, Studio), Auto rig, Animate and Bones, exporting, the Library (and that nothing leaves your device), and the controls. It fits the desktop, tablet and phone layouts, leaving out steps for parts that aren't on screen (7 to 9 steps). Next, Back and Skip; the arrow keys, Enter and Esc work too. It runs once; take it again from **Welcome tour** in the Open menu, Help › Welcome tour in Studio, or "New here? Take the 1-minute tour" on the home screen.

![Welcome tour](docs/screenshots/v11.13-welcome-tour.png)

## v11.12 - 2026-12-21

### Fixed
- [#393](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/393) **Drive: cars moved backwards.** Every wheel turned the way that rolls a car towards the back. Paradigm now takes a car's front to be the side the Front view looks at (where glTF and most exporters put it), and the wheels roll that way. For a car whose front faces the Back view there's a new **Car faces the back** option under Animate (shown when Drive is chosen); ticking it remakes the drive at once, without splitting the wheels again. Checked on the Khronos CarConcept: forward is now a quarter turn about +X every quarter second, towards its headlights.

## v11.11 - 2026-12-21

### Added
- [#389](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/389) **Videos without the turntable.** The export's Video tab (renamed from Turntable video) has a Camera choice: Turntable, as before, or **Still**. A still video keeps the camera where your view is and plays the model's animation. Its length is a whole number of loops of the playing animation (1, 2, 3 or 5 loops, so it loops seamlessly), or 3 to 60 seconds; a model with no animation makes a still shot of that length. Every format works (MP4, WebM, MOV, MKV, PNG frames), and the file is named `…-video-…` instead of `…-turntable-…`. Saved with projects.
- [#390](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/390) **Bones button.** The skeleton was only drawn, and its joints could only be picked, in Studio › Rig; in Animate and the other tabs the model hid the bones, and clicking where a joint is selected the model. The new **Bones** button (next to Snap and World, shown once a model has a skeleton) draws the skeleton and a dot at every joint over the model in every Studio tab, and a click near a dot picks that bone, to turn it or key it in Animate. The picked bone's dot is larger and in the accent colour. Dots follow the bones while an animation plays and keep the Rig tab's Joint size. The setting is remembered.

![Bones on in Animate: on a desktop (Studio layout) and an iPad](docs/screenshots/v11.11-bones.png)

## v11.10 - 2026-12-21

Fixes for everything the iPad audit found.

### Fixed
- [#380](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/380) **Textures › Clear works again.** Since v9.22 it failed with an error and left the added textures on, on every device: the motion-path editor's own `restore` function had the same name as the texture one and replaced it. It has its own name now; Clear puts the model's own materials back.
- [#381](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/381) **4:3 iPads get the tablet layout.** iPad (9th generation and earlier), iPad Air 3, iPad mini 5 and the 12.9" iPad Pro fell in the foldable phones' near-square range, so the panel was docked at half the screen and the Studio tool bar was cut off in portrait. An iPad is never treated as a foldable now (also when Safari's bars make the view squarer).
- [#382](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/382) The Inspector's Textures and Materials tab labels are no longer cut short on the 12.9" iPad Pro in portrait: every tablet uses the small tab labels.
- [#383](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/383) Opening the Animated demo or the Torus knot sample says so, instead of keeping the previous model's message.
- [#384](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/384) **Auto rig and animated birds.**
  - While Auto rig measures and photographs a model, the model's own animation is held at its rest shape. Before, each picture caught a different moment of a flap (and was framed for the rest shape), so the same file could be rigged differently each time: the Parrot usually came out as a 6-joint chain, and one test horse sometimes as a chain too. Both are now the same every time (the horse a four-legged animal).
  - A flat shape about as wide as it is long that the pictures think is more a bird than any other animal is a bird in flight, even when the pictures aren't sure. The low-poly Parrot gets wings and legs (26 joints). One more picture is taken, from further off in front, where a stylised bird reads best.
  - Legs held straight back in flight (a stork's) get leg joints: traced forwards from the farthest point back while they stay thinner and narrower than tail feathers. The Stork gets 26 joints instead of 18.
  - The other test models rig as before (person, fox, four-legged animals, flamingo, secretary bird, torus knot).
- [#385](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/385) Studio › Scene: Add model, undo and redo stay on one row.

![A 4:3 iPad in portrait and the 12.9" iPad Pro in landscape, with the tablet layout](docs/screenshots/v11.10-ipad-4x3.png)
![The Parrot and the Stork after Auto rig (the skeleton fits their rest shape; they play their own flap)](docs/screenshots/v11.10-birds.png)

## v11.09 - 2026-12-21

### Added
- [#378](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/378) **Textures straight from Unreal .uasset files.** Open a model together with its Unreal Engine texture assets (or add them in Textures), and Paradigm reads the picture each one was imported from: the full-size source PNG kept inside the asset (zlib-compressed in chunks), never the small editor thumbnail. Unreal's BGRA channel order is turned back into RGB, and an Unreal normal map switches the normal format to DirectX. Checked with whisper.fbx's four 4096 × 4096 textures from Unreal 4.26 (albedo, normal, occlusion, metalness and roughness). Cooked assets, which have no source picture, and Oodle-compressed ones are named in a message saying to export them as PNG or TGA.
- **Metalness and roughness in one image** (no occlusion): metalness in red with roughness (or smoothness) in alpha, as Unity and this Unreal model pack it, or roughness green and metalness blue, as glTF does. "Rougness" is read as roughness.
- When a model is opened with images it doesn't link to by name, the "Missing textures" message says those images are being applied instead of asking for the missing ones.

![whisper.fbx opened with its four .uasset textures](docs/screenshots/v11.09-uasset.png)

## v11.08 - 2026-12-21

### Fixed
- [#376](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/376) **An FBX exported from Unreal opened with nothing showing.** whisper.fbx showed in Substance Painter, but Paradigm's view was empty (0 triangles drawn). Three things together: the skinned mesh's bounds were measured where the file puts it (about 150 m from the origin, where it stood in the Unreal level) and kept after Paradigm centred it, so it was culled as out of view; its vertex colours are black everywhere and were used for shading; and the two textures it links to but that weren't opened with it stayed on the material as empty images, which also draw black. Now the bounds are measured after centring, vertex colours that are black everywhere aren't used for shading (they stay in the file), and a missing texture is taken off its material until it's dropped in. The other 31 test files open as before.

![whisper.fbx in v11.07 (nothing shows) and v11.08](docs/screenshots/v11.08-whisper.png)

## v11.07 - 2026-12-21

### Fixed
- [#374](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/374) **Unreal Engine packed maps are read in their own channel order.** Packed maps are now recognised by the last part of the name in any order: ORM and ARM (R occlusion, G roughness, B metalness), RMA, MRA, RMAO, MRAO, and long names such as OcclusionRoughnessMetallic or RoughnessMetallicAO. Each is rearranged into three.js's order before it's used. Before, RMA was read as if it were ORM (roughness used as occlusion, and so on), and MRA, MRAO and RMAO weren't recognised at all, so they were shown as the colour. The Channel list also has Packed RMA and Packed MRA for names that don't say.
- **An image whose name doesn't say its channel no longer replaces the base colour.** If the material already has an image named as its base colour (_BaseColor, _BC, _D, _Albedo…), an unrecognised image (a mask, an ID map) is left out and named in a message, so it can be given a channel by hand. Alone, it's still used as the colour, with a message saying so.
- "Arm" in a name (Robot_Arm_BaseColor) is no longer read as a packed ARM map, and _MT (metallic) and _O (occlusion) suffixes are recognised.

![Before and after: base colour, a packed MRA map and an RGB mask on the same ball, in v11.06 and v11.07](docs/screenshots/v11.07-packed-maps.png)

## v11.06 - 2026-12-17 (stable release)

Marked stable on 17 Dec 2026 after a full audit (security, hostile files, storage, all 31 test files, every panel at desktop, tablet and phone sizes), a smoke test on a real WebGPU machine, and a live-site check (590 files identical to the repository). No bugs open.

### Added
- [#368](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/368) **Drive: a car's wheels turn.** Studio › Animate › Drive (cars: the wheels turn), then Make it. The wheels are found by shape, with no skeleton and no part names needed: round parts standing on the ground (tyres), with the rim, hub and bolts inside each one. Each wheel gets its own pivot at its centre (pieces that share a part with the body are split off), and turns about its own axle: two turns in a two-second loop, kept with the model and exported with it. Tested on a 213,000-triangle concept car: 4 wheels found, each turning in place. A car whose wheels are fused into the body, in one piece with it, isn't recognised yet.
- [#370](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/370) **Right-click menus on touch screens.** Press and hold on the view (or on an Outliner row) for half a second to open the same menu a right click opens, with finger-sized rows. The finger lifting afterwards doesn't tap what's under the menu.
- [#371](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/371) **Flying birds get legs.** A bird modelled in flight with its feet showing gets short legs (hip, knee, foot, toe), found where the body below the hips splits into two with nothing in the middle. The cardinal now gets 26 joints instead of 18.

### Fixed
- [#369](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/369) **The torus knot sample is no longer rigged as a person.** On a WebGPU machine the pictures read the knot as a person and Auto rig gave it arms and legs. When the shape itself looks like a chain, the pictures now have to be very sure (85% instead of 60%) before it becomes a person. The other test models are unchanged.
- The Controls gear is hidden on touch-only screens, where mouse and key settings don't apply, which gives the phone header room for the file name. A list that shares its row with a slider (Tools › cross-section) gets the wider share, so its text isn't cut short.

![Drive: the concept car's four wheels, each on its own pivot](docs/screenshots/v11.06-drive.png)
![Press and hold on a phone](docs/screenshots/v11.06-long-press.png)
![The cardinal's new legs](docs/screenshots/v11.06-bird-legs.png)

## v11.05 - 2026-12-17

### Changed
- [#365](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/365) **Manual rigging is back, beside Auto rig.** Auto rig still places the joints and builds the skeleton in one go. Place joints is back too, for when you want to step in: the joints stay in place so you can drag them, Add joint and Remove joint work, then Build skeleton. Both ways are in the Rig shelf, the panel and the Rig menu. (Add joint and Remove joint were greyed out in v10.05 to v11.04 because Auto rig built straight away, so joints were never left in place to edit.)
- [#366](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/366) **The workspace switch is back at the right end of the top bar,** with the Controls gear after it, in View, Lighting and Inspect on a computer. In Studio it stays in the top bar's right end, with the gear before it.

![The Rig shelf with Auto rig and the manual steps, and the top bar's right end](docs/screenshots/v11.05-rig-and-top.png)

## v11.04 - 2026-12-17

### Changed
- [#363](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/363) **Quieter menus, and one style for the switches.** File, Edit and the other menu names are fainter until you point at them. The workspace switch (View, Lighting, Inspect, Studio) uses the same style as Solid / Wire / X-ray / Normals, with the current one filled in the accent colour. Studio's tabs sit in one rounded group, and the open tab is raised with an edge.

### Fixed
- [#362](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/362) **Every way into or out of Studio blurs.** The Effects on chip in Studio switched to Lighting without the blur; so did the L and I keys. All of them go through the blur now.
- Leaving Studio after opening the Controls gear (v11.03) moved the workspace switch to the far right of the top bar; it goes back to its place beside the file name.

![Studio's top bar, and the View workspace's](docs/screenshots/v11.04-top.png)

## v11.03 - 2026-12-17

### Changed
- [#360](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/360) **Controls in their own window.** A gear beside the workspace switch (to its right in View, Lighting and Inspect, to its left in Studio's top bar) opens Controls in a separate pop-up, wider than the panel, so every action's name fits. Esc, ✕ or a click outside closes it. The Controls tab has left the settings panel.

### Fixed
- [#359](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/359) **No gaps in the settings panel.** The panel's tab icons share each row's width, so the second row no longer leaves an empty space, and lists (Channel, Apply to and the rest) fill their column instead of stopping short and cutting off their text.

![The gear and the Controls window in View and in Studio, and the Textures panel](docs/screenshots/v11.03-controls-gear.png)

## v11.02 - 2026-12-17

### Fixed
- [#356](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/356) **Nothing is cut off any more.** Tooltips now float above everything and stay inside the window, so a panel's edge can't cut one off (the Appearance tab's was). I checked every panel tab in every workspace, on a computer and a phone, for text that didn't fit, and shortened the labels that were cut short. The longer wording moved into their tooltips: Moving quality, Messages, Speed (12 s), Use for this model, Walks move forward, Loop video movement, Read hands and fingers, Share what's learned, Blend (seconds), and the Controls list's names.
- [#357](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/357) **No browser menu or text highlighting over the app.** The browser's own right-click menu (Back, Reload, Save as, Inspect…) no longer opens over Paradigm's menus or anywhere in the app. Dragging the mouse no longer highlights interface text. Text fields and the message log still allow selecting, copying and pasting.

![A tooltip inside the window](docs/screenshots/v11.02-tooltip.png)

## v11.01 - 2026-12-17

### Changed
- [#354](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/354) **A slim Studio shelf.** The shelf under the top bar is one line of small buttons, each icon beside its name, 34 px tall instead of 56, so the view gets another 22 px.

![The slim shelf](docs/screenshots/v11.01-shelf.png)

## v11.00 - 2026-12-17

**Design update: a cleaner Studio, rounded everywhere, your own controls and right-click menus.**

### Changed
- [#350](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/350) **One bar at the top of Studio, as in Blender.** The Studio tabs (Scene, Object, Arrange, Optimise, Rig, Animate) sit in the menu row, and the second row (open, save, undo, redo, snap, handles, export) is gone, giving the view about 70 px more height. Open, save and export are in File and the Scene shelf, undo and redo in Edit (Ctrl+Z, Ctrl+Shift+Z), and Snap and World / Local are in the view's own bar, beside the file's name. Redundant buttons are gone: Undo and Redo from the Scene shelf, and from the panel any button the shelf above already shows (Add model, Auto rig, Cancel, Add and Remove joint, Rest pose, Paint weights…). On narrower screens the workspace names shrink to icons.
- [#349](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/349) **No sharp corners.** The Studio's areas are rounded cards with a small gap between them, and every button, field, list, menu, tooltip and picture is rounded.
- [#348](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/348) **Switching to or from Studio blurs out and back in,** so the layout change reads as one move. Turned off when the system asks for reduced motion.

### Added
- [#351](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/351) **Change any control (Settings › Controls).** Start from Paradigm, Blender or Maya / 3ds Max / Unity, then rebind any of 24 actions (views, frame, tools, delete, duplicate, hide, shading, play, key) to one or two keys each, and choose which drag (with Alt, Shift or Ctrl if you like) turns, pans and zooms. Tap a key, press the new one; Backspace clears it, Esc keeps it. Two actions on one key, or one drag on two moves, are flagged. A changed set is kept on this device as Custom.
- [#352](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/352) **Right-click menus.** A right click (not a drag) on the view opens a menu: for the object under the pointer in Studio (selected first: frame, hide, isolate, duplicate, group, lock, reset, delete), for the scene on empty space (add model, show all, select nothing), and for the view everywhere (frame all, reset, front, right, top, orthographic, shading, play). A right click in the Outliner opens the menu for that object. Each item shows its key in your controls; arrow keys and Enter work in it.

![Studio's top in v10.05 and v11.00](docs/screenshots/v11.00-top.png)
![Right-click menu on an object](docs/screenshots/v11.00-right-click.png)
![Settings › Controls with a custom set and a key clash flagged](docs/screenshots/v11.00-controls.png)
![The blur between workspaces](docs/screenshots/v11.00-blur.png)
![Studio at 1280 px wide](docs/screenshots/v11.00-studio-1280.png)

## v10.05 - 2026-12-17

### Changed
- [#346](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/346) **Auto rig: one button rigs the model.** Place joints and Build skeleton are now one Auto rig button, in the Rig shelf along the top and in the panel, and in the Rig menu. It finds the joints and builds the skeleton in one go. Pressed while joints are already placed, it just builds. Add joint and Remove joint stay in the shelf, but with no pause between placing and building they only come into play if joints are left placed.

![The Rig shelf and panel with Auto rig](docs/screenshots/v10.05-auto-rig.png)

## v10.04 - 2026-12-17

### Changed
- [#344](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/344) **Following a path is switched off for now.** The path list (Curve left, Circle, S-bend, Draw on the floor, Turn on the spot…) and its Follow it button are gone from Studio › Animate until they're wanted again. Walks already laid along a path still play, and the code is kept so it can be turned back on.

![Studio › Animate without the path row](docs/screenshots/v10.04-no-path.png)

## v10.03 - 2026-12-17

### Fixed
- [#342](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/342) **Following a path: the body turns to face where it's going.** If you picked a path for a walk that had already been laid along one (an S-bend over a curve-left walk, say), the new path bent the bent walk again. The body slid sideways round the bends, facing up to 40° away from its direction, and the result kept both names. Now a walk laid along a path remembers the straight walk it came from, and every new path starts from that. "Turn on the spot" with a walk that moves forward also slid backwards as it turned; it now turns that walk on the spot. Checked on a person and a fox, for every option: Curve left and right, Circle left and right, S-bend, a drawn path, Turn left, Turn right and Turn round. On the paths, the hips face within 4° of the way they're going on average (11° at most, which is the walk's own hip swing). The turns stay on the spot.

![Top view of the hips' path and the way they face, v10.02 and v10.03](docs/screenshots/v10.03-path-facing.png)

## v10.02 - 2026-12-17

### Fixed
- [#340](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/340) **Gallop: no more jump upwards at frame 21.** The body lifted off for the gathered leap along a curve that starts at full speed, so it went from sinking to rising between two frames. A one-frame "leap" earlier in the stride did the same on a small scale, and the hip lowering added in v10.01 jittered a few millimetres from frame to frame. Now the leap starts and ends gently (smoothed over about a tenth of the stride), a flight too short to see adds nothing, and the hip lowering is worked out for the whole stride first and then smoothed. On the dog from the report, the worst jolt in the head's path went from 2.2 to 1.1, and the worst in the paws' paths from 1.6 to 1.0 (1 is perfectly smooth). The paws stay on the ground while they push. Trot also got smoother (1.4 to 1.06); Walk is unchanged.

![The dog's hips and head through one gallop, v10.01 and v10.02 (frame 21 marked)](docs/screenshots/v10.02-gallop-lift.png)
![The v10.02 gallop, frames 17 to 24](docs/screenshots/v10.02-gallop-dog.png)

## v10.01 - 2026-12-17

### Fixed
- [#338](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/338) **Gallop: planted paws stay on the ground, and the pops at each footfall are gone.** Two causes. A paw pushing back at the end of its stride, with the body high between strides, couldn't reach the ground and hung in the air while it pushed: now the hips come down just enough for every planted paw to reach, and a planted paw is placed exactly. And each paw swung a third of a stride past where it lands, then came back through the air to land, hitting the ground at a different speed from the one it was planted at: now the swing leaves and lands at half the planted paw's speed and reaches only a little past its landing spot. On the test fox: the hind paws are flat on the ground through the whole push (they were up to 0.43 of a leg's length off it), and the worst jolt in the paws' paths is down from 1.6 to 1.1 to 1.3 (1 is perfectly smooth). Walk and Trot are unchanged.

![A fox's left hind paw through one gallop, v10.00 and v10.01](docs/screenshots/v10.01-gallop-paw.png)
![The v10.01 gallop, eight moments of one stride](docs/screenshots/v10.01-gallop.png)

## v10.00 - 2026-12-17

**Design update: a tidier panel, controls from the app you already use, and a trunk that swings.**

### Added
- [#333](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/333) **Settings › Controls › Mouse and keys.** Pick Paradigm, Blender or Maya (also right for 3ds Max and Unity, which use the same Alt + click) and the view and keys work the way you're used to. Blender: middle drag turns, Shift + middle drag pans, number pad 1, 3, 7 (Ctrl for the opposite side), 5 orthographic, . to frame, G, R, S for move, rotate and scale, X to delete, Z for shading. Maya: Alt + left, middle and right drag to turn, pan and zoom, Q, W, E, R for the tools, F and A to frame, 4 and 5 for wireframe and solid, S to key, Alt + V to play. Remembered on this device. Editable single-key bindings are still to come.
- [#334](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/334) **An elephant's trunk gets joints of its own, and swings.** Four-legged animals with something long hanging low in front of the fore legs get a four-joint trunk chain from the head. In Walk it swings side to side once a stride, each part lagging the one above it, with a smaller fore-and-aft swing as each fore foot lands; it sways in Idle and swings with the gallop in Run.

### Changed
- [#307](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/307) **The settings panel, redesigned** in the spirit of Blender's properties editor, the same on computers, tablets and phones: every button and list is one height (32 px with a mouse, 44 px with touch), labels sit in a left column and controls in a right one, a row of buttons shares the width equally, labels never wrap (a label that is cut short shows in full on hover), buttons are a lighter shade with a clearer edge, section titles are clearer, and long help text is folded to three lines until you tap it.

### Fixed
- [#336](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/336) **Opened models are saved to the Library again (WebGPU).** Since v9.35 every picture capture on the WebGPU engine failed (three.js render targets have no `userData`, which the capture step wrote to), so a model's library thumbnail failed and the model was never saved; screenshots on WebGPU failed the same way. Fixed, and a thumbnail that can't be made no longer stops the model being saved.
- [#335](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/335) **Walk: the knee no longer flicks just before the heel lands.** The leg now starts easing into its stretch earlier (from 84% of its reach instead of 94%), so the knee settles instead of snapping straight. Knee jerk in the test walk: 2.0 to 1.3 (1.0 is perfectly smooth); feet and run unchanged.
- [#312](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/312) **An upright flying bird's wings start at its shoulders.** A cardinal flying with its body upright and its tail fanned wide had its wing joints pulled down to the rump by the tail feathers. Wings are now measured only in front of the hips, and the root and first joint follow the wing's leading edge.

![The panel in v9.40 and v10.00](docs/screenshots/v10.00-ui.png)
![Settings › Controls](docs/screenshots/v10.00-controls.png)
![The elephant's trunk joints](docs/screenshots/v10.00-elephant-trunk.png)
![Walk: the trunk swings through the stride](docs/screenshots/v10.00-trunk-walk.png)
![The cardinal's wing joints, v9.40 and v10.00](docs/screenshots/v10.00-cardinal.png)
![A model opened with WebGPU, saved to the Library with its picture](docs/screenshots/v10.00-library.png)

## v9.40 - 2026-12-17

### Added
- [#327](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/327) **Studio › Rig › Remove skeleton.** Takes a model's skeleton off, whether Paradigm built it or it came with the file: skinned meshes become ordinary meshes in their rest shape (each vertex where the skeleton drew it, so a file whose bones are scaled a hundredfold against its mesh keeps its size), anything hung on a bone stays where it is, and animations that only moved those bones go too. One step, undoable; then rig it again from scratch.

### Fixed
- [#331](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/331) **"All versions" no longer opens a 404 page.** The menu's link (in every version, old ones included) goes to `/versions/`, which had no page. It now forwards to the list of versions on the home page.

![Remove skeleton: Xbot and the guppy back to ordinary meshes, in their rest shape and size](docs/screenshots/v9.40-remove-skeleton.png)

## v9.39 - 2026-12-17

### Removed
- [#330](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/330) **Animate › Sway.** It looked wrong on most skeletons. The other ready-made animations are unchanged: Idle, Walk, Run, Wave, Jump, Trot, Flap, Glide and Swim.

![The Animate list without Sway](docs/screenshots/v9.39-no-sway.png)

## v9.38 - 2026-12-17

**Symmetrical, and facing the right way.**

### Fixed
- [#326](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/326) **Animations are symmetrical.** A dolphin's Swim stroked one front fin 9° and the other 1°: the extra up-and-down sway was added to both fins the same way instead of mirrored. Now both move alike. And with Mirror left and right on, freshly fitted joints are made exact mirror images (each pair averaged across the model's middle, joints down the middle put on it, a part found on one side given its twin): a secretary bird's legs were 26% uneven, now 0.
- [#328](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/328) **An elephant no longer walks backwards.** The head end of a four-legged animal was taken to be the end that reaches highest; an elephant's front is mostly trunk and tusks, hanging low, so its rump got the head joints, its trunk the tail joints, and Walk ran backwards. Paradigm now also weighs how much of the body sticks out past each pair of legs (a head and neck are far bulkier than a tail). A fox and a horse are unchanged.

![A dolphin's front-fin tips through one Swim: uneven in v9.37, matched in v9.38](docs/screenshots/v9.38-symmetric-fins.png)

![The elephant's joints in v9.37 (head on the rump) and v9.38 (head down the trunk)](docs/screenshots/v9.38-elephant-head.png)

## v9.37 - 2026-12-17

### Fixed
- [#324](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/324) **Edges and vertices turn off again after Simplify.** Keeping a simplified (or merged) model built the vertex and edge overlay again but left the old one on the model, where it stayed visible and no longer followed the Vertices and Edges buttons. The old overlay is now taken off first, and Undo and Redo of those tools rebuild it for the shape that's shown.

![v9.36: after Simplify › Keep, turning Edges off leaves the old edges; v9.37: they go](docs/screenshots/v9.37-edges-after-simplify.png)

## v9.36 - 2026-12-17

**Fins are back.**

### Fixed
- [#322](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/322) **A guppy's fins and tail were missing with WebGPU.** Their materials say "cut out everything that isn't fully opaque" (a cut-off of 1.0, which Sketchfab writes into some files). The WebGL engine keeps pixels exactly at the cut-off, so it showed them; the WebGPU engine drops them, so it cut the fins away entirely. Such materials now get glTF's usual cut-off of 0.5, which looks the same as before in WebGL and shows them in WebGPU. Checked with WebGPU on the maintainer's computer.

![v9.34 with WebGPU: the guppy's fins and tail are missing; v9.36: they're back](docs/screenshots/v9.36-guppy-fins.png)

## v9.35 - 2026-12-17

**Opening a model with WebGPU shows it again.**

### Fixed
- [#319](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/319) **The view froze when a model was opened (WebGPU).** Opening a model saves it to the library with a small thumbnail. three.js's WebGPU renderer, after drawing a picture through its tone-mapping pass, keeps the picture as its current target; Paradigm switched the picture off but not that, so from then on every frame was drawn into the 320 × 240 thumbnail and the view stayed on the old model (the counters showed the new one). Found by running a diagnostic copy on the maintainer's own computer. Paradigm now puts the renderer's target back after every picture, and never draws an ordinary frame into a picture's target. Pictures also queue one at a time, each with its own target.

![v9.34 with WebGPU, after opening a Mosasaurus: still the torus knot. v9.35: the Mosasaurus](docs/screenshots/v9.35-open-no-freeze.png)

## v9.34 - 2026-12-17

**No more frozen view.**

### Fixed
- [#319](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/319) **The view no longer freezes after Recognise automatically or after opening a model (WebGPU).** Taking a picture of the view in WebGPU means reading it back from the graphics card, and the first read-back from a new picture could wait for ever; while it waited, every frame went into the picture instead of onto the screen. Recognise automatically took its pictures that way (v9.31), and so does the library's thumbnail when a model opens. Now recognition takes its pictures with a small renderer of its own that never touches the view, and any picture of the view that takes more than 3 s is tried once more and then given up, so the view always comes back.
- **Recognition is steadier.** Its pictures are shrunk smoothly for the picture models (the browser's default was jagged), there are two closer side views as well as the four around the model, and a model is only called a person from its pictures if it also stands taller than it is long (a galloping horse looked like a person to the people finder).

![v9.32 with WebGPU: the joints never appear and the view stops responding; v9.34: the joints are placed and the view keeps drawing](docs/screenshots/v9.34-no-freeze.png)

## v9.33 - 2026-12-17

**Learning from more rigs, and walks tuned to motion capture.**

### Improved
- [#311](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/311) **Learning reads more skeletons.** Paradigm now recognises a person's legs and arms in other naming styles (Blender's `thigh.L`, `shin.L`, `forearm.L`; Unreal's `thigh_l`, `calf_l`, `lowerarm_l`; `UpperLeg.L`, `LowerArm.R`...), and learns from a clip that is exactly one stride long (most are) by comparing it with itself going round. Tested on three.js's Xbot, Soldier and RobotExpressive.
- **Walk and Run tuned towards motion capture.** Measured on Xbot's and Soldier's walks and runs: the walk is a little quicker (1.05 s a stride) with softer elbows (28°); the run bends its elbows more (90°) and spends less time on the ground.
- **Credits.** [CREDITS.md](CREDITS.md) lists the models Paradigm was tuned on or tested with, their authors and licences. Models whose authors opt out of AI use (Sketchfab's NoAI tag) aren't studied.

![What Paradigm measured on three.js's Xbot, Soldier and RobotExpressive, and its Walk and Run settings](docs/screenshots/v9.33-learned.png)

## v9.32 - 2026-12-16

**Smoother, looser walks, an elephant's stride, and animations that learn.**

### Fixed
- [#309](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/309) **No more pop as a foot leaves the ground.** At the end of each step the leg was asked to reach further than it could; it stopped dead at full stretch, dragging the foot up along the straight leg, and the foot snapped back the moment it lifted. Legs now ease in to full stretch (soft reach, as games do), the walk carries its hips a little lower and takes a slightly shorter step so the knee is never locked at heel strike, and the swing eases along a sine so the knee doesn't whip. The sharpest change of speed in a walking foot fell from 3.0 times its usual to 1.0; in a run from 2.4 to 0.65.
- [#309](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/309) **Looser arms.** The arms swing further forward than back and drift in as they come forward; the elbows bend more (learned from real walks: about 40°, against Paradigm's 12°) and lag the shoulder; the hands trail; the shoulders roll.

### Added
- [#311](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/311) **Every animation is checked before you see it.** On top of v9.28's check of each joint, the paths of the hands, feet, head and tail tips are measured; where one suddenly changes speed, the joints that carry it are eased and the path measured again. A loop whose last pose doesn't meet its first is joined. A jump's take-off and landing are left sharp, as they should be.
- [#311](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/311) **Paradigm learns from the animations you open.** When a model arrives with a person's walk or run, Paradigm replays it in memory and measures it (stride time, how long each foot stays down, stride length for the leg, the hips' bob, the arm swing, the elbow bend), and the Walk and Run it makes move towards what it has seen, within sensible limits. What's learned stays on this device. Measured on three.js's Xbot, the learned run matches Paradigm's own within a few percent.
- [#310](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/310) **An elephant walks like an elephant.** When the pictures show an elephant or a hippo, Walk is slow and heavy: a stride every 2.9 s (measured from an elephant walk-cycle reference), three feet down most of the time, feet barely lifted and legs hardly folded.

![Motion-path pops, v9.29 against v9.32](docs/screenshots/v9.32-smooth-paths.png)

## v9.31 - 2026-12-16

**Paradigm looks before it rigs.**

### Improved
- [#308](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/308) **Recognise automatically looks at the model.** Before placing joints, Paradigm takes four pictures of the model (front, sides and back, on plain grey) and recognises what's in them on this device, with two small open picture models (MobileNetV2 and NanoDet from OpenCV Zoo) running in onnxruntime-web. Each view is judged on its own and the clearest one counts. When the pictures are sure it's a fish, a bird or a four-legged animal and the shape doesn't agree, the pictures win; otherwise the shape decides. Nothing is sent anywhere, and the first time takes a few seconds while the 32 MB of picture models load. A galloping horse and a flying stork, which the shape alone took for chains, are now rigged as a four-legged animal and a bird.
- [#314](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/314) **Fish swim like the real thing.** Swim's wave is now learned from a hand-animated guppy: it reaches the tail only half a beat after the head, so the body bends in a long C instead of an eel's S, and the tail sweeps much wider (about a sixth of a shark's length, a quarter of a guppy's) with the fin trailing behind.

### Fixed
- [#315](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/315) **A person standing sideways in the file is recognised again.** Spider-Gwen faces sideways in her file, with her arms out along the depth. v9.30 rigged her as a chain once names were no longer read. Paradigm now finds a sideways person, turns them to face the front while placing the joints (whichever way puts the toes in front, so the knees bend forwards), and turns the joints back.
- [#301](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/301) **The back of the head turns with the head.** A hood, hair or a large skull was pulled by the neck bone (it runs up into the head), so when the head turned the back of it stayed behind. Now the head takes everything above the neck within its reach, blending in smoothly from the neck joint to the head joint. On Spider-Gwen, 70% of what's above her neck follows the head fully, up from 28%.
- **A model with its own morph animation is rigged at its true size.** A galloping horse's box spans every frame of its gallop, so its joints were spread far beyond its body. Joints and pictures now go by the surface itself.

![Recognised in pictures: a horse and a stork that the shape alone took for chains, and Spider-Gwen standing sideways in her file](docs/screenshots/v9.31-recognise-pictures.png)

## v9.30 - 2026-12-16

**Into the water: sharks, fish and dolphins swim.**

### Added
- [#310](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/310) **Rig › Shape › Fish or sea mammal.** A spine from the snout to the tip of the tail (11 joints) and a joint for each front fin. Paradigm finds the head (the thicker end: a body is deepest a third of the way back and narrows to a thin stalk before the tail) and how the tail beats: side to side when the tail fin is taller than it is wide (fish and sharks), up and down when the flukes are wider than they are tall (dolphins and whales). Recognise automatically picks it for a long, streamlined shape.
- [#310](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/310) **Animate › Swim.** A wave runs down the body and grows towards the tail. A shark sways its head a little, holds still just behind it, then sweeps harder and harder to the tail, a beat every 2 seconds. A dolphin keeps its head level and beats up and down from the back third, the flukes leading, a beat every second. Both are timed from reference videos. The front fins make a small, slow stroke.

### Improved
- [#308](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/308) **No more guessing from names.** Recognise automatically no longer reads the file's name, its title or its parts' names (a "tiger_shark" was rigged as a four-legged tiger, and most models aren't named at all). It goes by the shape for now; recognising a model from pictures of it comes next.
- [#310](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/310) **Elephants and other animals with a trunk or a low tail are recognised as four-legged.** Only the two biggest groups of contact with the ground, the front legs and the hind legs, are taken as legs; a trunk or tusks reaching down in front no longer count as another pair.
- **Birds are recognised by shape:** a two-legged animal whose sides spread far out (wings, even half open) gets a bird's rig with wings rather than a dinosaur's arms.
- **A person's head is measured from the middle of the top only**, so a T-pose with the hands raised a touch above it is no longer taken for something with a very wide head.

### Fixed
- [#312](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/312) **A bird's joints mirror again.** With Mirror left and right on, moving one wing joint now moves its partner (fins too). Mirroring only worked for people and four- and two-legged animals.

![A tiger shark sweeping its tail side to side (top) and a bottlenose dolphin beating its flukes up and down (bottom)](docs/screenshots/v9.30-swim.png)

## v9.29 - 2026-12-16

**Birds take flight: wings, Flap and Glide.**

### Added
- [#306](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/306) **Rig a bird with wings.** Rig › Shape now has **Bird (wings)**, and Recognise automatically picks it for a model named as a bird (parrot, eagle, stork, secretary bird…). The bird's length is found from its mirror symmetry, so a bird with its wings out (wider than it is long) still gets its body running head to tail. A standing bird gets legs, body, neck, head and tail as before. Each wing gets four joints: the shoulder where it leaves the body, the elbow, the wrist and the tip of its farthest feather, whether the wing is folded, half open or raised. A bird in flight (no legs on the ground) gets a body line from tail to head and its wings traced out along their middle.
- [#306](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/306) **Flap and Glide** under Animate. Flap is the downstroke with the wing spread and the upstroke folded back at the wrist, the tip trailing, while the body rises on each beat and the head stays steady. Glide holds the wings out with a slow bank from side to side and the tail steering. Each wing joint is placed by where it should be in the body's own frame, so a wing folded at rest opens out to fly. Both loop and are checked for pops like every other animation.

![A secretary bird rigged with wings, and two moments of its Flap](docs/screenshots/v9.29-bird-wings.png)

## v9.28 - 2026-12-16

**Every animation gets checked for pops before you see it.**

### Improved
- [#305](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/305) **Animations check themselves.** Everything Paradigm makes (Idle, Walk, Run, Gallop, Trot, Jump, Wave, a motion from a video, a sequence, a path to follow) is now studied before it's kept. For every bone, each key is compared with the smooth halfway turn between the keys either side. Keys that jump well beyond what's normal for that bone (a paw that flicks, a knee that snaps) are eased towards their neighbours until none stands out, and the hips' rise and fall is checked the same way, across the loop seam too. The message says how many jumps were smoothed and where, or that none were found.
- [#305](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/305) **A smoother gallop, trot and run.** Quick gaits now get at least 36 keys a stride (a fox's gallop takes 0.42 s and had only 13), and as a paw leaves the ground its tilt carries on into the swing and the fold eases in, instead of jumping 18° and folding up to 120° in a frame or two. The largest jump in any bone fell from 94° to 7° in a fox's Gallop, from 38° to 8° in its Trot, from 25° to 9° in a person's Run, and from 36° to 8° in a Jump.

![A fox's Gallop: motion paths before (left) and after](docs/screenshots/v9.28-smooth-gallop.png)

## v9.27 - 2026-12-16

**Paradigm reads the label before it rigs.**

### Improved
- [#304](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/304) **Recognise automatically now reads what a model says about itself.** Before guessing from the shape, Paradigm reads the file's name, the title stored inside it (Sketchfab and other sites store one), and the names of its parts, materials and bones. A word that names a kind of creature decides what to rig: "Gwen", "Spider-Man", "soldier" or "Michelle" for a person, "horse" or "dog" for a four-legged animal, "T-rex" for two legs and a tail, "parrot" or "eagle" for a bird (rigged as two legs and a tail until wings come). "T-pose" and "A-pose" are read too, and the message says how the model was recognised and what its shape alone suggested. Spider-Man and Spider-Gwen stay people, not spiders. Everything comes from the file, on your device: nothing is looked up online. A person lying down (a file saved with Z up, say) gets a tip to stand it up first.
- [#304](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/304) **Arms held out are found in more models.** A T-pose whose hands sit a little above the shoulders could have its arms traced down the sides of the body. The arm search now reaches above the shoulder line, and when the arms stretch out sideways the shoulders are placed where the arms leave the body.

![A T-pose recognised from its file name, and a person lying down](docs/screenshots/v9.27-recognise.png)

## v9.26 - 2026-12-16

**Hands that talk: fingers from video.**

### Added
- [#299](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/299) **Hands and fingers from video.** Animate › From a video now reads each hand too: the palm turns and every finger bends the way the person's do, on any skeleton with finger bones (Rig › Person › Fingers, or a Mixamo-style rig). A hand is small in a video of a whole body, so Paradigm cuts a square around each wrist the body reader found, enlarges it and reads the hand close up with Google's MediaPipe Hands (21 points a hand, in 3D). The hand found must sit at that wrist, so a left hand can't land on the right arm. On a squat video the hands were read in 75% and 89% of the frames, and short gaps are filled. Like the body, the video never leaves your device, and hand movements aren't shared. Untick **Read the hands and fingers too** to skip it, since it makes reading slower.

### Fixed
- [#301](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/301) **Video motions no longer tip the head down.** The body reader puts the ears about 20° in front of the shoulders even when someone looks straight ahead, so every motion from a video looked at the floor, and on models where part of the head doesn't follow the Head bone that part was left behind. The head's tilt is now measured from the person's own usual tilt (up to 25° is taken off), and the head can turn at most 60° from the chest. On the reported walking reference, the head now leans about 12° from upright on average, down from about 22°.
- [#300](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/300) **Delete key no longer flickers during playback.** It used to switch on each time the playhead crossed a key. It now stays off the whole time an animation plays, along with its button on the shelf, and says why.

![A squat read from video: the hands hang open, then clasp in front](docs/screenshots/v9.26-hands-from-video.png)

## v9.25 - 2026-12-16

**Turning on the spot, step by step.**

### Fixed
- [#296](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/296) **Feet no longer slide when turning on the spot.** **Turn left**, **Turn right** and **Turn round** used to swivel the whole body about the hips with the feet stuck to the floor, so the feet skated round. Now the feet stay planted and step round in turn: the foot on the side it's turning towards goes first, lifting, swinging round and setting down a little ahead of the body, then the other follows (for a four-legged animal, one diagonal pair and then the other). A quarter turn takes two steps a foot, a half turn four. Between steps a planted foot doesn't move at all, and the legs bend to reach it. Measured on an idle turned a quarter: the feet slid 0.11 of the body's height before, 0.01 now. An animation whose feet already step (a walk in place) keeps its own steps.

![Turning round on the spot, one foot stepping](docs/screenshots/v9.25-turn-steps.png)

## v9.24 - 2026-12-16

**Idle and Jump learn from real people too.**

### Improved
- [#295](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/295) **The motion collection now teaches Idle and Jump**, not just Walk and Run. Every week Paradigm studies the movements people share from their videos. Standing still, it measures how far the weight sits over one leg, how much and how slowly the body sways, how much the knees ease and how far the hips drop. Jumping, it measures how deep the crouch goes, how high and how long the flight lasts, how deep the landing sinks and how far the body leans into the crouch. Once at least three idles (or jumps) are in, the ready-made Idle and Jump move part of the way towards what real people do, with the same safeguards as Walk and Run (at most a quarter of the way at a time, always within sensible limits). A learned jump keeps its timing natural: a shorter flight makes a shorter jump, not a faster one.

![A jump with learned settings, shown with its motion paths](docs/screenshots/v9.24-learned-jump.png)

## v9.23 - 2026-12-16

**Shape the motion by hand: editable curves, natural knees, every path draggable.**

### Added
- [#291](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/291) **Edit the curves.** On the Curves panel the keys are now handles. Drag a key's dot up or down to change that turn (or move) right there, and watch the model follow. Drag it sideways to slide the whole key to another moment (it snaps to frames and stays between its neighbours). Tap a key, then choose how it moves into the next one under **Into next key**: **Straight** (evenly, as before), **Smooth** (eases out and in, like a real body), or **Hold** (stays put, then snaps). **All keys** sets every key at once. The in-betweens are written into the animation, so it plays and exports exactly as you see it. Every change is one undo step.
- [#293](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/293) **Drag any path, not just bones.** Doors, wheels, props: anything a file animates now has a path you can grab. Pull a dot and its position keys change there, easing in on either side just like bones. Under **Every bone and moving part**, a rigged model's animated objects are traced alongside its bones too.

### Improved
- [#292](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/292) **Knees and elbows bend the right way.** Dragging a hand or foot now bends its limb with a proper two-bone reach that keeps the elbow or knee pointing the way it already pointed, so even a big pull keeps the leg looking like a leg.

![Editing curves with smooth and held keys](docs/screenshots/v9.23-edit-curves.png)

## v9.22 - 2026-12-16

**Grab the path, change the move.**

### Added
- [#289](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/289) **Drag a motion path to animate.** Grab any dot on a path and pull it: the body part follows your finger at that moment. Drag the hips and the whole body shifts; drag a hand, foot or any other bone and the limb above it bends to reach. Let go and the pose is keyed there, with the change easing into the moments either side, so even dense animations from files and videos stay smooth with no pops. Choose how far it eases (only that moment, 0.1, 0.25 or 0.5 s) under **Drag**. Each drag is one undo step, and a quick tap still jumps to that moment.
- [#288](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/288) **Motion paths for everything.** **Trace** now offers **Every bone and moving part** as well as hips, hands and feet. Paths also show for animations that came with the file straight away, without opening them for editing first (the first drag or tap opens one for you). In files whose animation moves objects rather than bones, the moving parts are traced. A **Dot size** slider makes the dots bigger or smaller, and they're round now. Paradigm remembers whether paths are on, and these settings, next time.

![Dragging a hand's motion path](docs/screenshots/v9.22-drag-motion-path.png)

## v9.21 - 2026-12-16

**Trace the move: motion paths drawn right in the view.**

### Added
- [#286](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/286) **Motion paths.** Under Animate, turn on **Motion paths** and the route each body part takes through the whole animation is drawn in the view, from where it starts (faint) to where it ends (strong). A dot marks every frame, so close dots show where a move eases in or slows down and wide gaps show where it's fast; bigger dots mark the keys, and a ring shows where it is now. With nothing picked, the hips, hands and feet (an animal's paws) are traced; pick bones in the view to trace those instead, up to eight. **Tap any dot to go straight to that moment** and pose from there. The paths redraw as you key, change the animation or pick other bones, so you can watch an arc smooth out or a foot stop sliding as you work.

![Motion paths for a walk](docs/screenshots/v9.21-motion-path.png)

## v9.20 - 2026-12-16

**See the movement: curves, ghost frames, and every message kept.**

### Added
- [#281](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/281) **Animation curves.** Under Animate, **Curves** opens how a bone turns over the whole animation: x, y and z as red, green and blue curves, the keys as dots, and the playhead as a line. Tick **Position** to see where it moves instead (for the hips, say). The bone that moves most is shown first, or the one picked in the view. Pick any other from the list. Tap or drag along the curves to go to that moment, and the line under them gives the exact values there. A pop shows as a sudden jump, and a hold as a flat stretch.
- [#282](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/282) **Ghost frames** (onion skinning). Turn on **Ghost frames** and see-through copies of the model show a few frames before (blue) and after (green) the moment you're on, fainter the further away they are. You choose how many ghosts (1 to 5 each way) and how many frames apart (1 to 30). They follow every change of time and every new key, pause while playing, and wrap round a looping animation. Each ghost is the real skinned shape at that moment, so the spacing of a movement shows as you pose.
- [#283](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/283) **Message log.** Every message Paradigm shows along the bottom of the view is kept, newest first and timed, to read again after it fades. Open it with **Message log** in Settings (or **Help › Message log** in the Studio desk), **Copy** them all, or **Clear** them. The last 300 are kept on this device, through reloads, and never leave it.

![Curves, ghost frames and the message log](docs/screenshots/v9.20-curves-ghosts-log.png)

## v9.19 - 2026-12-16

**Walk anywhere: curves, circles, a path you draw, turns that carry on.**

### Added
- [#277](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/277) **Follow a path.** Under Animate, pick a path and press **Follow it**: **Curve left or right**, **Circle**, **S-bend**, or **Draw on the floor…** (tap points on the floor from the feet outwards, then press Done). It works with any animation that covers ground: a ready-made walk or run, a motion from a video, a sequence. The ground it covers is laid along the path, so every step stays the same length, and the body turns to face the way it goes.
  - **Never tighter than a body can step round.** A path bends no tighter than a radius of about a leg and a half, so a short walk goes part of the way round a circle instead of spinning. On the test walk, the planted foot slips about 3% of the body's height per step round a 90° curve, and about 1% along a drawn path.
  - **Turn on the spot** (left, right, or all the way round) turns an animation that stays put, easing in and out.
- [#278](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/278) **Sequences that turn.** Each piece carries on facing the way the one before had turned to: a walk round a curve and then a run makes the run carry on round the corner. A turning piece played several times keeps turning from where it got to.
- [#279](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/279) **The gallop leaves the ground.** Wherever no paw is down (the long gathered flight and the short stretched one), the body rises and the lifted paws rise with it, tucked under, instead of reaching down for the ground. On the test dog, all four paws are clear of the ground for a quarter of each stride and rise more than twice as high.
- **Arms for dinosaurs.** Two-legged animals get shoulders, elbows and hands where they have small arms. The arms swing a little against the legs in a walk or run, and ease with the breath at rest. On the test Indominus, 25 joints are fitted, up from 19.

### Fixed
- [#280](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/280) **The Animate panel stays inside its edges.** The list of ready-made animations grew as wide as its longest name (a long motion learned from a video, say), pushing **Make it** off the edge and adding a sideways scrollbar. Now the list shrinks to fit and cuts a long name short with "…", and the other buttons there wrap rather than overflow.

![Following a path](docs/screenshots/v9.19-path.png)

![The gallop's flight](docs/screenshots/v9.19-flight.png)

## v9.18 - 2026-12-15

**Dinosaurs (and birds) get legs, a tail and a walk.**

### Fixed
- [#275](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/275) **Two-legged animals with a tail are recognised.** A dinosaur or a bird is neither a person nor four-legged, so Rig › Recognise automatically gave it a plain chain. Now it's recognised when the body is longer than it is tall, stands on two legs side by side under the middle, clears the ground between them, and reaches out both ways from there: a head one way and a tail the other. It gets a skeleton fitted to its shape: hips, a three-part back, neck, head, a four-part tail, and legs with the knee forwards and the ankle off the ground (these animals stand on their toes). A new **Shape › Animal (two legs and a tail)** choice does the same by hand.
  - **Walk and Run** for them: the body stays level and swings over each planted leg, the tail swings against it, the head bobs, and the paws fold as they lift. **Idle** breathes, shifts its weight and sways its tail slowly. Mirroring and weights work across the body, as for the other animals.
- **A file with several figures side by side is no longer rigged as one.** jwe2_indominus_rex_lux.glb holds two Indominus rexes (brown and grey), and both were rigged as one long object. Now Paradigm says how many figures there are and asks you to click one. It then rigs every part of that one together (the grey one is three parts: body, glow and detail), so none of its parts is left behind when it moves.

![A two-legged dinosaur, recognised and walking](docs/screenshots/v9.18-dinosaur.png)

## v9.17 - 2026-12-15

**Four-legged animals that move like animals.**

### Fixed
- [#273](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/273) **Dogs (and every four-legged animal) rebuilt from how they really move.** Before, the paws swung stiff, the body stayed flat and still, a walk took giant strides, and Run was a trot. Now, from veterinary gait studies, animators' notes on quadrupeds and a slow-motion dog run:
  - **Paws fold.** As a fore paw lifts it folds back at the wrist (up to 120° in a gallop), and a hind paw folds at the hock, then each lands flat. Elbows bend backwards and knees forwards, as a dog's do.
  - **Walk:** one paw at a time in a dog's order (left hind, left fore, right hind, right fore), about two thirds of the stride on the ground, shorter strides, the hips and shoulders rolling over the planted legs, the back bending a little side to side, and the head nodding as each fore paw lands.
  - **Trot (new, animals):** opposite corners together, a little under half the stride on the ground, the back steady and the head level.
  - **Run is now a gallop**, the rotary gallop dogs use: hind, hind, fore, fore. Then comes a gathered flight with the back arched and all four legs under the body, and a push into a stretched-out flight with the back extended. The body rises and falls twice a stride, and the head and tail counter the back.
  - **Idle:** the weight shifts from side to side, the chest breathes, the tail wags (faster, then slower), and the head looks one way and then the other.
- **A video of an animal is no longer read as a broken person.** The movement reader recognises people only. On a dog it guesses, unsure of nearly every point, and the result was nonsense that got kept and shared. Now Paradigm checks how sure the reader is and says it couldn't find a person instead.

![The dog's new gallop and walk](docs/screenshots/v9.17-dog.png)

## v9.16 - 2026-12-15

**Animations that flow into each other, and an Animator that keeps learning.**

### Added
- [#271](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/271) **Sequences.** Under Animate, add animations to a sequence (set how many times each plays) and press **Make the sequence**. They become one animation: Idle, then a walk, then a run, with no cuts.
  - **Each blends into the next.** As one ends the next begins, and for the **Blend** time (0.4 s to start with) every joint eases from one to the other, so the body changes gait instead of snapping.
  - **The ground covered carries on.** A walk picks up from where the one before it stopped, a walk played twice keeps going instead of jumping back, and while one hands over to the next the hips move at a blend of the two speeds. On the test (Idle, Walk forward, Run forward, 13.8 s), the joints never turn faster at a hand-over than within the animations themselves, and the hips never move more than 12% faster.
  - It works with every animation: the ready-made ones, motions learned from videos, and ones that came with the model. The result is ordinary keys, ready to change or export.
- [#270](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/270) **The motion collection teaches the ready-made animations.** Every Monday, a GitHub Action reads the motions people shared from **From a video** and measures each one: how long a stride takes, how long each foot is down, how far the feet travel, how much the hips rise and fall, the arm swing, elbow bend, lean and pelvis turn. It sorts them into walks, runs and idles (a jump or a dance teaches nothing here yet) and takes the median over each kind.
  - When the collection holds at least three of a kind and they disagree with Walk or Run, it moves those settings **part of the way** towards them, never more than a quarter at a time and never outside sensible limits. Then it makes the next version and opens a pull request with a report of every motion and every change, for the maintainer to review.
  - **Corrected for the camera.** One camera squashes depth, so strides and arm swings towards it look shorter. The study was calibrated by filming Paradigm's own Walk (whose settings are known) and measuring it the same way: measured that way, Walk comes back unchanged.
  - The app reads the learned settings from the version it was built with, so old versions never change. Today's settings are the ones above, as nothing has been learned yet ([learned/REPORT.md](learned/REPORT.md)).

![A sequence of Idle, Walk forward and Run forward](docs/screenshots/v9.16-sequence.png)

## v9.15 - 2026-12-15

**The Animator studied real motion capture.**

### Fixed
- [#266](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/266) **Mixamo characters no longer crumple.** Making Run, Idle or Jump on a Mixamo character folded its legs and arms up over its body. Mixamo's FBX files carry an empty copy of every bone, hanging from it with the same name, and keys are matched to bones by name, so each copy's "no turn" landed on the real bone. The copy now gets a name of its own, and ready-made animations, motions from videos and edited animations all play properly on Mixamo characters.
- **Mixamo-style spines get the full upper-body motion.** A spine named Spine, Spine1, Spine2 (no Chest) lost the chest's counter-twist and lean. Its top bone now does the chest's work.

### Changed
- [#268](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/268) **Run, Idle and Jump, tuned from reference motion capture.** Paradigm measured four reference animations (a slow run, a fast run, a standing idle and a jump) the same way as its own on the same skeleton: bounce, sway, lean, how long each foot is down, knee and elbow angles, how the arms are carried, crouch depth and jump height. Then it moved its own toward them:
  - **Run:** more bounce and sway, a real forward lean (about 15°, the references 17–20°), knees kept soft when the foot lands, elbows held higher and opening and closing with each swing (55° of movement, before 8°), and feet down a little longer.
  - **Idle:** six seconds instead of four, knees softly bent (19°, as in the reference), arms a little further from the body, elbows easing with the breath, and hardly any hip turn.
  - **Jump:** a crouch nearly twice as deep, twice the height (0.6 of a leg length), longer in the air, a deeper tuck, and more lean into the take-off and the landing.
  - A dog model was checked too: it is recognised as a four-legged animal, rigged with legs, spine, neck and tail, and walks and idles properly.
  - The references were studied, not added to Paradigm: only the measurements went into the animations.

![The tuned Run and Jump on a Mixamo character](docs/screenshots/v9.15-studied.png)

## v9.14 - 2026-12-15

**Video motions that loop forever and walk somewhere.**

### Added
- [#264](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/264) **Seamless loops.** With **Loop a video's movement** on (the default), Paradigm finds the repeating part of what it read: two moments, at least half a second apart, where the body is in the same pose *and moving the same way*, so a walk joins up left foot to left foot, never left to right. It takes the longest stretch that matches, trims to it and bends the end onto the start a little at a time, so the seam can't be seen (on the test walk, every joint at the end is within 0.1° of the start). Motions with nothing that repeats, like a single jump, play once, and Paradigm says so.
- [#265](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/265) **Walking across the ground.** With **Walks move forward** on, a motion from a video travels, and the ground it covers comes from the feet: while a foot is down it stays where it is and the body moves over it, and in the air it keeps its speed. It works even when the video doesn't show the ground being covered: a treadmill, a walk on the spot, or a camera that follows the person.
  - **Which foot is down** is the one near the ground that's moving backwards under the body (a swinging foot moves forwards), with a little stickiness so it doesn't flicker at the changeover.
  - **It heads the way it faces.** One camera can't judge depth well, so a walk filmed at an angle can come out heading off diagonally. The whole body (feet and all) is turned to face the way it went, so it walks straight and the feet stay planted.
  - **With both on**, the cycle repeats to about 4 seconds of walking forward, one cycle after another with no seams. On the test walk the planted foot's slide fell from 17% of the body's height per step (on the spot) to about 6%.
- The **Walk and Run move forward** option is now **Walks move forward** and covers both the ready-made walks and motions from videos.

![A walk read from a video, looped and walking forward](docs/screenshots/v9.14-walk-forward.png)

## v9.13 - 2026-12-15

**The Animator starts learning from everyone.**

### Added
- [#261](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/261) **Shared motions now reach Paradigm's motion collection.** With **Share what's learned** on, each motion read from a video goes through the motion relay into Paradigm's own collection, where it can teach the ready-made animations how people really move.
  - **Only the movement is sent:** 33 body points per frame, how far the feet leave the ground, and the frame rate. No video, picture, file name or anything about the device.
  - **Nothing is lost offline.** A motion that can't be sent (no connection, or the relay is busy) waits on the device and goes the next time Paradigm opens or the connection comes back. Motions queued in v9.12 are sent the first time v9.13 opens.
  - **Turning Share off stops sending at once**, including anything still waiting.
  - The page's security policy allows only Paradigm's site and this one relay, and the relay accepts only well-formed motions from Paradigm's own site.

## v9.12 - 2026-12-15

**Show it a video, and it moves like that.**

### Added
- [#259](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/259) **Animate from a video.** In Animate, press **From a video…** and choose a clip of a person moving (up to 30 seconds): a dance, a walk, a jump, a wave, a reference you filmed yourself. Paradigm studies it and the skeleton does the same thing.
  - **It reads the whole body in 3D.** Google's MediaPipe Pose finds 33 points on the person in every frame (up to 20 a second), with depth, right here in the browser. The video never leaves your device.
  - **It cleans up what it reads.** Left and right are kept the right way round (pose readers often swap them when someone is side-on), frames where the person was lost are filled in, the jitter is smoothed out, and the whole clip is turned so the person faces forwards, so a walk filmed from the side still walks forwards.
  - **It moves the skeleton the way the body moved.** The pelvis and chest turn and tip as theirs do and the spine shares the turn between them; the head follows the neck; every arm and leg points the way theirs does. The feet stay on the floor, so a crouch lowers the hips, and they leave it in a jump.
  - **It works on any person's skeleton**, whatever its size or proportions and whichever way its bones are named. On the test clips (a walk, a wave and a jump filmed from three-quarters) the hips and spine land within 3 to 8° of the original and the limbs within 4 to 20°, and the jump takes off and lands on the right frames.
  - **Everything it learns is kept.** Each motion goes in **Learned from your videos** at the bottom of the ready-made animations, on this device, ready to put on any other model in one click (**Remove motion** deletes one).
  - **It can help the Animator improve.** With **Share what's learned** on, the movement alone (33 points a frame, no picture, no file name) is queued for Paradigm's motion collection, which will grow the ready-made animations. The collection's relay (`tools/motion-relay`) is ready; until it's switched on, shared motions wait on the device.
  - The pose reader is vendored and pinned like every other library (15 MB, downloaded only the first time a video is read), and the browser checks every file of it before it runs.

![A jump filmed from three-quarters, and the same jump learned from the video](docs/screenshots/v9.12-video-jump.png)

![A wave learned from a video of one model, put on another](docs/screenshots/v9.12-from-video.png)

## v9.11 - 2026-12-15

**Older glTF files open again.**

### Fixed
- [#256](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/256) **Files with specular-glossiness materials open.** Many older glTF and GLB files (from older exporters and plenty of Sketchfab downloads) describe their materials as specular-glossiness (KHR_materials_pbrSpecularGlossiness), which three.js no longer reads, so Paradigm refused them. Each such material is now translated into a modern one:
  - the **diffuse** colour and picture become its colour;
  - the **specular** colour and picture become its specular colour;
  - **glossiness** becomes roughness, worked out pixel by pixel from the specular-glossiness picture (roughness = 1 − glossiness), so it looks the same with either graphics engine.
  - Exports keep the look: a test box exported to GLB came back with its colour, specular and roughness pictures, and USDZ exports too.

## v9.10 - 2026-12-15

**The animator, rebuilt to move like a body.**

### Fixed
- [#255](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/255) **Ready-made animations no longer look mechanical.** Before, every joint swung on its own sine wave at the same moment, feet slid and floated, nothing carried weight, and the two sides moved as mirror images. They're rebuilt on the principles of animation and on how bodies really move:
  - **Feet are placed, not swung.** Each foot follows the path a real foot takes: planted, heel rising as it rolls over the toes, an arc through the air, toes up, heel strike. The legs reach it with IK, so planted feet stay put and knees bend as much as they need to.
  - **The pelvis carries the weight.** It rises over the planted foot and dips after each contact, shifts over the standing leg, drops on the swinging side and twists with the stride, while the chest twists the other way.
  - **Overlap and follow-through:** the arms swing a beat behind the shoulders, the forearms and hands a beat behind the arms, a tail a beat behind each segment before it. The head steadies itself and keeps looking where it's going.
  - **Ease in and out everywhere.** The jump has anticipation (a crouch with the arms swung back), a drive up, a real arc through the air, a squash on landing and a settle. The wave dips before it rises and the hand trails the forearm.
  - **No more mirror-image "twins":** Idle stands with its weight on one leg, breathes, sways in a slow figure of eight and glances to one side; the two arms hang a little differently.
  - Animals get the same treatment: legs by IK, footfalls one at a time in a walk and in diagonal pairs in a trot, the back flexing, the head nodding and the tail following through.
- **Smoother playback:** poses are worked out 30 times a second and kept as keys, so they play the same in every app the animation is exported to.

![A walk and a jump from the side, made in one click](docs/screenshots/v9.10-animator.png)

## v9.09 - 2026-12-15

**Walking somewhere.**

### Added
- [#253](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/253) **Walk and Run can move forward.** Tick **Walk and Run move forward** under the ready-made animations, and Walk makes four steps' worth of walking (4 s) and Run six cycles (about 4 s) that travel across the ground instead of staying on the spot. Each is named "Walk forward" or "Run forward".
  - **The ground covered matches the steps.** Each cycle moves the hips by one stride, worked out from the length of the legs: as the hip passes over a planted foot, it travels twice the leg length times the sine of the swing. On the man in shorts the planted foot stays within 1% of his height of where it landed while he walks over it. He covers 3.1 times his height in 4 seconds, a normal walking pace.
  - **It works for animals too:** each leg of a four-legged animal plants once per cycle, so its stride is worked out per leg.
  - **These play once** rather than looping, because a loop would jump back to the start. Everything else about them is ordinary keys to change.

![The man in shorts walking forward, eight moments of one take](docs/screenshots/v9.09-forward.png)

## v9.08 - 2026-12-15

**Four legs good.**

### Added
- [#252](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/252) **Animals get their own skeleton.** Rig has a new Shape, **Animal (four legs)**, and **Recognise automatically** picks it for a model that's longer than it is tall and stands on four separate legs: two in front, two behind, with nothing under the middle of the belly, a body well off the ground, and a body rather than a board on top. A car, a truck and a table aren't taken for animals.
  - **The body runs along the model's longest side**, and the head is the end that rises higher. The spine goes through the middle of the body from the hips (over the back legs) to the chest (over the front legs), then the neck and head on to the front tip.
  - **A tail** is added when the model reaches well past its back legs.
  - **Each leg** gets a top inside the body, a knee, an ankle and a toe, in the middle of the leg at each height.
  - **Mirror left and right** and the skin weights keep the two sides apart, along whichever way the animal lies.
- **Ready-made animations for animals.** **Idle** breathes, looks around and swishes the tail. **Walk** moves one foot at a time (back, front, other back, other front). **Run** is a trot, with opposite corners together. The back sways, the head bobs and the tail follows. **Sway** works too; Wave and Jump stay for people.

![A box-built dog given an animal's skeleton, then a walk](docs/screenshots/v9.08-animal.png)

## v9.07 - 2026-12-15

**From a skeleton to a walk in one click.**

### Added
- [#250](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/250) **Ready-made animations.** Studio › Animate has a new list above the controls: pick one and press **Make it**.
  - **Idle** (3 s): breathing, a slow look around, and weight shifting from foot to foot.
  - **Walk** (1 s) and **Run** (0.66 s): legs stride with the knees bending as they swing through, feet roll heel to toe, arms swing against the legs, and the hips bob and twist. Both loop seamlessly.
  - **Wave** (2 s): the right hand raised and waving.
  - **Jump** (1.3 s): crouch, swing the arms, take off, land, and stand up again.
  - **Sway** (2 s): a gentle wave down every bone, for any skeleton at all (a tail, a plant, a chain).
- **Each one is fitted to your skeleton.** Paradigm reads which way the model faces (from where the toes point), how big it is, and how its arms rest: a T-pose's or an A-pose's arms are brought down to the sides first. When it crouches, the hips drop by just the amount that keeps the feet on the ground, worked out from the length of the legs. It works with skeletons made in Rig and with imported ones that use the usual bone names (Mixamo's and most game rigs').
- **The result is ordinary keys.** It shows on the timeline and dope sheet like an animation of your own: change a pose, add or delete keys, rename it, and export it with the model.

![A walk and a wave made in one click on a man in an A-pose](docs/screenshots/v9.07-animate.png)

## v9.06 - 2026-12-14

**Hips where hips go.**

### Fixed
- [#248](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/248) **The hips and thigh joints no longer sit at the navel.** The auto rigger looked only at a model's corner points, and plainly built parts such as a pair of shorts have big faces with few corners, so their middle looked empty and the top of the shorts was taken for the gap between the legs. Now:
  - **The whole surface is read**, spread evenly by area, so big faces count as much as detailed ones. This helps every joint the rigger fits, not only the hips.
  - **The crotch is found from underneath:** it's where the surface between the legs faces down (the underside of the body, or of a pair of shorts), so thighs that touch below it can't hide it. A model with no such surface falls back to the gap between the legs.
  - **The hip joints sit above the crotch, as in a body**, about 5% of the height up, with the pelvis just above them; before, they were placed below it. The knees are placed 60% of the way up to the crotch instead of 52%, which put them down the shins.
  - On the man in shorts that showed the problem, the hips moved from 60% of his height (at the navel) to 54% (at the waistband), the thigh joints from 56% to 52% (inside the shorts, at the hip joints) and the knees onto his knees. On a plain box-built figure, the hips moved from 60% to 55%, just above where its legs meet the body at 47%. On the armoured test figure, every joint is now on average 2.5–3% of its height from a hand-made rig, in every pose.

![Before and after on the man in shorts](docs/screenshots/v9.06-hips.png)

## v9.05 - 2026-12-14

**An auto rigger that looks before it places.**

### Improved
- [#246](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/246) **The arms are found wherever they are.** The rigger used to guess the shoulders' height from where the hands were, so a model in an A-pose got its shoulders and elbows at the waist. Now it reads the model:
  - **The neck** is the narrowest part between the head and the body, and **the shoulders** sit where the outline widens sharply below it.
  - **Each arm is traced** from the shoulder to the farthest point of the hand, through the middle of the arm, whether it's held out, angled down or hanging. **The wrist** goes at the narrowest point towards the hand and **the elbow** halfway along, each in the middle of the arm.
  - Measured against a hand-made rig, on a figure in a T-pose and posed with its arms 40° and 70° down: the arm joints are now 2–3% of the body's height from where they should be on average, against 4%, 15% and 11% before (24% at worst).
- **Recognise automatically**, the new first Shape, works out whether the model is a person: one that stands, with two legs and a gap between them, and a head narrower than its shoulders. People get a person's joints; anything else gets a chain along its length. It says which it picked. Person and Chain are still there to choose yourself.

![Before and after on the same figure with its arms held down](docs/screenshots/v9.05-rig.png)

## v9.04 - 2026-12-14

**Joints your size, and a view that lets go.**

### Added
- [#244](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/244) **Joint size.** A new slider in Rig sets how big the joints are drawn, from 20% to 300%. Turn it down to work between fingers or around a face without the joints piling on top of each other; turn it up to find them on a big model. Paradigm remembers your choice, and it never changes the skeleton itself.

### Fixed
- [#243](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/243) **The view no longer keeps turning after you click a joint.** While placing joints, clicking a joint and then clicking off it left the view spinning with the mouse, button or not. Placing joints was keeping the click's release to itself, so the view never heard the button come up. It now always does, and as a safety net the view stops turning whenever the mouse moves with no button held, a touch is cancelled or the window loses focus. Clicking joints, dragging joints, dragging the handles and clicking next to a joint were each followed by a mouse move with no button held, and the view stayed still every time.

![Joints at 40% on a figure in the Studio](docs/screenshots/v9.04-joints.png)

## v9.03 - 2026-12-14

**Make the model's own animations yours.**

### Added
- [#239](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/239) **Edit the animations a model came with.** Studio › Animate now lists every animation in the file, not just the ones made here. Pick one and its keys appear on the timeline and in the dope sheet:
  - **Pose and Key it, delete keys, rename it, change its length**, with undo and redo, like an animation of your own.
  - **It plays exactly as the file has it until you change something.** Keys land on every moment the file keys a bone (or 30 a second for very dense motion capture). On the test triceratops all six animations, converted, match three.js's own player within 0.001, far too little to see.
  - **Nothing else in it is lost.** Scale, shape keys and other objects the animation moves are kept and go out with the edited version.
  - **Every export that carries animation takes the edited one.** An edited triceratops animation came back from GLB with the same length and tracks.

### Fixed
- [#240](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/240) **Models with a skeleton move, scale and frame properly.** Such a model is drawn where its bones are, so moving or scaling the mesh itself did nothing you could see, while its box flew off or grew to many times the model's size. Picking that mesh now picks the group that holds it and its skeleton, so they move together, and the box is worked out from where the vertices really are. On a test figure the box is now within 0.01 of the model's true size and place after a move, a turn and a scale.
- **Scrubbing an animation with scale keys no longer throws the bones apart.** Moving the time in Animate set anything that wasn't a turn as a position; it now sets each key the way the player does.
- [#241](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/241) **Export works when a texture file is missing.** A model opened without its pictures (a .dae without its .jpg) stopped GLB, glTF and USDZ exports with "No valid image data". The missing texture is now left out, and everything else, animation included, is exported.

![Editing the triceratops' own Idle animation in the Studio](docs/screenshots/v9.03-animate.png)

## v9.02 - 2026-12-14

**Nothing on top of anything.**

### Fixed
- [#237](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/237) **The vertex and edge settings no longer slide under the chips.** In the Studio on a computer, turning on Vertices or Edges opened the Vertex size and colour panel with its top tucked under the Faces, Vertices and Edges chips. It now sits neatly under them, wherever they are.
- **Three more overlaps, found by a new check.** Paradigm's audit now hunts for any button covered by something else and any two floating pieces on top of each other, in every workspace, tab and menu, at nine screen sizes. It found, and this fixes:
  - on an iPad held upright, the Lighting presets ran under the Lighting panel; they now stop at its edge and scroll;
  - on a phone held sideways, a tall vertex panel ran over the Studio's tool bar; it now stops above it and scrolls;
  - on phones, the Studio's floating undo and redo peeked out from under the settings sheet; they now step aside while the sheet is up.
- The workspace buttons on the Studio's menu bar fit inside it instead of poking 1 px above the window.

![The vertex settings sitting under the shape chips in the Studio](docs/screenshots/v9.02-overlap.png)

## v9.01 - 2026-12-14

**Paint the skin where it should bend.**

### Added
- [#235](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/235) **Weight painting.** Once a model has a skeleton, press Paint weights (in the Rig tab, its shelf, or Rig › Paint weights) and the model turns into a heat map of the chosen bone's hold on the skin: red moves fully with the bone, blue not at all. Drag over the model to paint:
  - **Add** pulls the skin towards the bone, **Remove** lets it go, and **Smooth** evens out the weights under the brush to soften hard creases.
  - **Brush size and strength** have their own sliders, and a ring on the model shows where the brush will land.
  - **Mirror**: with mirroring on, painting the left forearm paints the right one too (on a test figure, 613 → 877 on the left and 613 → 877 on the right).
  - **Every vertex still adds up to 100%.** Weight taken from one bone goes to the others in proportion, and weight removed goes to the bone's parent, so nothing is left hanging. Out of 19,368 vertices on the test figure, none were off after painting.
  - **Undo and redo** every stroke. Pick another bone under Pose, or by its joint in the view, to paint that one; drag off the model and the view turns as usual.
  - The painted weights go out with GLB, glTF, FBX, Unity, Unreal and Blender exports, and come back exactly when reopened.

  Leave the Rig tab, take a snapshot or save, and the model's own materials come straight back.

![Painting the left forearm's weights on a person model](docs/screenshots/v9.01-paint.png)

## v9.00 - 2026-12-14

**A Studio that feels like home.** On a computer, the Studio now looks and works like the 3D software you already know.

### Changed
- [#233](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/233) **The Studio desk.** Open the Studio on a computer screen and it's laid out the way Maya, Blender and 3ds Max are:
  - **Menu bar** along the top: File, Edit, Create, Select, Modify, Display, Rig, Animate, Render, Windows and Help, with keyboard shortcuts shown and anything you can't use right now greyed out. The workspace switch sits at its right.
  - **Status line**: open, save, undo, redo, snap, world or local handles, and Export.
  - **Shelf**: the Studio's tabs (Scene, Object, Arrange, Optimise, Rig and, new, Animate), each with a row of tool buttons for what that tab does.
  - **Tool box and Outliner** on the left. The Outliner has a search box that opens the tree to whatever matches.
  - **Channel Box** on the right: name, position, rotation and scale of the selection, with the tab's settings below. While you scrub an animation it follows the selected bone.
  - **The viewport** gets its own View, Shading and Show menus, and says which camera you're looking through.
  - **Timeline** along the bottom, with frame numbers, the keys marked, the current frame, start, previous key, play, next key and end, the length, the frame rate and loop. While you animate, a **dope sheet** shows every key and lights up the ones where the selected bone moves. A **help line** says what the current tool does.
  - **Maya keys**: Q select, W move, E rotate, R scale, S keys the pose, comma and full stop step between keys, Space plays.
  
  It's built from the Studio's own controls, moved into place, so everything does exactly what it did; leave the Studio, or make the window narrow, and they go back. Phones and tablets keep the Studio they had.

![The Studio desk while animating a rigged soldier](docs/screenshots/v9.00-studio.png)

## v8.25 - 2026-12-14

**Joints that find their own way.**

### Added
- [#231](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/231) **Joints fitted to the model.** Place joints now looks at the model's own shape: it finds the gap between the thighs for the hips, the middle of each leg for the knees and feet, the furthest-forward point for the toes, arms held out for the shoulders, elbows and hands, and the middle of the head and neck. On a soldier model the joints land inside the legs, at the knees and at the waist, where the plain shape had a leg outside the body. Fit can be turned off for the plain shape.
- **Fingers.** Tick Fingers and each hand gets a thumb and four fingers of three bones each, named as Mixamo names them, so they map onto Unity and Unreal hands. On the soldier, the fingers take over 5,000 vertices from the palm.
- **One joint at a time.** Add a joint puts a new joint after the selected one (halfway to the next, or past the end); Remove joint takes one out and joins its children to its parent. With mirroring on, the other side changes too, and both can be undone. Four legs, wings or a tail on a person start here.

![Joints fitted to a soldier model, with fingers](docs/screenshots/v8.25-fit.png)

## v8.24 - 2026-12-14

**Make it move.**

### Added
- [#229](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/229) **Animate in the Studio.** The Rig tab now has Animate. Choose New, pose the model, and press Key the pose; move along the time strip, pose it again, and key again. Paradigm moves smoothly from key to key, so two or three poses are enough for a wave, a step or a nod. Drag the time to see any moment, jump from key to key, delete a key, Play it (looping if you like), and undo anything. Each key holds the turn of every bone, and the place of the top one, so a character can bob as well as swing its arms. The animation joins the model's own in View › Animation and goes out with GLB, glTF, FBX, Unity, Unreal and Blender exports: on a test figure the arm reads 0°, −30°, −60°, −30° and 0° at each half-second, here and after reopening the GLB and FBX. The Blender check on every push now animates the pole it rigs and checks every export in Blender. That completes the second half of [#99](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/99) (rigging and animating by hand).

![A figure rigged and animated in the Studio, mid-move, with its keys on the time strip](docs/screenshots/v8.24-animate.png)

## v8.23 - 2026-12-14

**Open the download, not the folder.**

### Added
- [#227](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/227) **Open .zip files and Unity packages.** Drop a Sketchfab download, or Paradigm's own glTF, OBJ, Blender, Unreal or detail-level export, straight onto Paradigm: it unpacks on your device and opens the model with its textures, skeleton and animations, as if you'd dropped the folder. Unity packages open the same way. Archives are checked before anything is unpacked: one that would need more than the browser can hold, or holds over 5,000 files, is refused with a message, and an archive inside an archive stays packed. Seven hostile archives (a 4 GB zip bomb, 6,000 entries, noise, a path that climbs out of its folder, a zip inside a zip, and broken Unity packages) are now part of the test on every push. Found by the audit, which tried to reopen every export.
- A folder or archive with a model's own detail levels (name_lod1.glb …) no longer says it holds several models.

![A Sketchfab-style .zip opened in one go, with its textures](docs/screenshots/v8.23-zip.png)

## v8.22 - 2026-12-11

**Big scenes, smoothly.**

### Added
- [#225](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/225) **A lighter start for scenes too heavy for the device.** Past about 8 million triangles on a computer, or 2 million on a phone or tablet, parts far from the camera now start with lighter detail, while close-ups stay sharp. Paradigm says so, and turning off Automatic detail levels in Display gives full detail everywhere. The automatic tuning still adjusts detail as you move, and opening another model goes back to normal.

### Fixed
- [#224](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/224) **Added models get detail levels.** Only the model you opened had automatic detail levels; a big model added in the Studio was always drawn in full. Now each added model gets its own, without restarting the first model's: the Fallen tree added to a scene gets levels for all 35 of its meshes.

### Measured
- Reading glTF in the background (#124) was measured and set aside: on the 2.7 million-triangle Fallen tree, reading the file takes about 0.3 s of the page's time; nearly all the rest is sending it to the graphics card and drawing it, which a background reader can't do.

![The Fallen tree on a touch device, opened with lighter far detail](docs/screenshots/v8.22-heavy.png)

## v8.21 - 2026-12-11

**Open first, count after.**

### Changed
- [#222](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/222) **Big models are ready sooner.** Counting a model's edges and vertices (the chips at the top left) used to be the last step of opening, run in small slices on the page with the progress card up. It now runs in the background reader while you're already looking at the model; the chips show … for a moment, then the numbers. On the 2.7 million-triangle Fallen tree, the model was ready in 19 seconds instead of 47 on the test machine, and the tree FBX in 15 instead of 21. Counts are now exact at every size (very large single meshes used to show an estimate) and match v8.20 on every model tested.
- The Lighting panel no longer promises ray-traced stills on WebGPU as "coming next": they arrived in v6.21.

### Tests
- The Blender check on every push now also rigs a plain pole in the Studio, bends it, and checks that FBX, the Unreal and Unity FBX, USDZ and the Blender scene all arrive bent the same way.
- The storage test fakes a full disk the way a browser reports it, so it no longer depends on timing.

![The Fallen tree opened, with its exact counts](docs/screenshots/v8.21-counts.png)

## v8.20 - 2026-12-11

**Grab a bone and pull.**

### Fixed
- [#221](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/221) **Dragging a bone turns the bone, not the view.** Press on any joint in the Rig tab and drag: after building, the bone swings to point at your pointer, like taking hold of its far end; while placing joints, the joint follows the pointer (and its mirror follows too). Before, the press went to the view, which spun around instead unless you hit the handle's rings exactly. Each drag is one undo step, and dragging anywhere else still turns the view.

## v8.19 - 2026-12-11

**Bones.** The Studio gets a Rig tab: give a still model a skeleton, bend it, and send it to Blender, Unity or Unreal ready to animate.

### Added
- [#219](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/219) **Rig a model in the Studio.** Choose a shape, Person or Chain, and Place joints: Paradigm fits a skeleton's joints to the model (26 for a person, T-pose or arms down; as many as you like along a tail, rope or plant). Drag each joint to where the model bends. With mirroring on, moving a left elbow moves the right one too, and the spine stays in the middle. Build skeleton turns the joints into bones and works out how strongly each bone pulls each vertex, up to four bones per vertex, without one leg pulling the other. Then pick any bone, in the view or from a list, and turn it to see the model bend. Back to the rest pose undoes a pose in one go, and everything (moving joints, building, posing) can be undone. GLB, glTF, FBX, Unity, Unreal and Blender exports carry the skeleton and skin. It's the first half of [#99](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/99): automatic joints and animating come next.
- **Pose any skeleton.** The Rig tab's bone list and the joints in the view work for models that arrive with a skeleton too.

### Fixed
- [#218](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/218) **Exports work again on the development builds.** A slip in v8.17 made every export stop with "Maximum call stack size exceeded". v8.17 and v8.18 were never on the live site.

![A model rigged in the Studio and posed: arm raised, knee bent, with its bones drawn through it](docs/screenshots/v8.19-rig.png)

## v8.18 - 2026-12-11

**Big FBX files, no frozen screen.**

### Added
- [#214](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/214) **FBX files are read in the background.** Until now a big FBX froze Paradigm while it was read: almost 6 seconds for a 2.5 million-triangle tree. Binary FBX now goes to the same background reader as OBJ, STL and PLY, so the view, the progress card and the buttons keep working. The longest pause dropped from 1.2 s to 0.35 s on a truck, from 2.2 s to 0.5 s on the animated Triceratops, and from 5.9 s to 3.7 s on the tree, where what's left is mostly handing it to the graphics card. Everything comes through as before: textures, skeletons, 52 shape keys on a face, animations, cameras and lights, checked against the page reader on six files. ASCII FBX, and any file the background reader can't finish, is read on the page as before.
- [#215](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/215) **The Studio tells you when a scene gets too heavy.** Add model now says when the scene passes about 8 million triangles on a computer or 2 million on a phone or tablet, and points to Optimise › Simplify.
- [#217](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/217) **A storage test on every push.** `tools/storage_test.py` opens a model with the browser's storage full, then blocked, then normal, and checks that it always opens, says why it wasn't saved, and raises no error.

### Fixed
- [#216](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/216) **"Added …" stays on screen.** Adding a model with textures could replace the "Added" message, and its note on unit scaling, with "Opened …".

![The tree FBX and the Triceratops FBX, both read in the background, in one Studio scene](docs/screenshots/v8.18-background-fbx.png)

## v8.17 - 2026-12-11

**A Studio scene that comes alive.**

### Added
- [#210](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/210) **Models you add play their own animations.** Add an animated model with Studio › Add model and it plays its first animation alongside the first model's, following Play, Pause and the speed setting. Video exports animate it too, and its animations go into GLB, glTF, FBX and the Blender export.

### Fixed
- [#211](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/211) **Added models come in at their real size.** STL, OBJ, PLY and 3MF are usually in millimetres, FBX in centimetres, and glTF and the rest in metres. A model added next to one in different units is now scaled to match, and Paradigm says so ("Its file is in millimetres, so it was scaled to match the first model"). Before, a millimetre part beside a model in metres came in 1000 times too big.
- [#212](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/212) **A copy of an animated model is its own model.** Duplicate gave the copy the original's skeleton, so it moved with the original's bones. Now the copy gets its own skeleton and plays the same animation, in step. Copy a single animated mesh without its skeleton and you get a still copy in its current pose, and Paradigm says how to copy it animated.
- [#213](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/213) **Show differences works on animated meshes.** After Simplify or Merge vertices, the red outline of the original now follows the skeleton, so differences show on animated models too.

![Show differences on an animated mesh (left), and a scene with an added animated model, a millimetre STL and an animated copy (right)](docs/screenshots/v8.17-studio.png)

## v8.16 - 2026-12-11

**Every corner checked.** A full audit of v8.15 (every workspace, tab, button, format, export and screen size, in nine viewports) turned up 20 problems. This version fixes all of them, and one more found along the way.

### Fixed: privacy and files
- [#188](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/188) **A glTF opened without its .bin no longer asks the website for it.** The loader requested the missing file from the site Paradigm is served from, which sent its name to the server. Missing files are now never fetched over the network, and Paradigm says plainly which files to open with the model. The hostile-file test now fails if any name from a file reaches the site.
- [#189](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/189) **OBJ, FBX, Unity and Unreal exports are up to 8 times smaller.** JPEG textures were re-saved as PNG: a 2.3 MB model became an 18.4 MB export. Textures that came in as JPEG now go out as JPEG; PNG textures stay PNG. The Alpha Blend test model's OBJ, FBX and Unreal exports went from 18.4 MB to 2.3 MB.
- [#202](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/202) **The same model shows the same vertex and edge counts in every format.** FBX, OBJ and STL store each triangle's corners separately, so the Samba dancer read 165,960 vertices as FBX. Points at the same place now count once: 27,850.

### Fixed: what you see
- [#193](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/193) **White materials keep their shading.** Standard lighting now uses neutral tone mapping, which leaves colours as they are and only rolls off the brightest parts, instead of clipping white to a flat 255.
- [#192](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/192) **Every file you open says so.** Only some formats did; the rest left the previous model's message on screen.
- [#197](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/197) **Format lists are complete again:** STEP, IGES, BREP, VRM, USDA and USDC were missing from messages and the home screen.
- [#198](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/198) **One icon, one meaning.** Inspector › Materials has a material-ball icon, Studio's Object tab a cube, and the Studio workspace its own shapes icon. Each used to share its icon with something else.
- [#199](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/199) **The Triceratops sample has a clean thumbnail.** An old toolbar was baked into it.
- [#203](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/203) **Video sizes say "Rounded to even numbers"** when that's what happened, instead of "Reduced" for a size that went up by a pixel.
- [#204](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/204) **Ray tracing's save button says "Save now"** until the last pass is done, so it's clear the picture is still clearing up.
- [#205](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/205) **Lighting says when an environment has loaded.**
- [#207](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/207) **An "Effects on" chip** appears outside Lighting when bloom, ambient occlusion or other effects are on. Tap it to go straight to Lighting › Render.
- [#208](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/208) **The browser tab shows the right version.** It had said "v6.20" since v6.20. A new check in `tools/verify.py` keeps them in step from now on.

### Fixed: layout, touch and keyboard
- [#190](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/190) **iPad portrait: the panel's close button works again.** The row of faces, vertices and edges pills lay invisibly over it.
- [#191](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/191) **Foldables and landscape phones:** the bottom bars no longer run under the side panel. The Lighting bar shortens its labels so Turntable, Shot and Video all fit, and bars that scroll fade at the edge to show there's more.
- [#201](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/201) **iPad landscape and foldables: "Materials" isn't cut off** in the Inspector's tabs.
- [#206](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/206) **A closed panel can't be reached with Tab** or by screen readers.
- [#200](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/200) **Library:** your saved models come before the samples, Back up and Restore stay together, and the scroll arrows only show when there's more to scroll to.
- [#194](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/194) **Studio actions that need a selection say so.** Duplicate, Group (and their shortcuts) and Put on the ground did nothing with nothing selected. Add collision box now says what it added and how to undo it.
- [#195](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/195) **Escape leaves clean view even while ray tracing.** It used to stop the render instead. The ray-tracing bar is hidden in clean view and comes back when you leave.
- [#196](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/196) **S no longer opens Lighting**: it was left over from when Lighting was called Studio. The shortcut list now includes E, I, Ctrl+S, Ctrl+Z and Esc.

![v8.16 on a foldable: the Lighting bar fits beside the panel, and the Effects on chip in View](docs/screenshots/v8.16-audit.png)

## v8.15 - 2026-12-10

**CAD files and VRM avatars open.** ([#122](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/122))

### Added
- **STEP, IGES and BREP**, the formats CAD programs save. OpenCascade, the engine behind FreeCAD, turns their exact surfaces into triangles in the background, in metres. Assemblies keep their part names and places, and parts and faces keep the colours the file gives them. CAD files are Z-up, so models are stood upright. The reader (7.6 MB) is fetched the first time you open a CAD file, checked against its pinned hash, and closed after each file, so the memory it used comes straight back.
- **VRM avatars** (`.vrm`, VRM 1.0 and 0.x) open like any glTF model, with their skeleton, shape keys and textures. **Model** shows the avatar's details and its terms of use, which the author sets: who may use it, commercial use, violent, sexual, political and antisocial uses, credit, redistribution and changes. VRM 0.x avatars are turned to face the camera.

### Security
- Broken CAD files are refused before OpenCascade reads them ("it isn't a STEP file"); files that pass that first look but can't be read say so. The hostile-file test now also opens noise and cut-off STEP, IGES and BREP files, and VRM avatars whose details are HTML and `javascript:` links: they show as plain text, never as links.

![A STEP assembly with its part colours, and a VRM avatar with its terms of use in Model](docs/screenshots/v8.15-cad-vrm.png)

## v8.14 - 2026-12-10

**Smaller files, lighter on the graphics card.** ([#121](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/121))

### Added
- **Export › 3D model › GLB and glTF can now compress:**
  - **Textures as KTX2** (Basis Universal). They stay compressed on the graphics card: the Mosasaurus's three 2K textures went from about 67 MB of graphics memory to 17 MB, and they show without the pause JPEG and PNG need to decode. "Smallest" (ETC1S) is usually smaller than the JPEGs too (2.9 MB to 2.1 MB here); "Sharpest" (UASTC) is near the original but larger on disk.
  - **Geometry with Meshopt**, lossless and the quickest to open: the Mosasaurus's geometry and animation went from 4.2 MB to 2.0 MB, every point exactly as before.
  - **Geometry with Draco**, the smallest: 3.4 MB to 427 KB. It rounds positions to 1/16,000 of the model's size.
  - After saving, the export window says what each part went from and to.
- **Studio › Optimise › Export compressed…** opens the export with KTX2 and Meshopt chosen.

### Checked
- The Mosasaurus exported with every combination reopens in Paradigm and passes the Khronos glTF Validator with no errors. Meshopt files were decoded with the official meshoptimizer decoder and match the originals exactly; Draco files were decoded with Google's own decoder and match within its rounding, on the samples and on the Khronos Fox, BrainStem, Damaged Helmet and Alpha Blend test models.

![Export › 3D model with KTX2 textures and Meshopt geometry, and what they saved](docs/screenshots/v8.14-compression.png)

## v8.13 - 2026-12-10

**Opened in Blender, for real.**

Until now, Paradigm's exports for Blender, Unity and Unreal were checked by reading them back with three.js. v8.13 opens them in Blender 5.3 itself, and that found four bugs, all fixed.

### Fixed
- [#181](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/181) **Animated models no longer fall apart in Blender's FBX import.** The Mosasaurus came in as a few stretched shards. FBX stores each bone's mesh placement relative to the bone, not the world, and Blender rebuilds bones without the scale that skeletons under a scaled node carry. Now every point of an exported animated model lands exactly where Paradigm shows it (within 0.004% of its size), for FBX, the Unreal Engine export and the FBX inside the Unity package. Checked with the samples and the Khronos Fox, CesiumMan, BrainStem and RiggedFigure, and with the animations playing.
- [#182](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/182) **OBJ, STL, PLY, 3MF and USDZ show animated models as you see them.** They came out in the bind pose (the Mosasaurus stood on its tail at a quarter of its size), and shape keys were ignored.
- [#183](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/183) **The Blender scene matches Paradigm's lighting.** The environment was turned half a turn, and the wrong way when you turned it; the key light came in at 1/683 of its strength. "Match theme" also sends the theme's background colour now.
- [#184](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/184) **The built-in samples export in metres.** Their FBX opened a thousand times too small. The units are now chosen for each model.
- [#185](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/185) **The workspace button has one look in every workspace.** It turned purple in Lighting, Inspect and Studio, which on phones made it look like a second Open button.

### Added
- [#186](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/186) **Exports checked in Blender on every push.** A new check exports the samples and two test models, opens the FBX, Unreal, Unity and USDZ files in Blender and compares every point with the model as shown, runs the Blender scene's setup script, and runs USD's validators on the USDZ.

![The same Mosasaurus FBX in Blender 5.3: v8.12 (left), v8.13 (right)](docs/screenshots/v8.13-blender.png)

![The workspace button in v8.12 and v8.13, on a computer and a phone](docs/screenshots/v8.13-workspace-button.png)

## v8.12 - 2026-12-09

**Long shadows, done right.**

### Fixed
- [#179](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/179) **Low lights no longer chop the shadow off with a straight edge.** The key light's shadow was worked out inside a fixed box around the orbit point. A low light stretches the shadow across the ground, past the end of that box, so it stopped dead in a square edge; for the torus knot that started below about 11°. The box now wraps the model and every stretch of ground its shadow can reach, at any light height, and stays centred on the model when you pan. A bonus: since the box fits the model snugly, shadows are sharper at the same quality setting.

![An 8° key light: v8.11's shadow cut square (top), v8.12's tapering to its natural tip (bottom)](docs/screenshots/v8.12-shadow.png)

## v8.11 - 2026-12-09

**Lighter on memory, smarter about speed.** ([#124](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/124))

### Fixed
- [#177](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/177) **Opening another model now frees all of the old one.** Before, its geometry was freed but its textures, materials and skeletons stayed on the graphics card. Swapping between the Mosasaurus, the fallen tree and the torus left 11 more textures behind every round (14, then 25, then 36). Now the textures, their decoded pictures and the skeletons' bone textures go too, and memory comes back to exactly the same numbers every round.

### Improved
- **Detail that adapts to your device's speed.** While you move the view and frames are slow, the automatic detail levels accept a coarser on-screen error, step by step up to 4×. As soon as frames are quick again they step back toward full detail. Your device's setting is remembered for next time, and exports always use full detail. On the test machine's software renderer, the 2.6-million-triangle fallen tree drew about 42,000 triangles while moving. Performance stats show the current "Detail tolerance" when it's above normal.

## v8.10 - 2026-12-09

**Hostile files, meet the bouncer.** ([#125](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/125))

### Security
- **Every model is checked before it's unpacked.** Paradigm reads the structure of GLB, glTF, FBX, 3MF and USDZ files, and the first bytes of every texture, before any parser runs. It refuses with a plain reason:
  - cut-short or fake headers ("the file is cut short", "it isn't a GLB file")
  - "bombs": tiny compressed data that would unpack to gigabytes ("its geometry would need 24 GB of memory once unpacked")
  - textures too large to decode (a 100,000 × 100,000 picture)
  - absurd scenes: 250,000 objects, objects nested 4,000 deep, or a tree that loops back on itself

  Before, files like these could freeze or crash the tab.
- **A hostile-file test runs on every push.** 25 broken and hostile files, from empty and random to bombs and names written as HTML, are opened in the latest version in Chromium. Each must be refused or opened safely, with the page responsive, no uncaught error and no code from the file running.
- **A tighter content policy.** Inline styles are now forbidden: the page's style sheet is pinned by its fingerprint like the scripts, and its former inline styles became classes. `file:` is gone. Checked with screenshots of every workspace and tab against v8.09: identical, with no policy violations.
- **Every outside request audited.** Paradigm only fetches its own files and reads the ones you open; nothing about your models is sent anywhere. Written up in [SECURITY.md](SECURITY.md).

## v8.09 - 2026-12-09

**Straight into Unity, Unreal Engine and Blender.** ([#150](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/150))

### Added
- **Export › 3D model › "Set up for an app"**: three new targets that arrive ready to use instead of a generic file to fix up.
  - **Unity**: a `.unitypackage`. Import it (Assets › Import Package › Custom Package) and the model comes in with **real Unity materials already wired up**, for URP (Unity 6's default) or the Built-in pipeline. Colour, normal, metal and smoothness, occlusion, emission, cut-out and see-through surfaces are all set, and the textures are repacked the way Unity expects. Detail levels become a **LOD Group** on their own, colliders can be added to every mesh, and animations and shape keys come along.
  - **Unreal Engine**: the model as FBX in **centimetres**, Unreal's unit, so it imports at scale 1.0. It can include **simple collision boxes** (UCX_) that Unreal uses automatically. Detail levels come as separate files, and a short how-to is included.
  - **Blender**: the scene as glTF with the **view's camera and lights**, Principled BSDF materials and animations, plus the environment image. A one-click **setup script** rebuilds Paradigm's world, tone mapping, exposure and Cycles render settings, so pressing F12 renders the same shot.
- **FBX gets shape keys, cameras and lights** ([#123](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/123)): morph targets as blend shapes with their animation, plus the view's camera and lights when asked. A face model with 52 shape keys and their animation came back complete.

### Fixed
- [#176](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/176) Export › 3D model showed the picture's size note ("3731 × 2160 px, PNG…") under its options.

![Export set up for Unity: render pipeline, collision, camera and lights](docs/screenshots/v8.09-engine-export.png)

## v8.08 - 2026-12-09

**No more scrollbars on the tool bar.**

### Fixed
- [#175](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/175) **Hovering a button on the bottom tool bar no longer adds scrollbars to it** (seen on Windows, in Studio). The button's tooltip opened below it, inside the bar, so the bar tried to scroll to show it and the tip was cut off. Tooltips on the bottom bars now open above the button, in full, and the bars never show scrollbars. This covers every workspace's bar.

![The Studio tool bar with the Move tooltip above it](docs/screenshots/v8.08-bar-tooltip.png)

## v8.07 - 2026-12-09

**Undo, one tap away.** ([#172](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/172))

### Added
- **Undo and redo buttons in Studio on phones and tablets**, so a slip of the finger is one tap to take back, without opening the panel:
  - On iPad and phones held sideways they sit at the end of the tool bar.
  - On phones held upright they float at the right edge, just above the tool bar.
  - Each says what it will undo or redo ("Undo Move") and greys out when there's nothing to take back.
  - Computers keep Ctrl+Z and Ctrl+Shift+Z, plus the buttons in the panel.

### Fixed
- [#173](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/173) The Studio tool bar was wider than an upright iPhone, so it scrolled sideways and hid the Select tool off the edge. It's a little tighter now and fits, even on iPhone SE.

![Undo and redo on iPhone 13 and iPhone SE held upright (top) and on a phone held sideways (bottom)](docs/screenshots/v8.07-undo-redo.png)

## v8.06 - 2026-12-09

**The frozen-view mystery, solved.** ([#164](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/164))

### Fixed
- [#164](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/164) **The view no longer freezes on WebGPU with global illumination or reflections on**, and ray-traced stills start again in those scenes. The error message added in v8.00 caught the culprit in the act:
  - When frames got slow, Paradigm drew the scene for the effects at 80% size.
  - The anti-aliasing that comes with those two effects kept copying the scene's depth at full size.
  - WebGPU refused the copy, and every frame after it, so the view stayed on its last picture (often the previous model) and the ray tracer sat at "0 of 256".

  With either effect on, the scene is now always drawn at full size. Reproduced with the exact error from the report, and confirmed gone.
- [#171](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/171) **FBX: leaves and other cut-out materials keep their cut-out.** The colour texture is now also linked as the transparency map, as Blender's own exporter does, so leaf cards don't come out as solid squares in Blender, Maya or Unity. (Every texture was already in the file; Blender's Solid view just shows base colours, so switch to Material Preview to see them.)
- [#168](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/168) **The header fits on laptops and tablets.** At 1024 pixels wide the Library, Shot, Full screen and Panel buttons were pushed off the right edge, and at 1280 "X-ray" broke onto two lines. Below 1440 pixels the workspaces you're not in show just their icons (the one you're in keeps its name), and below 1120 all of them do.
- [#169](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/169) The "Materials" tab label in the Inspector was cut off on iPad in portrait.
- [#170](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/170) Messages were hidden behind the ray-tracing bar while a still rendered; they now appear above it.

![The header at 1280 (top) and 1024 pixels wide, with every button on screen](docs/screenshots/v8.06-header.png)

## v8.05 - 2026-12-09

**FBX, now with skeletons and animation.** ([#123](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/123))

### Added
- **FBX export carries skinned (animated) meshes and their animations**:
  - the skeleton as FBX bones (LimbNodes)
  - each mesh's skin weights, one cluster per bone, plus a bind pose
  - **every animation clip** as its own take, with moves, rotations and scales on each bone and object
- Rotations are written as XYZ Euler angles, FBX's default, kept continuous so they don't spin the long way round. Smooth (cubic) glTF animation is sampled at 30 fps.
- Tested by exporting the animated samples and reading them back with three.js's FBX reader:
  - The Triceratops kept its 29,160 triangles, 140 bones and all **6 animations**, with matching lengths and track counts.
  - The Mosasaurus kept its 67,434 triangles, its textures and its 13.2-second swim.
  - Both stand the same way up and move the same way.

![Triceratops: original (left) and reloaded from Paradigm's FBX (right)](docs/screenshots/v8.05-fbx-animated.png)

## v8.04 - 2026-12-09

**FBX export.** Paradigm's own FBX writer ([#123](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/123)).

### Added
- **FBX** in Export › 3D model, for Unity, Unreal Engine, Blender and Maya. three.js has no FBX writer, so Paradigm has its own.
  - It writes binary FBX 7.4, the version every one of those reads (Blender doesn't read text FBX).
  - The object tree, with each object's own move, rotation and scale. Hidden objects stay hidden.
  - Meshes with normals, two UV sets and vertex colours, and several materials per mesh.
  - Materials as Phong (FBX has no PBR): colour, emission, specular from metalness, shininess from roughness, opacity and reflection.
  - Textures embedded in the file as PNG (colour, normal, emissive, opacity, bump, roughness, metalness, ambient occlusion), so it's one file to move around.
  - The model's units, so Unity and Unreal import it at the right size: metres by default, or centimetres, millimetres or inches.
- Works with the export choices: the selection only, lighter detail levels, and a texture size cap.
- Tested by exporting the 3MF truck and reading it back with three.js's FBX reader: 40 meshes, 205,310 triangles, 31 materials and 24 textures, all identical, at the same size.

![The truck: original (left) and reloaded from Paradigm's FBX (right)](docs/screenshots/v8.04-fbx-static.png)

## v8.03 - 2026-12-09

**Projects remember your whole scene, and your favourite angles.** ([#120](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/120))

### Added
- **Saved views** (View › Camera): **Save this view** keeps the camera, lens and Persp or Ortho with a name. Tap one to fly there, double-click to rename. They're saved in projects.
- **Projects keep the Studio's work.** When the scene has been edited (models added, objects moved, grouped, deleted or optimised), Save project stores the scene itself as one GLB inside the .paradigm file, with hidden and locked objects marked. Reopening it brings everything back as you left it, alongside the camera, lighting and settings.
  - Tested by editing the 3MF truck (simplified, merged, flipped, baked, a collision box added, one part hidden and one locked), saving, reloading and reopening: the scene, the hidden part, the locked part and two saved views all came back.

## v8.02 - 2026-12-09

**Export exactly what you need.** Model export, finished ([#123](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/123)).

### Added
- **Export the selection only**: pick objects in the Studio, then choose Export › Selected objects. They keep their place in the scene.
- **glTF and OBJ as a ZIP of separate files**: glTF as .gltf + .bin + texture images; **OBJ with its MTL materials** (colours, shininess, opacity, emission) and texture images (colour, normal, roughness, metalness, opacity, emissive, bump).
- **Detail levels**: add two (50% and 25%) or three (also 10%) lighter versions next to the model, made with the same simplifier as the Studio, for games and the web. On the truck: 14.1 MB, 2.7 MB and 1.4 MB.
- Exports always use the current geometry, including any Studio edits and optimisations.
- FBX export isn't available (three.js has no FBX writer); GLB is the best choice for Unity, Unreal and Blender.

![Export options](docs/screenshots/v8.02-export.png)

## v8.01 - 2026-12-09

**Repair and slim down, and see the difference first.** Editing and optimisation ([#121](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/121)).

### Added
- **Optimise** in the Studio works on the selection, or on everything when nothing is selected:
  - **Simplify**, keeping a share of the triangles (5% to 95%). On the truck, 50% took it from 205,310 to 100,665 triangles, and only the vertices still in use are kept.
  - **Merge vertices** that are identical or closer than a distance you choose: 615,930 to 484,738 vertices on the truck.
  - **Recalculate normals**, **Flip faces**, **Re-centre pivot**, **Apply transforms**, **Add collision box**, and **Shrink textures** to 4096 to 512 px (kept in exports, unlike View's Texture size limit).
- **Before and after**: Simplify and Merge show the original and the result side by side, with the same camera, and the triangle or vertex counts with the percentage saved. **Show differences** tints, in red, where the original sticks out from the result. Keep or Discard.
- Everything is undoable. Multi-material meshes keep their materials, and animated meshes keep their skin.

![Before and after a simplify](docs/screenshots/v8.01-compare.png)

## v8.00 - 2026-12-09

**Welcome to the Studio.** A fourth workspace for arranging and editing what you open ([#101](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/101)).

### Added
- **Studio** (the move icon, or press E):
  - **Scene**: an outliner of every object as a tree, with show/hide and lock on each row. Double-click to rename. **Add model** brings another model into the scene, standing on the ground beside what's there.
  - **Select** by tapping in the view or in Scene. Tap again for the part it belongs to. Shift adds to the selection.
  - **Move, rotate and scale handles** (three.js's TransformControls), in world or local space, for one object or several at once. Exact values can be typed into **Position, Rotation and Scale**.
  - **Hide, Isolate, Lock, Duplicate, Group, Ungroup, Select parent, Focus, Reset transform, Delete**.
  - **Arrange**: put the selection on the ground, align objects by their min edge, centre or max edge on X, Y or Z, and **snap** moves, rotations and scaling to steps.
  - **Undo and redo** for everything (Ctrl+Z, Ctrl+Shift+Z), plus Delete, Ctrl+D (duplicate), Ctrl+G (group), F (focus), H (hide), X (world or local) and Esc (clear the selection).
- Edits change the objects themselves, so Export and project files carry them.
- **Graphics problems are reported** ([#164](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/164)): if drawing fails, the WebGPU device reports an error, or the graphics card stops, Paradigm now says so, with the reason, instead of leaving a frozen picture.

### Fixed
- **Ray-traced stills never started on animated models** ([#165](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/165)). They stayed on "Preparing the scene…". Paradigm's own notes on objects are now kept out of copies and exports, and a still that can't start closes its bar and says why.

![The Studio](docs/screenshots/v8.00-studio.png)

## v7.12 - 2026-12-08

**No more freezes in the Inspector.** ([#161](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/161))

### Fixed
- **The viewport froze when switching to the Inspector**, for a second on a small model and several on a big one. Every time the checks finished, Paradigm redrew the UV map and rebuilt the texture and material lists, even with those tabs closed. Now each is built only when its tab is open, and the UV map is drawn a slice at a time so it never holds up the page. In a test, switching into the Inspector went from a 1.3-second stall to none.
- **Exporting a picture could leave the view at the wrong size.** v7.09's resolution while moving could change the canvas while Export was rendering; it now waits.
- The UV tab's object list no longer runs off the edge of the panel with long names.

## v7.11 - 2026-12-08

**Tidier on phones, clearer everywhere.**

### Changed
- **The Export button has an export icon** (a box with an arrow leaving it) instead of a camera, and its description now covers everything it does: "Export an image, turntable video or 3D model".
- **Phones have far fewer buttons** ([#160](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/160)):
  - one **workspace button** shows the workspace you're in (View, Lighting or Inspect) and opens a small menu to switch
  - **Library** is in the Open menu in landscape too, like in portrait
  - **Persp and Ortho** are one toggle
  - the views use short names (Fr, Bk, L, R, Top, Bot, Iso) on every phone, so the view bar fits without scrolling on an iPhone 13
  - the model's name now has room in the header, even on an iPhone SE
- The Inspector's texture tab reads **Textures**, and tab labels are a little smaller on small screens, so none are cut off.
- The View workspace button has an eye icon, like the others.

### Fixed
- **Long tooltips in the panel were cut off** ([#159](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/159)). They now wrap within the panel.

![Phone header and the workspace menu](docs/screenshots/v7.11-phone.png)

![A wrapped tooltip in the Inspector](docs/screenshots/v7.11-tooltips.png)

## v7.10 - 2026-12-08

**Ray-traced stills, any size, any background.** ([#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116))

### Added
- **Size** for ray-traced stills (Studio › Render): Screen, Full HD 1080p, QHD 1440p, 4K 2160p, or **Export settings** (the exact image size and shape chosen in Export).
  - Full HD, QHD and 4K set the short side and keep the view's shape, or the Studio frame's shape when one is set.
  - While it renders, the view shows the whole picture at its real shape, and the bar shows the size (for example "1895 × 1080").
  - A narrower picture than the view widens the lens so nothing is cut off at the sides, as Export does.
  - Anything bigger than the device can draw is scaled down to fit, and the bar says so.
- **Transparent background** for ray-traced stills. The PNG keeps only the model, ready for a slide, a page or another picture. A checkerboard shows through while it renders. Ground shadows aren't included.
- Both choices are remembered on this device and saved in .paradigm projects.
- Tested with WebGL: a 64-sample still at 1895 × 1080 with a transparent background (fully transparent around the model), and a 720 × 720 square from Export settings. The view went back to normal afterwards.

![A 1080p ray-traced still rendering with a transparent background](docs/screenshots/v7.10-raytrace-size.png)

![The saved PNG on a checkerboard](docs/screenshots/v7.10-raytrace-transparent.png)

## v7.09 - 2026-12-08

**Smoother on every device.** Performance ([#124](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/124)).

### Added
- **Resolution while moving** (View › Display): while you orbit, zoom or pan, Paradigm can draw at a lower resolution so the view keeps up, then sharpens it as soon as you stop.
  - **Lower when slow** (the default) only drops it when frames start taking too long: to 70%, or 50% if it's very slow.
  - **Always lower** drops it to 50% for every move. **Always full** never changes it.
  - "Stopped" means nothing visibly moving, so the slow glide at the end of a drag doesn't keep the view soft.
- **Texture size limit** (View › Display): shrink big textures to 4096, 2048, 1024 or 512 px to save graphics memory on phones and older computers. Paradigm tells you how much it saved, and the limit is remembered for the next model.
  - On the Mosasaurus, 512 px takes its textures from 66.9 MB to 4.2 MB.
  - **Exports always use the full-size textures.** Paradigm swaps them back while it writes the file.
  - Compressed (KTX2) textures are left as they are, since they're already small on the graphics card.
- **Texture memory** in Performance stats now counts every texture a material uses (clearcoat, sheen, transmission, specular and more), not only the common maps, and counts a texture shared by several materials once.
- The texture limit is saved in .paradigm projects.

### Fixed
- **After saving an export, the header's Open button read "Open GLB"** and the saved file's Open button did nothing ([#157](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/157)), since v6.14.

![Texture size limit and resolution while moving](docs/screenshots/v7.09-performance.png)

## v7.08 - 2026-12-08

**Pick up exactly where you left off.** .paradigm project files ([#120](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/120)).

### Added
- **Save project…** in the Open menu (or **Ctrl+S** / **Cmd+S**) saves one `.paradigm` file holding:
  - the **model's own files**, with the textures, MTL and BIN files that came with it
  - the **camera**: position, target, Persp or Ortho, focal length
  - the **lighting**: the whole Studio setup, environment, background and effects
  - **material changes**: colour, roughness, metalness, opacity, emission, normal strength and more, for every material
  - which **objects are shown**, and the view mode (Solid, Wire, X-ray, Normals)
  - the **measurement** on screen
  - **animation**: which clip, its speed, frame rate, where it is and whether it's paused
  - **display settings**: turntable, grid, axes, bounding box, cross-section and more
  - **export settings**: image, video, 3D model and batch export choices
- **Open a project** like any model: with Open, by dropping it, or with Open a folder. Everything comes back as it was.
- A project is a plain ZIP with a `project.json` inside, so it can be backed up, moved to another computer or looked into.
- **Safe to open:** a project is treated as untrusted, like any model. Every value in `project.json` is checked against what Paradigm expects (type, shape and size), only known settings are applied, file names can't point outside the project, and nothing in it is ever run.
- Tested by changing a dozen settings on the Mosasaurus, saving, reloading Paradigm and opening the project: every one came back the same.

### Fixed
- **The Persp button wasn't highlighted after switching back from Ortho** ([#156](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/156)), since v1.02.

![A project reopened with its measurement, materials and camera](docs/screenshots/v7.08-project.png)

## v7.07 - 2026-12-08

**Open more, drop whole folders.** More formats and folder import ([#122](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/122)).

### Added
- **Three new formats**, read by three.js's own r187 loaders and fetched only the first time you open one:
  - **3MF**, the 3D-printing format, with its colours and textures. It's stood upright, since 3MF files lie on the print bed (Z up).
  - **DAE (COLLADA)**, with its skeletons, animations and textures. Z-up files are turned upright.
  - **USDZ, USDA and USDC** (Universal Scene Description), including the textures packed inside a USDZ.
- **Open a folder…** in the Open menu picks a whole folder, and dropping a folder works as before. Paradigm finds the model in it and the textures, MTL and BIN files it needs.
  - If the folder has several models, the main one is chosen: the most capable format (GLB first), and of those the biggest file, so a low-detail or collision copy isn't picked. Paradigm tells you it opened that one.
  - Textures are now also found when the name matches but the type doesn't, for example a model asking for `body.tga` when the folder has `body.png`.
- Tested on three.js's sample models: the 3MF truck (205,310 triangles, 24 textures), the animated COLLADA Stormtrooper dropped as a folder (texture found, animation playing), the COLLADA elf folder (4 textures found) and a USDZ (its packed texture read).

### Fixed
- Skinned models from the new loaders are measured in their posed shape, so the view frames them properly instead of zooming in on their feet.

![A 3MF truck](docs/screenshots/v7.07-formats.png)

![The COLLADA Stormtrooper, opened as a folder](docs/screenshots/v7.07-collada-folder.png)

## v7.06 - 2026-12-08

**Take your models anywhere.** Model export ([#123](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/123)).

### Added
- **A 3D model tab in Export** (the camera button). Save the open model as:
  - **GLB** (recommended) or **glTF**: everything, with materials, textures, skeletons and animations, for Blender, Unity, Unreal, three.js and most viewers.
  - **OBJ**: shapes and texture coordinates.
  - **STL**: for slicers.
  - **3MF**: for 3D printing, with a colour per material.
  - **PLY**: shapes, normals and vertex colours.
  - **USDZ**: for AR Quick Look on iPhone and iPad.
- The model goes out in its **own units and position** (not the fitted view), at **full detail** (never a simplified level), with its materials as they are now, including any changes made in Paradigm. Paradigm's overlays and Inspector highlights are left out.
- STL and 3MF are written in millimetres, so you pick the model's units (metres are preselected for glTF and FBX). For glTF and USDZ you can cap the texture size, and for glTF you can leave the animations out.
- The file name starts from the model's name, and it saves wherever you've chosen in Save to, like images and videos.
- Tested on the animated Mosasaurus: every format holds exactly its 67,434 triangles, and GLB and glTF keep its animation, skeletons and textures.
- three.js's own exporters (GLTFExporter, OBJExporter, STLExporter, PLYExporter and USDZExporter from r187) are vendored unchanged, pinned and checked against the official release like the rest of three.js. The 3MF writer is Paradigm's own.

![Exporting a 3D model](docs/screenshots/v7.06-export-model.png)

## v7.05 - 2026-12-08

**A Library that keeps up with you.** Proper asset management ([#119](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/119)).

### Added
- **Search** saved models by name, tags, notes or collection, **filter** by format or collection (Favourites included), and **sort** by recently opened, name, file size or triangle count. The sort is remembered.
- **Details for every model** (the … button on its card):
  - rename it (the file name is kept)
  - put it in a collection
  - add tags and notes
  - mark it as a favourite (or tap the star on the card)
  - see its file, format, size (and any files kept alongside), triangles, when it was saved and last opened
  - delete it
- **More thumbnails:** add the current view as a thumbnail (up to six) and pick which one the card shows.
- **Duplicates** are marked: the same model saved more than once with different files alongside it gets a Duplicate badge and a note in its details.
- **Select** several models and delete them together.
- **Storage use:** how much this browser lets Paradigm store and how much is used.
- **Back up and Restore:** download the whole Library (models, files kept alongside, thumbnails, names, tags, notes, collections and favourites) as one .zip, and add it back on this or another device; models already there are skipped.
- The cards are drawn from small records kept with the details, so searching and filtering never read the models themselves, however big the Library gets.

![A model's details in the Library](docs/screenshots/v7.05-library.png)

## v7.04 - 2026-12-08

**The full model check-up.** The last model checks from [#8](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/8).

### Added
- **Duplicate faces:** triangles sitting exactly on top of another one with the same three corners. They make the surface flicker (z-fighting) and get counted twice. Highlighted in pink.
- **Broken normals:** vertex normals that are zero, not a number, or far from one unit long, so the lighting there is black or wrong. Shown as dots.
- **Objects without normals:** they're shaded flat, so smooth surfaces look faceted.
- **Normal maps without tangents** (for information): objects with a normal map but no stored tangents. Paradigm works them out as it draws, but some bakers expect the stored ones.
- **Triangle pairs that could be quads** (for information): neighbouring triangles that lie flat together and make a convex four-sided shape. Useful if you take the model back into a modelling tool. Pairs are matched across their longest shared edge first, so a triangulated grid comes back as its quads.
- Information rows are shown in grey and don't count as problems in the summary. The objects list now also notes missing normals and duplicate faces.

![The new checks on a broken box](docs/screenshots/v7.04-checks.png)

## v7.03 - 2026-12-08

**Every texture and material, laid bare.** ([#9](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/9))

### Added
- **Texture maps** in the Inspector: every texture the model uses, once each, largest first, with a thumbnail. Tap one for:
  - resolution (and whether it's a power of two)
  - format (PNG, JPEG, WebP, KTX2…)
  - colour space and bit depth
  - what it's used for, and which materials and how many objects use it
  - transparency, measured from its pixels
  - file size (for glTF files, read from the file itself) and graphics memory
  - wrapping, tiling and mipmaps
- It warns about the classic mistakes: an sRGB normal or roughness map, which reads wrong, and a linear colour map, which looks washed out. The summary gives the total graphics memory and file size (7 textures, 25.1 MB in memory and 4.3 MB in the file for the Fallen curved tree).
- **Materials** in the Inspector: every material, with a colour swatch, its type and how many objects use it, and all its settings: colour, metalness, roughness, emissive, opacity and blending, sides, normal strength, ambient occlusion, reflections, and the physical extras (clearcoat, sheen, transmission, index of refraction, specular, iridescence, anisotropy, dispersion) plus the maps it uses. Materials changed in Paradigm say so.

![Texture maps in the Inspector](docs/screenshots/v7.03-textures.png)

## v7.02 - 2026-12-08

**UV inspection.** The Inspector learns textures' first language ([#9](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/9)).

### Added
- **A UVs tab in the Inspector.**
  - **The UV map** of any object, drawn flat and tile by tile (1001 is the first UDIM tile), with stretched triangles filled red and overlapping ones blue.
  - **A checkerboard preview** that wraps the whole model in a labelled, coloured grid through the UV channel you choose, so squashed, stretched or unevenly sized squares show exactly where a texture will look wrong.
  - **Stretched UVs:** triangles whose texture is squashed or stretched compared with what's usual for their object (more than 2.5 times more lopsided, or 4 times larger or smaller), or collapsed to nothing. An object mapped evenly but not square, like a tube with a repeating texture, isn't flagged.
  - **Overlapping UVs:** triangles that share the same part of the texture with others. Often on purpose for mirrored or repeated parts, but a problem for baked lighting and texture painting. Triangles whose UVs span more than a tile (repeating textures) are left out.
  - **UV channels, UDIM tiles in use, and which texture reads which channel** (Base colour → UV0, Normal → UV0…).
- Both checks can be highlighted on the model, like the other checks, and count towards the Inspector's summary.

![UV inspection on the Fallen curved tree](docs/screenshots/v7.02-uvs.png)

## v7.01 - 2026-12-08

**See where the triangles are.** The density heat map ([#8](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/8)).

### Added
- **Density heat map** in the Inspector's new **Density** tab. Turn it on and the model is coloured by how small its triangles are: blue where they're large, through green and yellow, to red where they're packed tightly. The scale is set by the model's own range (from the 2nd to the 98th percentile), so one stray triangle doesn't wash everything out, and the panel tells you how much smaller the red end is than the blue end. Over-detailed parts, detail that will never show, and areas that need simplifying stand out at a glance.
- **Densest objects.** The five objects with the most triangles for their surface area, compared with the model's average (on the Fallen curved tree, one object is 10× the average).
- The heat map uses each object's own vertices and triangles at full detail, takes about a second on the 2.7-million-triangle Fallen curved tree, and turns off when you leave the Inspector.

![The density heat map on the Fallen curved tree](docs/screenshots/v7.01-density.png)

## v7.00 - 2026-12-07

**Meet the Inspector.** Paradigm's third workspace, and the start of v7 ([#8](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/8)).

### Added
- **The Inspector.** A new **Inspect** button sits next to View and Lighting (or press **I**). It checks every object in the model, exactly, from its own triangles:
  - **Open edges:** holes and open borders.
  - **Non-manifold edges:** three or more faces sharing one edge.
  - **Flipped faces:** faces turned the wrong way from their neighbours.
  - **Degenerate triangles:** triangles with no area.
  - **Duplicate vertices:** identical in position, normal and UV.
  - **Small loose pieces:** stray bits under 2% of their object.
  - **Objects without UVs.**
- **A clear verdict.** "No problems found", or how many checks found something, and whether the model is **watertight**: closed and consistent, ready for 3D printing.
- **See it on the model.** Tick a check and everything it found lights up in that check's colour, through the surface: orange lines for holes, red for flipped faces, coloured dots for the rest. Highlights show only while you're in the Inspector.
- **Objects.** Every object's share of the model's triangles, with its problems listed underneath, so the heavy or broken parts stand out.
- **Fast and in the background.** The checks run in their own background worker, so the view stays smooth. The Dense tree (5M triangles, 79 objects) takes about 20 s on the build machine; most models take a moment. Vertices in exactly the same place count as joined, so split normals and UV seams aren't reported as holes.

### Fixed
- [#153](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/153) **Triangles in the performance stats** now counts what's drawn for the view, so it matches the model's face count when nothing is simplified (2,667,252 on the Fallen curved tree, where it showed 12,276,632 on WebGPU). The extra passes that draw the model again (the key light's shadow, the contact shadow, effects) are shown separately as **All passes**.

![The Inspector on a deliberately broken box](docs/screenshots/v7.00-inspector.png)

![The Inspector on a phone, portrait and landscape](docs/screenshots/v7.00-inspector-phone.png)

## v6.25 - 2026-12-07

**Sharp leaves up close.** The last part of detail levels ([#57](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/57)).

### Improved
- **Close-ups of models made of many overlapping meshes.** Some models come as many meshes whose triangles are spread through the same space. The Dense and Extreme trees deal their leaves out to chunks across the whole crown, and exporters often cut big models into pieces by vertex count instead of by place. Each chunk then chose one level of detail for the whole crown, so in a close-up the leaves right in front of the camera could be drawn simplified into angular blobs, or, from inside the crown, every chunk was drawn in full.
- Paradigm now regroups those meshes into compact parts by place before showing the model. Each separate piece, like a leaf or a bolt, is kept whole, and the vertex data is copied as is, so the model looks exactly the same. Each part then picks its own detail, so nearby leaves are drawn in full and distant ones simplified.
- On the Dense tree (5M triangles), a close-up from the edge of the crown now draws the nearest leaves in their real shape, with about the same triangle count (1.7M instead of 1.25M blobby ones). From inside the crown, it draws 2.3M triangles instead of 4.4M.
- It only applies to meshes that share a material and overlap. Parts stay within the same 16-bit limit as their sources, so memory doesn't grow. Animated models aren't changed, and models whose meshes don't overlap (like the Fallen curved tree) are left exactly as they are.

![Close-up of the Dense tree: v6.24 (left) drew the nearest leaves simplified; v6.25 (right) draws them in full](docs/screenshots/v6.25-close-up-leaves.png)

## v6.24 - 2026-12-07

**Dense models reopen instantly.** Stage 3 of detail levels ([#57](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/57)).

### Added
- **Detail levels are kept in the Library.** The simplified versions Paradigm builds for dense models (from 300,000 triangles), and the detail clusters for huge meshes, are now saved alongside the model. Reopen it from the Library, or open the same file again, and they're read back in milliseconds instead of being rebuilt. On the 2.7-million-triangle Fallen curved tree, building them took 12 seconds; reading them back takes 18 ms, so the view is light and fast as soon as the model appears.
- They're matched to the exact file by its SHA-256 fingerprint (the same one the Library uses) and checked against the model's meshes before use, so a different file never picks up the wrong levels. Deleting a model from the Library, or clearing the Library, deletes its levels too. For the Fallen curved tree they take 5.2 MB.

![The Fallen curved tree reopened from the Library: 1.1M of 2.67M triangles drawn](docs/screenshots/v6.24-cached-levels.png)

## v6.23 - 2026-12-07

**WebGPU is now the default.** The final step of the WebGPU plan ([#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138)).

### Changed
- **Paradigm starts on WebGPU wherever your browser has it**: Chrome and Edge on computers and Android, and Safari on iPhone, iPad and Mac with WebGPU. That turns on everything built for it in v6.16 to v6.21: the faster renderer, live global illumination and reflections, and ray-traced stills on compute shaders. Where WebGPU isn't available or can't start, Paradigm quietly uses WebGL as before.
- **Your choice is kept.** If you picked an engine in Settings › Graphics engine, Paradigm keeps using it. WebGPU is no longer marked beta.

### Added
- **UDIM tiles on WebGPU.** Texture sets with UDIM tiles (name.1001.png, name.1002.png…) now land on the right tiles on WebGPU too, so UDIM no longer needs WebGL.

![Settings with WebGPU as the graphics engine](docs/screenshots/v6.23-webgpu-default.png)

## v6.22 - 2026-12-07

**Bigger renders, tidier text.**

### Added
- [#147](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/147) **More samples for ray-traced stills: 2,048, 4,096, or any number up to 65,536 with Custom.** More samples means less grain, so very bright or glossy scenes can be rendered completely clean. Paradigm remembers your choice on this device.

### Fixed
- [#146](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/146) **Text sizes on iPhone in landscape.** Safari was enlarging long notes and some headings in the panels, so they came out much bigger than the controls next to them. Every text now keeps the size it was designed at.

![Custom samples for a ray-traced still](docs/screenshots/v6.22-samples.png)

## v6.21 - 2026-12-07

**Ray-traced stills on WebGPU.** Step 4 of the WebGPU plan ([#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138)).

### Added
- **Render a ray-traced still now works on the WebGPU engine.** It uses three-gpu-pathtracer's new WebGPU path tracer, which runs on compute shaders, so you get the same true soft shadows, reflections and light bouncing between surfaces as on WebGL, without switching engines. While the tracer gets ready, the bar shows "Preparing the scene" and "Compiling the ray tracer". The tracer counts samples per pixel and stops by itself at the number you chose. Save reads the picture back from the graphics card at the size of the view, cropped to the Present frame as before.
- three-gpu-pathtracer 0.0.30 and three-mesh-bvh 0.10.0 are vendored, pinned in the import map and checked against their official tags like every other library. They're mapped only for the WebGPU tracer (in an import-map scope), so the WebGL tracer keeps three-gpu-pathtracer 0.0.28 and three-mesh-bvh 0.9.18. Nothing is downloaded until you press Render.

![A ray-traced still on the WebGPU engine](docs/screenshots/v6.21-webgpu-raytrace.png)

## v6.20 - 2026-12-07

**Smoother with effects on WebGPU.**

### Fixed
- [#143](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/143) **Fewer slowdowns with effects on WebGPU.** When the graphics card needs more than about 28 ms for a frame, Paradigm now draws the scene for the effects at 80%, then 60% of the screen's resolution, and steps back up as soon as there's room again (dynamic resolution). Exports are always drawn at full resolution. In the test machine's software renderer, ambient occlusion, bloom and the contact shadow went from 156 ms of graphics work per frame to 70 ms.
- The contact shadow is redrawn at most about 30 times a second while a model animates (it was every frame), and ambient occlusion on WebGPU reads lighter, 8-bit normals.

### Added
- **GPU time on WebGPU** in the performance stats (it said "not available"), measured by the graphics card itself, plus the current effects resolution when it's below 100%.

![Performance stats on WebGPU showing GPU time and the effects resolution at 60%](docs/screenshots/v6.20-gpu-time.png)

## v6.19 - 2026-12-07

![WebGPU: the torus knot without (left) and with live global illumination (middle), and with reflections too (right)](docs/screenshots/v6.19-live-gi.png)

**Light that bounces, live.**

### Added
- [#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138) Step 3 of the move to WebGPU: **live global illumination** and **reflections**, in the Lighting Render tab under "Light that bounces". Global illumination lets light bounce from one surface onto the next, so colours tint their neighbours and the insides of curves fill with soft light, and it brings its own ambient occlusion. Reflections show the model and the ground in shiny surfaces. Both update as you move, and settle over a moment into a clean picture.
- Both are off by default and need the WebGPU (beta) engine; on WebGL the switches explain where to turn it on. On phones they run at half resolution with fewer samples.
- They work from what's on screen (three.js's screen-space GI and reflections): something hidden behind the model can't light it. Ray-traced stills remain the fully accurate option.
- Shots, batch export and turntable video include them; each exported frame is drawn a few times first so it comes out settled.

## v6.18 - 2026-12-07

![WebGPU: a transparent PNG of the torus knot with the Dramatic preset's effects, key-light shadow and contact shadow](docs/screenshots/v6.18-webgpu-effects.png)

**The Lighting effects come to WebGPU.**

### Added
- [#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138) Step 2 of the move to WebGPU: on the WebGPU (beta) engine, every Lighting effect now works: ambient occlusion, bloom, depth of field, vignette, contrast, saturation, warmth, sharpening, film grain and chromatic aberration, plus the **contact shadow** under the model. They're built from three.js's own WebGPU effects, and the look (colour grading, grain and so on) is the same code as on WebGL, rewritten for WebGPU.
- Shots, batch export, turntable video and transparent PNGs include them on WebGPU too.
- Only ray-traced stills and UDIM textures still need WebGL; ray tracing is the next step.

## v6.17 - 2026-12-07

![WebGPU: vertex size 1 and 12 on the torus knot, now the same as on WebGL](docs/screenshots/v6.17-vertex-size.png)

### Fixed
- [#140](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/140) **Vertex size works on WebGPU.** WebGPU can only draw points one pixel wide, so on WebGPU each vertex dot is now a small square facing the camera, which keeps the size and colour you choose. On animated models such as the Mosasaurus the dots follow the animation again (in v6.16 they were white, tiny and stood still).
- The performance stats on WebGPU now count draw calls per frame (they showed the running total of frames drawn, such as "2,792").

## v6.16 - 2026-12-07

![The Torus knot exported with WebGL (left) and WebGPU (right): the same picture](docs/screenshots/v6.16-webgpu.png)

**WebGPU arrives, in beta.**

### Added
- [#138](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/138) **Graphics engine**, in Settings: WebGL (the default) or **WebGPU (beta)**, the newer way browsers talk to the graphics card. WebGPU runs in Safari 26 on iPhone, iPad and Mac, Chrome and Edge on computers and Android 12 or later, and Firefox on Windows and Apple Silicon Macs. Paradigm reloads to switch, and goes back to WebGL by itself if WebGPU can't start.
- On WebGPU, everything in View works: opening and viewing models, the Library, measuring, clipping, wireframes and overlays, detail levels, Shot, batch export and turntable video. Lighting works too, with its lights, presets, HDR environments, backgrounds and key-light shadows.
- Still WebGL-only in this first step, with a note in the panel when WebGPU is on: the Lighting effects, the contact shadow, ray-traced stills, UDIM textures, and wireframes that follow an animated model. They move to WebGPU in the next steps, followed by live global illumination and reflections.
- Exports on WebGPU are drawn into an off-screen picture and read back, so they come out exactly as on WebGL (the test export of the torus knot matches pixel for pixel).

## v6.15 - 2026-12-07

![The Lighting workspace, with the Studio softbox preset on the Mosasaurus](docs/screenshots/v6.15-lighting.png)

**Studio is now Lighting.**

### Changed
- [#135](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/135) The workspace for lights, environments, effects and presentation is now called **Lighting**. Press **L** to open it (S still works). Your settings, presets and saved setups carry over unchanged. The name **Studio** is saved for the model-editing workspace on the roadmap.

## v6.14 - 2026-12-07

![On a phone: Save to, set to Share or Save to Files](docs/screenshots/v6.14-save-to.png)

**Your exports, where you want them.**

### Added
- [#134](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/134) **Save to**, in the export window, for images, turntable videos, batch views and ray-traced stills. The choices depend on what your browser can do:
  - **Downloads**, everywhere.
  - **Ask where each time**: a save dialog for every export (Chrome and Edge on computers).
  - **A folder you choose**: pick it once and every export goes straight there, remembered next time. A file never overwrites another: the next one becomes "name (2)" (Chrome and Edge on computers).
  - **Share or Save to Files**: the share sheet, where Save to Files lets you pick any folder, or send it to Photos or an app (iPhone, iPad, Android).
- **Open**: after saving, open the file you just exported. Browsers don't let a web page open a folder in Finder, Explorer or Files, so this opens the file itself.

## v6.13 - 2026-12-07

![Rotating a phone while ray tracing: the picture restarts at the new shape](docs/screenshots/v6.13-rotate-raytrace.png)

**Steadier on phones.**

### Fixed
- [#133](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/133) **Turntable video and Shot no longer close the app on iPhone.** Opening the export window used to render the full 4K export just to show its preview, and with effects on that needs more graphics memory than an iPhone allows. Now the preview is rendered at most 1280 px across and the full size only when you save. The effect buffers use less memory for large pictures and on phones, and on phones an export with effects stays within 3.7 megapixels (8.9 without), with a note saying so when the size is reduced.
- [#132](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/132) **Rotating a phone while ray tracing no longer squeezes the picture.** The ray tracer now waits for the view's new shape and starts again from it.
- Opening the export window while ray tracing ends the ray tracing first.

## v6.12 - 2026-12-04

![Standard preset: the normal view (left) and a ray-traced still lit by the built-in studio room (right)](docs/screenshots/v6.12-room-raytraced.png)

### Fixed
- [#131](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/131) **Ray-traced stills now work with the built-in studio room.** In v6.11, Render a ray-traced still failed with "Can not resolve #include <cube_uv_reflection_fragment>" whenever no HDR environment was chosen (Standard, Dramatic, and View). The path tracer's own cube-map converter uses a piece of shader code that three.js r187 removed; Paradigm now converts the room into a flat HDR image itself, so that converter is never used.

## v6.11 - 2026-12-04

![A ray-traced still of the torus knot (right) next to the normal view (left)](docs/screenshots/v6.11-raytraced.png)

**Ray-traced stills: the light, simulated.**

### Added
- [#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116) **Render a ray-traced still**, in the Studio's Render tab. Paradigm follows the light as it bounces around the scene, so shadows soften naturally, reflections show the model itself, and colour bleeds from one surface onto another. Choose 64 samples for a quick look, 256 for a good picture or 1,024 for the best, and watch it sharpen. A bar shows the progress, **Save PNG** saves it at the size of your screen (cropped to the Present frame if one is set), and **Done** (or Esc) takes you back.
- It uses your Studio setup: the key, fill and rim lights, the HDR environment or the built-in studio room, the background, and a real floor under the model when shadows are on and the background is a colour. An animated model is traced in the pose it's in. Post-processing effects aren't applied to it.
- Powered by three-gpu-pathtracer and three-mesh-bvh by Garrett Johnson (MIT), served from Paradigm itself, every file pinned, and downloaded only the first time you use it.

## v6.10 - 2026-12-04

![A saved setup, "Moonlit museum", next to the presets, with Save, Use and Delete in the Present tab](docs/screenshots/v6.10-setups.png)

**Your own Studio looks, one tap away.**

### Added
- [#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116) **Saved setups.** In the Studio's Present tab, name the look you've built and press Save. It keeps the lights, environment, ground and shadows, effects, tone mapping, guides and frame. Your setups appear next to the six presets at the top, with a dashed outline, and you can use or delete them from the list. Saving with a name you've used before updates that setup. Up to 24 are kept, in this browser on this device.
- **A setup for each model.** Tick "Use this setup whenever this model opens", and that model (matched by file name and size) opens with the look you gave it. Changes you make while it's open are kept for it, and the next model you open goes back to your usual setup.

### Fixed
- A rectangle of the background colour could show just below the desktop Studio panel when an HDR background or an effect was on (found while testing v6.08 and v6.09, never released). ([#129](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/129)) Chrome skips drawing anything under a scrolling panel it believes is fully opaque, including the part of the 3D view just past the panel's edge. The panel and the export card are now 99.5% opaque, which looks the same and stops it.

## v6.09 - 2026-12-04

![Outdoor: the Quarry midday environment lights the Mosasaurus and shows, blurred, as the background](docs/screenshots/v6.09-environments.png)

**Light your model with real places.**

### Added
- [#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116) **Six HDR environments**, in the Studio's Environment tab: Ferndale studio (cool), Monochrome studio, Venice sunset, Quarry midday, City overpass and Night golf course, plus the built-in studio room. Each lights the model and its reflections from a photo of a real place. They're free (CC0) from Poly Haven, credited in the panel, served from Paradigm itself and checked against a pinned hash before use. Each is about 1.5 MB, downloaded the first time you pick it.
- **Show the environment as the background**, with a background blur so the model stays the star.
- Studio softbox and Product white now use the Monochrome studio, Outdoor uses Quarry midday with a blurred background, and Night uses the Night golf course.

## v6.08 - 2026-12-04

![The Dramatic preset's ambient occlusion, bloom, vignette and contrast on the Mosasaurus, with the effect controls in the Render tab](docs/screenshots/v6.08-effects.png)

**A camera's worth of finishing touches.**

### Added
- [#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116) **Post-processing effects** in the Studio's Render tab: ambient occlusion (strength and reach), bloom (strength, glow from brightness, spread) and depth of field (blur, and focus nearer or further than the model), plus a Look section with vignette, contrast, saturation, warmth, sharpening, film grain and chromatic aberration. "Turn every effect off" resets them in one go.
- **Off by default, and light on phones.** Standard uses no effects, and nothing is drawn through the effects pipeline unless one is on, so View and Standard cost exactly what they did. The presets use a few each: Studio softbox adds ambient occlusion and a light vignette, Product white ambient occlusion, Dramatic ambient occlusion, bloom, a vignette and more contrast, Outdoor ambient occlusion, bloom and a little more colour, and Night bloom, a vignette, a cooler tone and film grain.
- Shot, batch export and turntable video include the effects, and transparent PNGs stay transparent with them on.

## v6.07 - 2026-12-04

![Product white: a contact shadow and the key light's shadow under the Mosasaurus, with the Ground and shadows controls](docs/screenshots/v6.07-shadows.png)

**Your model finally touches the ground.**

### Added
- [#116](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/116) **Ground and shadows**, in the Studio's Environment tab. A **contact shadow** darkens the ground right under the model (strength and softness), and the **key light casts a real shadow** across the ground (softness, and quality Low, Medium or High). Both are kept in exports, transparent PNGs included.
- Every preset except Standard now uses both.
- The contact shadow is only redrawn when the model, its pose or the setting changes, so a still view costs nothing extra. Phones start at Low quality.

## v6.06 - 2026-12-04 (stable)

![The Library telling you why a model couldn't be saved](docs/screenshots/v6.06-library-full.png)

**The new stable Paradigm.** It brings together everything since v6.01: smooth pop-ups and a library that slides down from the top (v6.02), big models opening in the background (v6.03), vertices and edges on animated models (v6.04), and room for model names on phones (v6.05). And your Library is safer:

### Fixed
- [#117](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/117) **Two different models with the same name and size no longer overwrite each other in the Library.** Each saved model is now identified by a fingerprint of its contents (SHA-256), not its file name and size. Opening the very same file again still updates its one entry, and models saved by earlier versions are tidied up the next time you open them.
- [#118](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/118) **The Library now tells you when it can't save a model**, instead of failing silently: when the browser's storage for Paradigm is full (with what to do about it), when the browser won't let Paradigm store files (private browsing, or storage blocked), or for any other storage error. The model stays open either way.

## v6.05 - 2026-12-04

![Phone top bar: v6.04 (top left) cuts "Mosasaurus.glb" off; v6.05 (bottom left) shows it in full, with Library moved into the Open menu (right)](docs/screenshots/v6.05-phone-name.png)

### Changed
- [#127](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/127) **More room for the model's name on phones.** In portrait, Library moves from the top bar into the menu under the down arrow next to Open, so names like "Mosasaurus.glb" show in full instead of "Mosasau…".

### Checked
- **Transparent PNG export works.** A possible problem noted during the v6 design work turned out to come from the test setup: PNG export with Transparent background gives a fully transparent background, in View and in the Studio.

## v6.04 - 2026-12-03

![The Mosasaurus with Vertices and Edges on: v6.03 (left) shows neither; v6.04 (right) shows both, following the animation](docs/screenshots/v6.04-skinned-overlays.png)

**Animated models get the full wireframe treatment.**

### Fixed
- [#114](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/114) **Vertices and edges now show on animated models**, like the Mosasaurus and Triceratops samples, and move with the animation. Before, Paradigm left animated (skinned) meshes out of the vertex and edge view because the dots and lines couldn't follow the bones, so turning them on did nothing even though the counts showed. Now the dots and lines are bound to the model's own skeleton.

## v6.03 - 2026-12-03

![Time the page was frozen while big models open: v6.02 against v6.03](docs/screenshots/v6.03-responsive.png)

**Big models no longer freeze Paradigm while they open.** The heavy lifting now happens in the background, so the view, the menus and the Studio keep responding.

### Changed
- [#112](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/112) **OBJ, STL and PLY files are read in a background worker**, using the same official three.js loaders. Reading an 11 MB OBJ used to freeze the page for about half a second (much longer on a phone); now the page doesn't stop at all. The progress card says "Reading the model in the background · you can keep using Paradigm".
- [#112](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/112) **Automatic detail levels and detail clusters are built in the background too.** On the Dense tree sample the page used to stand still for 4.2 s while they were made; now it's 1.8 s, and the longest single freeze drops from 3.0 s to 1.8 s (measured with a software renderer; real graphics hardware is faster).
- **Safer with broken files.** A file that crashes the reader, or runs it out of memory, now only stops the background worker, and Paradigm tells you what happened.
- The worker's files are held to the same pinned hashes as everything else. Without workers, or when Paradigm is opened from a file on your computer, models are read on the page as before. FBX files are still read on the page.

## v6.02 - 2026-12-03

![Landscape phone with the Studio panel open: v6.01 (top) cuts off "Turntable video"; v6.02 (bottom) shortens the dock to fit](docs/screenshots/v6.02-dock.png)

**Everything glides.** Pop-ups now open and close with motion instead of appearing out of nowhere.

### Added
- [#111](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/111) **Smooth pop-ups.** The menu under the down arrow next to Open drops from its button, the export dialog rises into place over a fading backdrop, and the **library slides down from the top**. Each one plays in reverse when it closes. With "reduce motion" turned on in your device settings, they appear instantly.

### Fixed
- [#111](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/111) **The Studio dock no longer gets squeezed on landscape phones.** Opening the Studio panel used to cut "Turntable video" off to "Turntable", and the dock jumped to its new width. Now it eases to the new width and shortens to Turntable · Shot · Video so everything fits.

## v6.01 - 2026-12-03 (stable)

![Phone in landscape, Studio with performance stats on: v6.00 (top) covers the presets; v6.01 (bottom) puts the stats on the row below](docs/screenshots/v6.01-stats.png)

**v6 is now the stable Paradigm.** This release brings together everything since v5.10: the Studio and the new look (v6.00), Turntable video export up to 4K at 240 fps (v5.14), resting when unused (v5.17), smarter detail levels for huge models (v5.11 and v5.12), the Mosasaurus and Fallen tree samples (v5.13) and a stack of phone fixes.

### Fixed
- [#108](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/108) **The new icon everywhere: browser tabs, the taskbar and the dock.** Browser tabs now show the geodesic mark (in v6.00 the tab icon link was broken, so tabs showed none). Installed apps on Windows, macOS and Android switch from the old cube to the new mark: the app icons have new file names, so the app notices the change the next time it opens online (your browser may ask you to confirm the new icon).
- [#106](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/106) **The performance stats no longer cover the Studio presets on phones.** In the Studio the presets fill the top row, so the stats now sit on the row below. In portrait, they also no longer drop far down the screen when vertex settings were open in View.

### Changed
- The Studio's "coming next" note no longer lists version numbers, since this fix took v6.01.

## v6.00 - 2026-12-03 (design update)

![v6.00: the Studio workspace with the Studio softbox preset on the Mosasaurus](docs/screenshots/v6.00-studio.png)

**Paradigm v6 is here: a whole new look, and a second workspace built for making your models look their best.** This is the start of the biggest update yet. The Studio grows with every v6 release from here.

### Added
- [#6](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/6) **The Studio.** Press the new **Studio** button in the top bar (or **S**) and Paradigm turns from an inspection tool into a lighting stage. Press **View** to go back; your lighting comes with you.
  - **Three real lights: key, fill and rim.** Each has its own **dial**: drag the dot around the model to place the light, closer to the centre to raise it. Set **brightness** and **colour temperature** from warm 2,000 K candlelight to cold 12,000 K blue sky. Turn each light on or off.
  - **Lights follow the camera, the model or the world.** Camera keeps the model lit from the same side wherever you look. Model turns the lights with it, also on the turntable. World keeps them still while you walk around, like a real studio.
  - **Six presets, one tap each:** Standard (exactly the v5 look), Studio softbox, Product white, Dramatic, Outdoor and Night. Change anything and it becomes your Custom setup.
  - **Environment:** reflection strength, environment turn, and a background colour (studio grey, black, white, sky, green screen or any colour).
  - **Render:** tone mapping (Neutral, AgX or ACES filmic) rolls bright highlights off softly like a camera, plus **exposure** in stops.
  - **Present:** composition guides (rule of thirds, golden ratio, centre mark, safe areas) and a **frame** (1:1, 4:5, 9:16, 16:9, 4:3, 3:2, 21:9) that darkens everything outside it. **Shot** and **Turntable video** then capture exactly what's inside the frame. **Clean view** hides the whole interface for presenting; Esc brings it back.
  - **Studio dock:** start or stop the turntable, take a shot, or record a turntable video, right under the model.
  - Your Studio setup and workspace are remembered on this device.
- [#103](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/103) **A new identity.** The mark is now a geodesic sphere, 80 lit triangles, with no tile behind it: in the top bar, the splash, the library, the browser tab and the app icon on your home screen.

![Presets on the Mosasaurus: Studio softbox, Dramatic, Night and Outdoor](docs/screenshots/v6.00-presets.png)

### Changed
- [#103](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/103) **The v6 look.** Violet replaces blue as the one accent colour. The dark theme is deeper and quieter (ground #0B0D12, panels #12151C), so models stand out. The light theme gets the same violet. Type is now **Inter**, with **Inter Display** for the wordmark and headings, served from Paradigm itself (80 KB, no font service). Tick boxes keep the same rounded corners as everything else.

![On a phone: View (left), the Studio panel (middle) and the Studio dock (right)](docs/screenshots/v6.00-phone.png)

### Fixed
- [#104](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/104) **Typing no longer triggers shortcuts.** Typing a file name in the export dialog used to run the keyboard shortcuts too: "g" hid the grid, "r" reset the view, "w" changed the shading. Shortcuts now pause while you type.

## v5.17 - 2026-12-03

![Settings → Display: the new Frame rate limit and Save power in the background options](docs/screenshots/v5.17-power.png)

### Changed
- [#70](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/70) **Paradigm rests when you're not using it.** Easier on your battery, fans and phone temperature.
  - **Still view: zero frames.** Before, the drawing loop woke 60 times a second and redrew once a second even when nothing moved. Now it stops completely 1.5 s after the last change, and any touch, click, load or animation starts it again instantly. A safety redraw every 5 s catches anything that changed quietly.
  - **Hidden app: nothing at all.** In another tab, minimised or on the home screen, Paradigm draws nothing. After 10 s hidden it also gives back its screen-sized graphics buffers, and restores them the moment you return.
  - **Window in the background: at most 24 fps.** On a computer, when another window is active, animations and the turntable keep moving but draw at most 24 times a second (**Save power in the background**, on by default).
  - **Frame rate limit:** the screen's rate, 60 or 30 fps (**Settings → Display**). Animations and the turntable keep their real speed at any limit.
  - Measured: 0 frames in 3 s while resting (was about 3), 0 while hidden, exactly 30 fps with the 30 fps limit, and 20 fps when the window isn't active.

## v5.16 - 2026-12-03

![Settings sheet on a phone: v5.15 (left) has an empty band under the handle; v5.16 (right) puts the title right under it](docs/screenshots/v5.16-sheet-gap.png)

### Fixed
- [#97](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/97) **No more empty band at the top of Settings on phones.** The title now sits right under the drag handle, so the sheet shows about 36 px more of your settings. The cause was the touch-size rule for buttons (44 px) outranking the handle's own height.

### Added
- **The home page shows what's new.** Every version has a **What's new** button that opens its changelog, additions and bug fixes, with screenshots. **Stable** releases are labelled, and a stable release's notes include every testing build that led up to it. A **Stable releases only** switch hides the testing builds, and the page remembers your choice.

![The home page: versions with stable labels and What's new buttons (left), and the v5.10 notes in the popup (right)](docs/screenshots/v5.16-home-whats-new.png)

## v5.15 - 2026-12-03

![Export dialog on an iPhone-sized screen: v5.14 (left) runs under the status bar; v5.15 (right) sits inside the safe area](docs/screenshots/v5.15-dialog-safe-area.png)

### Fixed
- [#95](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/95) **The export dialog's top is no longer cut off on iPhone.** The title and close button used to sit behind the status bar, worse with the taller video tab. The dialog now stays inside the safe area on every side (status bar, Dynamic Island, home indicator, camera cut-outs) and scrolls inside itself when it's taller than the screen.
- **Video formats fit the menu on phones.** Names are now short ("MP4 · H.264", "WebM · VP9") instead of being cut off; each format's note ("plays everywhere", "for Apple apps and Final Cut") shows in the summary under the preview.

## v5.14 - 2026-12-03

![The turntable settings and the new Turntable video export: up to 4K at 240 fps, in MP4, MOV, WebM, MKV or PNG frames](docs/screenshots/v5.14-turntable.png)

### Added
- [#4](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/4) **A real turntable.** Auto-rotate grows up (**Settings → Display**):
  - **Spin the model or orbit the camera.** Model spin turns it on its centre under fixed lights, like a product on a real turntable. Camera orbit walks around it.
  - **Anticlockwise or clockwise.** Both name how the model appears to turn, seen from above, in both modes.
  - **Constant-speed loop**, from 2 to 120 seconds per turn.
  - **Smooth start and stop.** It eases in and out instead of jumping.
  - **Pause while dragging.** Grab the model and it stops dead, then eases back in shortly after you let go.
  - Measuring markers turn with the model.
- [#4](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/4) **Turntable video export, up to 4K at 240 fps.** The export button now has a **Turntable video** tab next to Image.
  - **Rendered frame by frame, not recorded live.** Every frame is drawn on its own at the chosen size and frame rate. The video is perfectly smooth, whatever your device manages live, and one turn **loops seamlessly**: the last frame flows into the first.
  - **Sizes:** every image-export aspect ratio (16:9, 1:1, 9:16 Reels, 4:5 and more), from 720p up to **4K**.
  - **Frame rates:** 24, 25, 30, 50, 60, 120, 144 and **240 fps**. Length is 1 to 6 turns; quality is Good, High or Best.
  - **Formats:**
    - **MP4** with H.264, HEVC or AV1
    - **MOV** with H.264 or HEVC
    - **WebM** with VP9 or AV1
    - **MKV** with H.264 or HEVC
    - **PNG frames in a ZIP**, lossless with **transparent background** for video editors
  - Formats a device can't encode are greyed out. An estimated file size shows before you start, and a progress bar with time left during the render. You can cancel at any time.
  - Animated models can keep playing while they turn.
  - **No new libraries.** The browser's own encoders (WebCodecs) compress the frames, and Paradigm packages them with its own small MP4/MOV and WebM/MKV writers, with the index first so videos start straight away.
  - **Tested:**
    - Every format opens cleanly in ffmpeg, with every frame decoded and exact durations.
    - Seeking works in all containers.
    - 4K at 240 fps: 480 frames, 17.5 MB for a 2 s turn.
    - 1080p at 60 fps: 2.5 MB.
    - The loop's last-to-first step matches any other frame step.

## v5.13 - 2026-12-02

![The two new samples, rendered in Paradigm: the Mosasaurus by DailyArt and the Fallen Curved Tree by saeed khalili](docs/screenshots/v5.13-samples.png)

### Added
- [#86](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/86) **Mosasaurus sample.** A fully animated mosasaurus by DailyArt (CC BY-NC 4.0) swims into the samples menu and the library. Textures re-encoded as JPEG: 18.7 MB down to 8.3 MB, same look.
- [#92](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/92) **Fallen Curved Tree sample: a real 2.7-million-triangle foliage model.** By saeed khalili (CC BY 4.0), with 36 meshes and alpha-blended leaves. It's the perfect real-world stress test for detail levels.
  - **Shrunk to fit:** the original is 133.7 MB, over GitHub's file limit. It's repacked to **54.8 MB** with no change to its shape or textures: tangents removed (normal maps still work, computed while drawing), positions, normals and texture coordinates stored as compact integers (KHR_mesh_quantization), and 16-bit triangle lists.
  - Samples over 4 MB now show **download progress**.
- [#92](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/92) **Credits, built in.** Every sample names its creator and licence when it opens. The **Info panel** now shows **Title, Author, Licence and Source** for any model whose file includes them, which every Sketchfab download does. Addresses become links that open in a new tab; everything else is shown as plain text.
- Full credits, licence links and the changes made to each sample are in [samples/README.md](samples/README.md).

## v5.12 - 2026-12-02

![A 1.5-million-triangle terrain test seen from close to the ground: detail levels off (left, 1,539,400 triangles drawn) and v5.12 clusters (right, 512,074), looking the same](docs/screenshots/v5.12-detail-clusters.png)

### Added
- [#57](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/57) **Detail clusters (detail levels, stage 2).** Huge single meshes, like a photogrammetry scan or one tree exported from Unreal Engine, now stay fast in close-ups too, not just from a distance.
  - **The problem:** stage 1 simplifies a mesh as one piece. Up close, part of it needs full detail, so the whole mesh was drawn at full detail, including the parts far away and behind the camera.
  - **Clusters:** each mesh of 128,000 triangles or more is split into compact clusters of nearby triangles, and each cluster gets its own simplified versions. Every frame, clusters outside the view are skipped, and each visible one picks the coarsest version that stays under about 1.5 screen points of error at its own distance. Far away, the whole-mesh levels from stage 1 take over again.
  - **No cracks:** vertices a cluster shares with its neighbours are locked while simplifying (matched by position, so split normals and UV seams count too), so neighbours always meet exactly, whatever versions they draw. A simpler version that would lose one of those vertices is thrown away. Small separate parts, like leaves, stay whole inside one cluster, so a simpler version can drop a whole leaf but never half of one. Tested: 149,062 shared border vertices checked across every version, none missing.
  - **Few extra draws:** all clusters' versions sit in one triangle list ordered by version, so neighbouring clusters drawing the same version merge into one draw.
  - **Measured** on test meshes (software renderer), triangles drawn:
    - 1-million-triangle terrain plus a 500,000-triangle sphere, from near the ground: **3.0× fewer** (512,074 instead of 1,539,400). It looks the same: 0.1% of pixels differ slightly.
    - Close to the sphere: **4.2× fewer** (250,837 instead of 1,044,652).
    - A light tree merged into one mesh, from inside the crown: **2.5× fewer** (197,148 instead of 500,004).
  - **Unaffected:** counts, the Vertices and Edges overlays, picking, measuring, image export and every view mode work as before. **Settings → Automatic detail levels** turns clusters off along with the levels.

### Fixed
- [#90](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/90) **Graphics memory is freed when you open another model.** v5.11 left the old model's simplified versions in graphics memory until the browser cleaned up; they are now deleted straight away.

## v5.11 - 2026-12-02

![Light tree with detail levels off (left, 500,004 triangles drawn) and on (right, 116,776)](docs/screenshots/v5.11-detail-levels.png)

### Added
- [#57](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/57) **Automatic detail levels, stage 1.** After a dense model opens (300,000 triangles or more), Paradigm builds simplified versions of each large static mesh in the background, using meshoptimizer's simplifier.
  - **Cheap to store:** each version reuses the mesh's own vertex data, so only a new triangle list is kept.
  - **Picked per draw:** every frame, each mesh (or each chunk of the tree) uses the coarsest version whose simplification error stays under about 1.5 screen points at its distance. Close-ups keep full detail; distant parts draw far fewer triangles.
  - **Measured on the Light tree** at the default view, software renderer: **4.3 times fewer triangles drawn** (116,776 instead of 500,004) and **2.6 times less GPU time per frame** (413 ms instead of 1,099 ms in software; real graphics cards are many times faster). It looks almost the same.
  - **Unaffected:** counts, the Vertices and Edges overlays, picking, measuring and the highlighter always use the full-detail mesh. Rigged, morphing and multi-material meshes draw normally.
  - **Settings → Automatic detail levels** turns it off, for comparing.
- **Simplifier:** meshoptimizer v1.3 (MIT) is vendored in `vendor/meshoptimizer-1.3/`, pinned by integrity in the import map and checked byte for byte against the official release by the upstream check.

## v5.10 - 2026-12-02

![The triceratops sample; Ortho with Front locked (a drag pans); Ortho free (a drag rotates)](docs/screenshots/v5.10-ortho-triceratops.png)

### Added
- [#86](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/86) **Triceratops sample.** An animated triceratops skeleton with six animations (idle, rise, roar, roar to walk, walk, fall) by Zacxophone (CC0), in the menu next to Open and in the library. Samples load on demand from the new `samples/` folder, are never saved to your library, and are cached by the installed app. Credits are in [samples/README.md](samples/README.md).

### Changed
- [#86](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/86) **Orthographic views hold still.** In Ortho, choosing Front, Back, Left, Right, Top or Bottom locks that view: the button lights up, dragging pans and pinching or scrolling zooms, and nothing rotates. Tap the lit view again, choose Iso or Persp, or reset to rotate freely. Ortho with no view selected rotates as before, and views in Persp never lock. Keys 1 to 3 lock in Ortho as well.

### Fixed
- [#85](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/85) **The samples menu no longer runs off the screen** on phones (iPhone and Android). It's limited to the screen and scrolls.
- [#85](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/85) **Android no longer repaints Paradigm's colours.** The page now declares its own light and dark themes, so Chrome's automatic dark mode for websites leaves it alone.

## v5.09 - 2026-12-02

![The logo intro while Paradigm loads, then the app, in dark and light mode](docs/screenshots/v5.09-intro.png)

### Added
- [#84](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/84) **Logo intro.** Paradigm opens on its logo and name, in the device's light or dark theme, while the libraries load and the first 3D frame is drawn. The logo turns gently into place and the name rises in. When the app is ready (and the intro has shown for at least 0.8 seconds), the intro fades away and you see the finished app instead of it loading.
  - **It never gets in the way:** it is painted with the page's very first frame and ignores taps. If something goes wrong, it fades on its own after 8 seconds, and error messages always appear above it.
  - With reduced motion on, the logo and name appear without moving.

## v5.08 - 2026-12-02

![The Extreme tree warning as a card with Cancel and Build anyway](docs/screenshots/v5.08-tree-warning.png)

### Fixed
- [#82](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/82) **Turning no longer stutters.** The 3D view kept redrawing every frame while blurred (always with Performance stats on), and the renderer resized on every intermediate size iOS reports. Each redraw re-applied the blur and competed with the sliding interface for the same frames. Now drawing pauses while the screen turns. The view is resized and drawn once in its new size, and drawing resumes only after the interface has slid back in and the blur has cleared, so the animation gets every frame. In a simulated turn the 3D view drew 0 frames while turning, 1 at the new size, then resumed.
- [#82](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/82) **The Extreme tree warning is a proper card.** It used to be a paragraph squeezed into the round hint pill, which became a large oval over the model. It now asks "Build the Extreme tree?" with **Cancel** and **Build anyway** buttons.

## v5.07 - 2026-12-02

![Landscape after turning: rail, pills, stats and bottom bar back in place, stats on the pills' row](docs/screenshots/v5.07-rotation.png)

### Changed
- [#80](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/80) **Turning: the interface steps aside.** When the phone starts to turn, only the 3D view blurs. The rail or top bar, the pills, the stats and the bottom bar slide out of view around it. Once the turn is complete, they slide back in from the new layout's edges and the view comes back into focus. Where the browser reports the new size before the turn starts (Android, foldables), the interface leaves at once and only slides back in. With reduced motion on, nothing slides or blurs.

### Fixed
- [#80](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/80) In landscape, opening the vertex and edge settings no longer pushes the stats down off the pills' row.

## v5.06 - 2026-12-02

![Landscape with the rail on the right: the stats sit at the top right beside the pills](docs/screenshots/v5.06-stats-right.png)

### Fixed
- [#77](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/77) **Stats no longer cover the pills** in landscape when the rail is on the right. An older corner-margin rule still pinned the stats to the left edge, so the bar stretched across the whole top of the view. With Settings open, the stats now drop just below the pills instead of sliding over them.
- [#77](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/77) **Rotation is blur only.** The screen blurs while it turns and comes back into focus on the finished layout. The slide-in animations added in v5.05 looked like a glitch, so they're gone.

## v5.05 - 2026-12-02

![Turning to landscape: the screen blurs, then settles with the rail, pills, stats and bottom bar in place](docs/screenshots/v5.05-rotation.png)

### Changed
- [#75](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/75) **A modular rotation.** v5.04's fade left the screen blank while the phone turned. Now the whole screen blurs as it turns, and once the new layout is ready it comes back into focus:
  - the rail slides in from its side (from the right when the cut-out is on the right)
  - the top bar drops in on portrait
  - the pills and stats float down, and the bottom bar rises up
  - the 3D view settles from a slight zoom

  The same happens when a foldable opens or closes, or the phone is turned upside down in landscape and the rail swaps sides. With reduced motion on, it switches instantly.
- [#75](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/75) **Landscape stats beside the pills.** The performance stats move from the rail to the top right, on the same row as the faces, vertices and edges pills. They step aside when Settings is open, and drop under the pills on narrow landscape screens.

## v5.04 - 2026-12-02

![Top: vertex dots in v4.05 and v5.04. Bottom: landscape phone with the stats in the side rail](docs/screenshots/v5.04-vertices-rail.png)

### Fixed
- [#72](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/72) **Vertices show everywhere again, as round dots.** From v5.00, whole areas of a model could lose their vertex dots, and the rest looked square. In three.js r151 and later, a point on a model with texture coordinates samples the dot image at the model's texture coordinate, not across the point. The vertex overlay now has its own geometry holding only the positions. It also draws each vertex once instead of once per triangle corner: about **6 times fewer points** to draw with Vertices on.

### Changed
- [#73](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/73) **Stats in the side rail on landscape phones.** The performance readout now sits stacked in the rail's free space, between the camera button and Settings, instead of over the model. On short screens (under 380 px tall) it shows frame rate and frame time only.
- [#73](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/73) **Smooth rotation.** When a phone or tablet rotates, or a foldable opens or closes, the app fades out instantly and back in once the new layout has drawn. You no longer see the stretched view and the jumping layout in between. With reduced motion turned on in your device settings it switches without the fade.
- [#73](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/73) **Display modes switch without a stutter.** After a model opens, Paradigm compiles the shaders for X-ray and Normals in the background (in parallel where the browser allows), so the first switch doesn't pause while the graphics card prepares them.

## v5.03 - 2026-12-02

![Landscape with the cut-out on the right, and portrait as an installed iPhone app](docs/screenshots/v5.03-safe-zones.png)

### Fixed
- [#69](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/69) **Portrait, installed on iPhone: the bottom bar is whole again.** iOS can give the installed app an area that ends above the home indicator, and draws nothing below it. v5.02 sized the app to the full screen there, which pushed the bottom bar into the undrawn part. v5.03 stays inside the area iOS draws and drops the extra home-indicator margin when that area already ends above it.
- [#69](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/69) **Landscape: nothing is clipped by the screen's rounded corners.** On the side without the cut-out, the model name, stats and bottom bar keep a 20 px corner margin, while the 3D view itself still runs to the edge.

## v5.02 - 2026-12-02

![Landscape with the camera cut-out on the left and on the right, and portrait: the 3D view now reaches the screen edges](docs/screenshots/v5.02-edge-to-edge.png)

### Changed
- [#67](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/67) **Edge-to-edge 3D view on phones.** The view now runs under the home indicator and to the screen edges. Only the buttons stay clear of them. In landscape the view is about 10% wider than before.
- [#67](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/67) **The button rail follows the camera cut-out.** In landscape, Paradigm detects which side the cut-out (notch or Dynamic Island) is on and puts the rail there, where the space can't show the 3D view anyway. The other side runs edge to edge. Rotate the phone and the rail moves with it. On Android the cut-out side comes from the screen's safe area; on iPhone, which reports both sides the same, it comes from the rotation.

### Fixed
- [#67](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/67) Installed on iPhone, black strips could remain at the bottom (portrait) or on the right and bottom (landscape). Where iOS gives the app a smaller area than the screen, Paradigm now sizes itself to the full screen.

## v5.01 - 2026-12-02

![v5.00 (left) and v5.01 (right): sample colours as designed, glTF models unchanged](docs/screenshots/v5.01-colour.png)

### Changed
- [#65](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/65) **Accurate colours.** three.js colour management is on. Colours are treated as sRGB, the way they are designed and picked, and converted correctly for lighting:
  - the samples, and plain-coloured OBJ, MTL and FBX materials, show their real colours: deeper and more saturated, no longer washed out
  - vertex and edge colours chosen in Settings appear on screen exactly as picked
  - textured glTF models look the same as before (glTF was already colour-managed)
- The tree's bark colour is no longer converted by hand, so it isn't converted twice. The tree looks the same.

## v5.00 - 2026-12-02

![Paradigm v5.00 running three.js r187: LittlestTokyo, a Draco-compressed animated glTF](docs/screenshots/v5.00-three-r187.png)

A new engine. Paradigm now runs on **three.js r187**, the current release, up from r128 (March 2021): more than five years of rendering, loader and security work. Models look the same as in v4.05; underneath, almost everything is new.

### Changed
- [#59](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/59) **three.js r128 to r187.** Every loader (glTF, FBX, OBJ, MTL, STL, PLY, TGA), the camera controls and the Draco, Meshopt and KTX2/Basis decoders are the r187 versions.
  - **Same look:** lighting was converted to r187's physical light units, and colours are used exactly as before, so models render as in v4.05. Measured pixel by pixel across the test suites, readings match v4.05 to within 1 to 3 levels out of 255.
  - **Loaded as modules:** three.js arrives as ES modules through an import map, the modern way it is published. Each file loads once, in parallel, and the decoders only when a model needs them.
  - **Timer** replaces the old Clock, so animations don't jump after the tab was in the background.
- **More glTF features open:** models that need clearcoat, sheen, iridescence, transmission, volume, IOR, specular, anisotropy, dispersion, emissive strength, KHR animation pointers, GPU instancing, bump maps, AVIF textures or the new KHR Meshopt compression now open with those features.
- **Ambient occlusion maps on OBJ and FBX models now darken as they should.** r128 needed a second UV set for them; r187 uses the model's UVs.
- **Rigged models are framed correctly:** the bounding box now follows the posed skeleton, so a model whose bones move it away from its mesh is centred.

### Removed
- **Opening a version straight from a file on disk.** Browsers block ES modules on `file://`, so v5.00 explains this and links to the website. To use Paradigm offline, install the app. Older versions still open from disk.
- glTF models that *require* `KHR_materials_pbrSpecularGlossiness` (an archived extension that three.js dropped in r147) are refused with a message. Models that only *use* it open with standard materials.

### Security
- [#59](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/59) Every three.js module is pinned by an integrity hash in the page's import map, and the import map itself is pinned by the Content Security Policy. The decoder files (WebAssembly and the KTX2 worker) are pinned in the page's script as before. In total 31 files are pinned.
- If a library file fails its integrity check, Paradigm now stops with a clear full-screen message instead of a broken page.
- The upstream check now also downloads three.js r187 at its release commit and compares all 30 vendored r187 files byte for byte. The KTX2 worker, the one generated file, is rebuilt from the official files by [`tools/make_basis_worker.mjs`](tools/make_basis_worker.mjs) and compared byte for byte too. Unlike the four r128 `classic/` builds, nothing in r187 needs reading by hand.
- [`tools/verify.py`](tools/verify.py) checks import maps: every module must be pinned, and every hash must match. New [`tools/csp.py`](tools/csp.py) re-pins a page's inline scripts.

### Fixed before release
- [#61](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/61) Draco and KTX2 decoders failed in the first port. [#62](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/62) Lighting and shading differed from v4.05. [#63](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/63) GPU memory showed NaN; the phone header showed v4.05. See [BUGS.md](BUGS.md).

## v4.05 - 2026-12-02

![Install instructions in the Open menu on iPhone](docs/screenshots/v4.05-install.png)

### Added
- [#56](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/56) **Installable app.** Paradigm installs to the home screen on iPhone, iPad and Android, and as an app on desktop Chrome and Edge. It opens full-screen without browser bars and **works offline**.
  - **Always the latest version:** the app lives at [`app/`](app/), which always holds the newest release, so an installed Paradigm updates itself.
  - **How to install:** "Install Paradigm as an app" in the Open menu. On iPhone and iPad the menu explains Share, then Add to Home Screen. Version pages link to the app, and the home page has an "Open the app" button.
  - **Offline:** a service worker keeps the app and its libraries on the device. It fetches the newest page first when online, and caches the compressed-model decoders the first time they're used.

### Changed
- [#56](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/56) **Draws only when something changes.** The 3D view is no longer redrawn 60 times a second while nothing moves. It redraws instantly on any input, camera movement, animation, auto-rotate, highlight or newly loaded texture, and once a second otherwise. In a 5-second idle test the graphics card was asked to draw **5 frames instead of about 130**, which saves battery and heat on phones and laptops. With Performance stats on, Paradigm keeps drawing every frame so the numbers stay accurate.
- `tools/make_app.py` builds `app/` from the latest version, and `tools/verify.py` now checks that `app/` matches it.

### Security
- [#58](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/58) **Every library file is pinned.** The page now pins all 28 library and decoder files it loads: three.js, the loaders, JSZip, and the Draco, Meshopt and KTX2/Basis decoders, including their WebAssembly and worker files. It uses Subresource Integrity hashes in its own locked-down script. A changed file is refused, and Paradigm says a library file failed its integrity check instead of running it. Opened straight from disk, where browsers can't check integrity, the files still load as before.
- [#58](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/58) **Checked against the official releases.** A new check downloads three.js r128 and JSZip 3.10.1 from their official GitHub repositories at pinned commits, and fails if any vendored file differs. 24 of 28 files are byte-for-byte identical; the 4 deliberately changed `classic/` builds are flagged for review. Because this anchor lives outside Paradigm's repository, swapping a file and its checksum together no longer passes. It runs on every push, every pull request and weekly.
- [#58](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/58) **Live-site monitor.** Daily, after deployments and on demand, every library, page and app file on GitHub Pages is compared with `main`. This catches tampering in the deployment step.
- [#58](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/58) The GitHub Action used by the checks is pinned to an exact commit, not a movable tag.

## v4.04 - 2026-12-02

![The new Privacy settings: stop saving models to the Library, and Clear Library](docs/screenshots/v4.04-privacy.png)

Security hardening, from a review of the whole app.

### Security
- [#49](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/49) **Old versions v1.01 to v3.02 patched** (an approved exception to "old versions never change"; their features are unchanged):
  - each of their 10 to 13 CDN scripts now has an integrity hash, so a tampered CDN file is refused
  - a Content Security Policy blocks scripts from anywhere else, injected scripts and inline event handlers

  Verified: a modified copy of a CDN file was refused, and a script from another site, an inline script and an injected `onerror` handler were all blocked, while the patched pages still load and open models.
- [#52](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/52) Paradigm refuses to run inside another website's frame and offers a link to open it directly.
- [#50](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/50) Files too large to open safely are refused with a message: 800 MB on phones, 2 GB elsewhere. Running out of memory while opening a file is now explained.
- [#53](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/53) [`tools/verify.py`](tools/verify.py) checks the vendored libraries, every version's script fingerprint and every integrity hash, and runs automatically on GitHub for every push and pull request.

### Added
- [#51](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/51) **Privacy settings** (Settings, Privacy; on phones under More):
  - **Save opened models to the Library**, on by default and remembered on this device
  - **Clear Library**: tap twice to delete every saved model on this device
- New shield icon for the Privacy section.

### Changed
- [SECURITY.md](SECURITY.md) describes the new protections, the patched old versions and the Library's storage.

## v4.03 - 2026-12-02

![Vertices and edges on the Dense tree, shown as a readable sample, with the Show all switch](docs/screenshots/v4.03-smart-overlays.png)

### Added
- [#47](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/47) **Smart overlays for dense models.** On models with more than 500,000 vertices or faces, Vertices and Edges show an even sample, sized to how big the model is on screen, instead of millions of overlapping points and lines.
  - The sample grows as you zoom in, so close-ups show more.
  - A short note says how many are shown, for example "19k of 4.5M vertices".
  - **Show all (slower)** draws every vertex and edge, as before.
  - Samples share the model's vertex data, so they add only a small index, never a second copy of the model.
  - Models below the threshold are unchanged.
- [#47](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/47) **GPU time in the performance stats:** how long the graphics card itself takes per frame, where the browser offers a GPU timer (Chrome and Edge on most desktops), and **GPU limit ≈**, the frame rate the card could reach. This shows the headroom hidden behind a 60 fps screen. The one-line stats on touch screens include it too.
- **[BENCHMARKS.md](BENCHMARKS.md)**, with the first real-device results (iPhone 17 Pro Max and a laptop with an NVIDIA T1200) and how to run a benchmark.

### Fixed
- [#46](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/46) On phones, the one-line stats covered the vertex and edge settings. They now sit below that box whenever it is showing.

## v4.02 - 2026-12-02

![The Light tree sample, with the Light, Dense and Extreme choices in the Open menu](docs/screenshots/v4.02-tree-sample.png)

### Added
- [#40](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/40) **Dense tree sample**, for stress-testing very dense models. Open the menu next to Open and choose a size, or pick "Dense tree" in the library (Light):

  | Size | Triangles | Leaves |
  |---|---|---|
  | Light | 0.5 million | 38,020 |
  | Dense | 5 million | 404,510 |
  | Extreme | 20 million | 1,637,491 |

  - **The same tree every time.** It is grown in code from a fixed seed, so every device and every version builds the identical tree, which makes before-and-after performance comparisons fair. No file is downloaded.
  - **Detail:** one branch structure (603 branches) for all three sizes. Denser trees get finer, grooved bark and more, smaller leaves, so the shape stays the same. Every leaf is real geometry (12 triangles), not a flat cutout, and most triangles are in the leaves: the hard case for the planned detail levels.
  - **Works with the existing tools:** two materials, Bark and Leaves, which work with the texture tools and the material highlighter. Leaves have their own UVs for leaf textures.
  - **Progress:** the progress card shows each step ("Growing branches", "Placing leaves" with a count and a memory estimate, "Counting edges").
  - **Memory:** geometry is stored compactly (8-bit normals and colours, 16-bit leaf UVs and indices), so Extreme needs about 520 MB of geometry instead of over 1 GB.
  - **Warning on small devices:** on phones, or devices reporting 4 GB of memory or less, Extreme first warns that it may run out of memory, and builds only when chosen again. If memory runs out, Paradigm says so instead of failing silently.
- New tree icon in the icon set.

## v4.01 - 2026-12-02

![Before and after: the button rail in landscape on iPhone](docs/screenshots/v4.01-iphone-landscape.png)

### Fixed
- [#43](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/43) On iPhone in landscape (in Chrome), the button rail had a large empty gap on its left. The notch gap was added twice, once by the browser and once by Paradigm. Paradigm now leaves it out when the browser has already made room, and keeps it in Safari, which needs it.

## v4.00 - 2026-12-02

![v4.00 on a phone, with the settings sheet open, and on an unfolded foldable with settings docked beside the model](docs/screenshots/v4.00-phone-and-foldable.png)

Design update: Paradigm now rearranges itself for phones, foldables and tablets. Desktop looks exactly as before.

### Added
- [#41](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/41) **Layouts for every screen.** Paradigm picks a layout from the screen's size, shape and touch input, not the device's name, and switches live when you rotate, fold or unfold:
  - **Phone, portrait:**
    - one slim top bar with the file name, Open, Library, Export and Settings
    - Faces, Vertices and Edges as small chips over the model
    - display modes and camera views in a dock at thumb reach
  - **Phone, landscape:** buttons move to a rail on the left that clears the notch, and the modes and views share one floating bar.
  - **Foldable, unfolded:** settings docks beside the model as its own pane, split along the fold, so you can change settings while watching the model.
  - **Tablet:** close to desktop, with touch-sized controls. Settings floats as a card in portrait and docks as a sidebar in landscape.
- [#41](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/41) **Settings as a bottom sheet on phones.** Drag the handle to resize it, tap the handle to switch between half and full height, or drag it down to close.
- [#41](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/41) **Settings tabs with labels on touch screens:** Display, Textures, Camera, Light and More. More holds Tools, Animation, Appearance, Batch export and Model. On/off settings become switches.
- [#41](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/41) **One-line performance stats on touch screens** (frames per second, frame time, triangles, memory), placed so they never cover the settings.

### Changed
- On touch screens, icons look smaller but keep a finger-sized touch area (44 points, Apple's minimum).
- The camera views bar scrolls, with faded edges that show there's more.
- When the view changes shape on a phone, foldable or tablet (rotating, or opening docked settings), the model stays framed instead of being cut off.

### Fixed
- [#41](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/41) On phones the top bar wrapped onto two rows, the controls were oversized, the performance stats covered the settings, and the views bar was cut off.

## v3.05 - 2026-12-01

![Opening a large model: the view blurs behind a progress card with the current step and percentage](docs/screenshots/v3.05-progress.png)

### Added
- [#37](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/37) **Progress you can always see.** Opening a large model, adding textures or exporting now shows a card over a softly blurred view with:
  - the current step, such as "Decoding geometry and textures", "Building texture atlases", "Uploading textures to the GPU" or "Counting edges"
  - a smooth progress bar and percentage, which only ever moves forward
  - details such as "7 of 10", the file size or the image being processed
  - a time estimate ("about 4 s left") once a step has run long enough to predict
- [#37](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/37) When a step has to hold the page for a moment (parsing a big OBJ, FBX, STL or PLY, or uploading large textures), the card appears *before* the pause and says so, so the page never just looks frozen.
- [#37](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/37) **Export time estimates.** Image export shows the size and an estimated time for large renders, for example "Rendering 3840 × 2160 (8.3 MP) · about 3 s", with a progress bar, then "Encoding PNG…". Estimates learn from your device's real export speed and are remembered on it.
- [#37](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/37) **Clear download messages.** When a file is saved you see "Download started: name (size). Check your Downloads folder", or on iPhone and iPad where to find it in the Files app.
- [#37](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/37) **Performance stats** (Settings, or press **P**): frames per second, frame time, worst frame, draw time, draw calls, triangles, an estimate of graphics memory (geometry, textures and screen), JavaScript memory and canvas size. Remembered on this device.

### Changed
- Batch export no longer needs claude.ai. It works everywhere, including GitHub Pages, with per-view progress, a time estimate, a zip progress step and a normal download.
- "Save image" downloads directly everywhere, not just on claude.ai.
- Edge counting no longer blocks the page: it runs in small steps, and the Edges counter shows "…" until it is done. It is also much faster, using compact number tables instead of text keys.
- Building UDIM texture atlases runs in steps too, with progress per tile.
- While the progress card covers the view, Paradigm pauses drawing the 3D view so all the device's power goes to the task. The first draw of a new model or new textures (when the graphics card receives them) now happens behind the card, so that pause is covered too.
- Animations are smooth and use the graphics compositor; they are reduced when your device asks for reduced motion.

### Fixed
- [#38](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/38) The Faces, Vertices and Edges counters showed double the real numbers for most models, because hidden wireframe copies were counted too.

## v3.04 - 2026-12-01

![A Meshopt and KTX2 compressed model, with its compression shown in the Model panel](docs/screenshots/v3.04-compressed-models.png)

### Added
- [#35](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/35) Compressed glTF models now open:
  - **Draco** geometry (`KHR_draco_mesh_compression`)
  - **Meshopt** geometry (`EXT_meshopt_compression`), including quantized models (`KHR_mesh_quantization`)
  - **KTX2 / Basis Universal** textures (`KHR_texture_basisu`)
- [#35](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/35) Standalone Draco **.drc** files open too: meshes, and point clouds shown as points.
- The Model panel shows a model's compression, for example "Meshopt, KTX2 textures, quantized".
- If a model needs a glTF extension Paradigm doesn't support, the message names it instead of showing a generic error.

### Changed
- Decoders are loaded only when a model needs them, so ordinary models open as fast as before. They are served from [`vendor/`](vendor/README.md), not CDNs.
- The Content Security Policy now allows WebAssembly (`wasm-unsafe-eval`), which the decoders need. JavaScript `eval` is still blocked on the page.
- If WebAssembly is blocked, Draco falls back to its plain-JavaScript decoder. Meshopt and KTX2 models explain that they need WebAssembly.
- Opened straight from a file on disk, browsers block the decoders, so compressed models now explain that Paradigm needs to be opened from a web address instead of hanging.

## v3.03 - 2026-12-01

![If the browser cannot restore the 3D view, Paradigm offers a reload instead of a black screen](docs/screenshots/v3.03-view-recovery.png)

### Security
- [#32](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/32) three.js and JSZip are served from the repository ([`vendor/`](vendor/README.md)) instead of public CDNs, with recorded sources and SHA-256 checksums. Each file matches the CDN copy byte for byte, so behaviour is unchanged. Paradigm now also works fully offline.
- [#32](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/32) Content Security Policy: only Paradigm's own code can run, with the main script pinned to its exact hash. Outside scripts and injected inline scripts are blocked.
- [#32](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/32) The Model info panel is built from plain text instead of HTML, so nothing in a model file can inject code. No other place inserts file or material names as HTML.
- New [SECURITY.md](SECURITY.md): how to report a vulnerability privately, and how Paradigm protects you.

### Fixed
- [#33](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/33) Black screen when the browser drops the 3D view, which happens on iPhones when switching apps. Paradigm now restores the view automatically, including reflections, and shows a message while it does. If the browser never gives the view back, a Reload button appears.

## v3.02 - 2026-12-01

![Hovering a material in the Textures tab highlights its parts on the model](docs/screenshots/v3.02-material-highlighter.png)

### Added
- [#30](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/30) Material highlighter. The Textures tab now lists every material in the model, with its colour, how many parts use it, and how many maps it has.
  - Hover a material to see where it is: its parts pulse in the theme's accent colour, and a faint copy shows through other geometry so hidden parts can be found too.
  - Click or tap a material to make it the "Apply to" target. Its parts flash briefly.
  - Picking a material in the "Apply to" dropdown also flashes its parts, which helps on phones and tablets.
  - Works on separate meshes, single meshes with several materials, and rigged (skinned) and morphing meshes, following them as they animate.
  - "Highlight on hover" switch, remembered on this device.
- The highlight never appears in exported images, batch exports or library thumbnails.

## v3.01 - 2026-12-01

### Added
- [#28](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/28) All industry-standard texture channels:
  - Base color / albedo / diffuse
  - Normal, in OpenGL or DirectX format
  - Roughness, and Glossiness (inverted into roughness)
  - Metalness
  - Ambient occlusion
  - Packed ORM / ARM maps (occlusion, roughness and metalness in one image, as used by Unreal, Substance and glTF)
  - Opacity / alpha
  - Emission / luminance / self-illumination
  - Height, as bump or as true displacement
  - Specular
- [#28](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/28) Each channel is detected from common file-name conventions. Whole words work (`_BaseColor`, `_Albedo`, `_Normal`, `_Roughness`, `_Glossiness`, `_Metallic`, `_AO`, `_ORM`, `_Opacity`, `_Alpha`, `_Mask`, `_Emissive`, `_Luminance`, `_Height`, `_Displacement`, `_Specular`), and so do single-letter suffixes such as `_N`, `_R`, `_M`, `_E`, `_H`, `_S`. Or pick the channel by hand.
- New controls appear only when the matching channel is in use:
  - Normal format and strength
  - Opacity mode (Blend or Cutout)
  - Emission strength
  - Occlusion strength
  - Height as Bump or Displacement, with strength
- DirectX normal maps are detected from names like `_DX` and switch the normal format automatically.
- Every channel supports UDIM tile sets.
- Non-PBR materials (common in OBJ and FBX files) are upgraded to PBR while roughness, metalness or ORM maps are in use, so those maps take effect. Clear restores the original material.

### Changed
- The Textures panel lists the channels applied to each material.

## v3.00 - 2026-12-01 (design update)

### Added
- [#26](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/26) Paradigm app icon: an isometric cube with a highlighted vertex.
  - It appears as the browser tab icon, as the home-screen icon when the site is added to an iPhone or Android home screen, and as the logo in the top bar.
  - Source files are in [`brand/`](brand/).
- [#26](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/26) A new single-colour icon set replaces every emoji and symbol in the interface:
  - top bar buttons
  - settings tabs
  - library cards
  - play and pause
  - close, previous and next
  - checkbox ticks
- The browser's address-bar colour follows the chosen theme, including Red night.

### Changed
- All icons follow one set of design rules: 24 px grid, 1.75 px round strokes, outline only, with small filled "vertex dots" as the one accent. They draw in the current theme's text colour, so they match Light, Dark, Red night and system themes everywhere. The rules are documented in [`brand/README.md`](brand/README.md).
- The Open button now has an icon.

## v2.01 - 2026-12-01

### Added
- Models with several texture images now load fully. Select or drop the model together with its textures (and its `.mtl` or `.bin` files), or drop the whole folder, and each part gets its own texture.
  - OBJ: reads the `.mtl` file, so every material gets its own texture.
  - Multi-file glTF: external `.bin` and texture files now load.
  - FBX: external texture files load, including `.tga`.
  - Texture paths from other computers (for example `C:\textures\body.png` or `textures/body.png`) are matched by file name.
- If a texture the model refers to is missing, a message names it so you know what to add.
- Textures panel: new "Apply to" setting. "Match by name" (the default) puts an image named after a material, such as `Face_basecolor.png`, on that part only. You can also pick "All materials" or one specific material.
- Each material keeps its own UDIM layout.
- The library now keeps a model's linked textures, MTL and BIN files, so reopening it brings the textures back.

### Fixed
- [#21](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/21) Models with several texture files can now be fully textured.
- [#22](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/22) "Clear" in the Textures panel no longer breaks the 3D view. This bug was present since v1.01.
- [#23](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/23) Caught before release: OBJ + MTL failed to open in an early v2.01 build.

## v2.00 - 2026-12-01 (design update)

### Added
- Home screen with a carousel library: thumbnails of models you opened before, kept in this browser (IndexedDB). Reopen it with the library button in the top bar. Drag and drop works anywhere.
- Animation speed control (0.1x to 4x) and a frame-rate selector up to 240 fps.
- Batch export: Front, Back, Left, Right, Top, Bottom and Iso in one go, saved as a zip. Configurable resolution (up to 4K), shape, PNG or JPEG, JPEG quality and transparency.
- Red night theme for working in the dark.
- Color-vision correction (protanopia, deuteranopia, tritanopia) for the 3D view.
- Hover descriptions on icon buttons.

### Changed
- The side panel is now icon tabs (Display, Textures, Camera, Lighting, Tools, Animation, Appearance, Batch export, Model) showing one group at a time instead of one long scrolling menu.
- Theme moved to the Appearance tab. The dock uses short view labels on phones.

### Fixed
- [#11](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/11) Changing focal length no longer moves the camera. An optional "Dolly to keep subject size" setting restores the old behavior.

## v1.02 - 2026-12-01

### Added
- Orthographic camera, with a Persp / Ortho toggle in the bottom dock and the `O` key.
- Camera focal length slider (12 to 200 mm) with 24, 35, 50, 85 and 135 mm presets. The model keeps its size when the lens changes. Disabled in Ortho.
- Seven view buttons: Front, Back, Left, Right, Top, Bottom and Iso.
- Colour pickers for vertices and edges.
- Link to the previous version (v1.01) in the Open menu.

### Changed
- Vertices are drawn as circles instead of squares.
- Vertex size slider moved from the side panel to a floating card under the Faces / Vertices / Edges buttons. That card shows only the controls for the layers that are switched on.
- Solid, Wire, X-ray and Normals moved to the middle of the top bar.
- The startup hint moved to the bottom of the viewport.
- Image export keeps the same framing with the orthographic camera.

## v1.01 - 2026-12-01

Baseline release.

- Opens GLB, GLTF, FBX, OBJ, STL and PLY by file picker or drag and drop. Two built-in samples.
- Orbit, zoom and pan with touch or mouse.
- Solid, Wire, X-ray and Normals shading.
- Faces, Vertices and Edges toggles with live counts.
- Textures with UDIM tile support (base color, normal, roughness, metalness).
- Measure tool, cross-section slider, animation playback, model info panel.
- Image export up to 4K with aspect-ratio presets, manual size, PNG or JPEG, transparent background.
- Light, dark and system themes, full screen, keyboard shortcuts.
