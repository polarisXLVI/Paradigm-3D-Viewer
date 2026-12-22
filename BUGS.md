## [#398](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/398) Ray-traced still stops the graphics chip on a Samsung tablet
- **Reported:** 22 Dec 2026, with photos: a 256-sample Full HD still on a Samsung Galaxy tablet (WebGPU) stopped at 0 samples with "WebGPU device lost: VK_ERROR_DEVICE_LOST", then "The 3D view could not be restored". A 64-sample still finished but looked dark.
- **Cause:** the WebGPU ray tracer does 250,000 path steps per call and only scales that down on devices with the "timestamp-query" feature, which Android tablets usually lack. Paradigm also called it on every screen refresh without waiting for the last call, so the tablet's graphics chip got a growing queue of long jobs until its driver reset it.
- **Fix (v11.14):** on tablets and phones (and any device that can't time its graphics work) the ray tracer starts at 32,768 steps per call, waits for each call to finish before sending the next, and resizes the next calls from how long the last ones took (aiming at about 40 ms). If the chip still stops during ray tracing, Paradigm says so plainly and the next ray-traced still on that device starts with a quarter of the work per call.
- **Still broken on v11.14 (22 Dec):** no more device loss, but the still jumped straight to Finished with a black picture. The tablet is a Snapdragon 8 Gen 2 (Adreno 740): its WebGPU driver doesn't run the ray tracer's compute kernels properly.
- **Fix (v11.15):** on tablets and phones, ray-traced stills use the WebGL ray tracer (the one Paradigm used before WebGPU, which works on Adreno chips) in a WebGL canvas of its own laid over the view, in 3 × 3 tiles so each pass is short. On computers the WebGPU ray tracer stays, but a finished picture that is black all over is now noticed: Paradigm switches to WebGL for it, and stays with WebGL on that device.
- **Not verifiable here:** WebGPU can't run on the test machine (SwiftShader). The WebGL-over-WebGPU path was tested by forcing it on, at screen size and at Full HD, and saving the PNG. Confirmed working on the reporter's tablet on 22 Dec 2026.

## [#393](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/393) Drive: cars move backwards
- **Reported:** 21 Dec 2026, with a screen recording of an armoured car.
- **Cause:** the wheels were turned the way that rolls a car towards −Z; a car facing +Z (the Front view) drove backwards.
- **Fix (v11.12):** forward is the Front view's side; a "Car faces the back" option reverses it.

## [#390](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/390) Bones can't be seen or clicked outside the Rig tab
- **Reported:** 21 Dec 2026: the viewport hides the bones, so there's no way to click one.
- **Confirmed:** the skeleton showed, and joints could be picked, only in Studio › Rig. Elsewhere the model covered the bones and a click on a joint selected the model.
- **Fix (v11.11):** a Bones button shows the skeleton with joint dots over the model in every Studio tab and lets a click pick the bone.

## [#380](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/380) Textures › Clear fails with an error and leaves the textures on
- **Found:** 21 Dec 2026, in the iPad audit (every device is affected).
- **Cause:** since v9.22 two functions are called `restore`; the motion-path editor's, declared inside a block, replaces the texture one, so Clear throws "Cannot read properties of undefined (reading 'get')". Regression of #22.
- **Fix (v11.10):** the motion-path editor's function is now `mpRestore`; Clear puts the model's own materials back.

## [#381](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/381) 4:3 iPads get the foldable-phone layout
- **Found:** 21 Dec 2026, in the iPad audit. Screens with an aspect of 0.75 to 1.34 are treated as foldables, which takes in every 4:3 iPad (iPad 9th gen and earlier, iPad Air 3, iPad mini 5, iPad Pro 12.9"). The panel is docked at half the screen, and in portrait the Studio tool bar is cut off.
- **Fix (v11.10):** an iPad is never treated as a foldable.

## [#382](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/382) iPad Pro 12.9" portrait: Inspector tab labels cut off
- **Found:** 21 Dec 2026, in the iPad audit. "Textur…" and "Materi…" at 1024 × 1366; #201 and #169 back at this size.
- **Fix (v11.10):** every tablet uses the small tab labels.

## [#383](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/383) The Animated demo and Torus knot samples keep the previous model's message
- **Found:** 21 Dec 2026, in the iPad audit. Regression of #192.
- **Fix (v11.10):** both built-in samples say they opened.

## [#384](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/384) Auto rig: the Parrot gets a 6-joint chain on a fresh start
- **Found:** 21 Dec 2026, in the iPad audit. Chain every time on a fresh start; a full 26-joint bird later in a session. Also: Michelle (static) gets a chain, the flying Stork gets no legs.
- **Fix (v11.10):** the model's own animation is held at rest while Auto rig looks at it (same result every time); a flat, wing-spread shape that looks more like a bird than any other animal is a bird; legs trailing straight back are found. Parrot 26 joints, Stork 26.

## [#385](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/385) Studio › Scene: redo wraps onto its own line
- **Found:** 21 Dec 2026, in the iPad audit (iPad Pro 11" landscape, 4:3 iPads).
- **Fix (v11.10):** Add model, undo and redo share one row.

## [#376](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/376) An FBX from Unreal opens but nothing shows
- **Reported:** 21 Dec 2026, with whisper.fbx and screenshots (it shows in Substance Painter; in Paradigm the view is empty, 0 triangles drawn, and 1_albedo.tga and 1_normal.tga are reported missing).
- **Cause:** three together. The skinned mesh's bounds were measured where the file places it (about 150 m from the origin, its spot in the Unreal level), before Paradigm centred the model, and were kept, so the mesh was culled. Its vertex colours are black everywhere and were used for shading. The two missing textures stayed on the material as empty images, which draw black.
- **Fix (v11.08):** skinned bounds are dropped after centring and measured again; vertex colours that are black everywhere aren't used for shading; a missing texture is taken off its material until it's added.

## [#374](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/374) Unreal Engine packed texture maps are not read correctly
- **Reported:** 21 Dec 2026, with screenshots of the same model in Paradigm (saturated red, green, blue and pink areas) and in Unreal Engine 5 (gold metal, a glass visor, a wooden base).
- **Cause:** only _ORM, _ARM and _RMA were read as packed, all as ORM, so RMA's channels were used in the wrong order; MRA, MRAO and RMAO weren't recognised and fell through to base colour; and any unrecognised image became the base colour, replacing a correctly named one if it was read later.
- **Fix (v11.07):** packed maps in any channel order are rearranged into ORM; an unrecognised image doesn't replace a named base colour. Masks that drive an Unreal material graph (material layers, tints) aren't a PBR channel, so they're left out rather than recreated (see KNOWN_ISSUES).
- **Status:** open until checked on the reporter's model.

## [#369](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/369) Auto rig: the torus knot sample is rigged as a person
- **Found:** 17 Dec 2026, in the smoke test on the maintainer's machine (WebGPU). Headless (WebGL) the same model got a chain.
- **Cause:** a person is chosen from the pictures when the people finder is at least 60% sure, nothing looks like an animal, the model is taller than long, and its shape is a person's or a chain. A torus knot's pictures crossed 60% on that machine.
- **Fix (v11.06):** when the shape is a chain, the pictures must be 85% sure. Person, four-legged and bird test models are unchanged.

## [#362](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/362) The Effects chip switches to Lighting without the blur
- **Reported:** 17 Dec 2026, with a screen recording.
- **Cause:** v11.00's blur (#348) was only on the workspace buttons and the E key; the Effects chip, and the L and I keys, called the switch directly.
- **Fix (v11.04):** every switch goes through the blur, then does what the chip asks (opens Lighting › Render). Also fixed: since v11.03 the Controls gear sat next to the workspace switch when entering Studio, so leaving Studio put the switch back at the far right of the top bar.

## [#359](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/359) Gaps in the settings panel
- **Reported:** 17 Dec 2026, with screenshots of the Textures and Controls tabs.
- **Cause:** the tab icons wrap at a fixed size, leaving the second row part-empty; lists marked to be at most 62% wide (.zs3) stopped short of the v10.00 control column, cutting their text.
- **Fix (v11.03):** tab buttons grow to share each row; lists fill their column.

## [#357](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/357) The browser's right-click menu and text highlighting appear over the app
- **Reported:** 17 Dec 2026, with screenshots: right-clicking Paradigm's menu opened the browser's own menu on top of it, and dragging highlighted the Outliner's text.
- **Fix (v11.02):** the browser's context menu is blocked everywhere except text fields and the message log; interface text can't be selected (user-select: none), except fields and the log.

## [#356](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/356) Tooltips and labels cut off at panel edges
- **Reported:** 17 Dec 2026, with a screenshot of the Appearance tab's tooltip clipped by the Studio panel (whose rounded card clips what overflows it, since v11.00).
- **Fix (v11.02):** tooltips are one floating element above everything, placed under (or above) the control and kept inside the window. A scan of every panel tab, in every workspace, at 1600 px and on a phone, found labels cut short by the v10.00 layout; they were shortened, with the full wording in their tooltips.

## [#342](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/342) Walk along a path: the body doesn't turn to face where it's going
- **Reported:** 17 Dec 2026, with a screen recording: Gwen's walk followed the S-bend but kept facing one way.
- **Cause:** the walk in the recording was "Walk forward (curve left) (S-bend)": the S-bend was laid over a walk that had already been bent along the curve-left path. The path's distance and the body's turn were measured from the bent walk, so they didn't match: the hips faced up to 40° away from where they were going. Separately, "Turn on the spot" with a walk that moves forward kept the forward steps with the body held still, so it slid backwards 0.66 m as it turned.
- **Fix (v10.03):** a path is always laid along the straight walk it came from (remembered by name), and its name no longer stacks. Turning on the spot with a moving walk first makes the same walk on the spot.
- **Checked:** person and fox, all path options (curve left and right, circle left and right, S-bend, drawn path, turns left, right and round): the hips face within 4° of the way they go on average (11° at most, the walk's own hip swing); turns move 0.

## [#340](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/340) Gallop: the body jumps upwards at frame 21
- **Reported:** 17 Dec 2026, with a screenshot of the dog at frame 21 (of 25, 60 fps) and the kinked motion paths.
- **Cause:** the rise during each flight was a half sine, which starts at full speed, so the body changed from sinking to rising between two frames (head path jolt 2.2). A flight one frame long gave a small blip. The v10.01 hip lowering (#338), worked out frame by frame, wobbled by a few millimetres.
- **Fix (v10.02):** the flight rise is a squared sine, blurred over about a tenth of the stride; flights shorter than about a twentieth of the stride add nothing; the hip lowering is computed for every frame first, widened, then blurred.
- **Checked:** dog gallop: head jolt 2.2 → 1.1, paws 1.6 → 1.0, planted paws on the ground; fox gallop and trot smoother; walk unchanged.

## [#338](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/338) Gallop pops, and the hind paws leave the ground while they push back
- **Reported:** 17 Dec 2026, with a screen recording of a dog's gallop.
- **Causes:** (1) with the body raised between strides, a paw near the end of its push was asked to reach further than its leg could; the soft reach (#309, #335) then held it short, in the air. (2) The swing added a forward reach of 0.3 of a stride length (0.18 for the fore paws) on top of the swing, so each paw overshot its landing spot by about a full step, came back through the air, and landed at a speed unlike the planted paw's.
- **Fix (v10.01):** the hips are lowered just enough for every planted (or landing, or just lifting) paw to reach 95% of its leg; a planted paw gets almost no soft zone. The gallop swing is a Hermite curve leaving and landing at half the planted speed.
- **Checked:** fox gallop, left hind paw: flat on the ground through the stance (was up to 0.43 leg off it), worst path jolt 1.6 → 1.1 to 1.3. Walk and Trot unchanged (paws within 0.02 leg of the ground while pushing).

## [#336](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/336) Opened models stop being added to the Library (WebGPU)
- **Reported:** 17 Dec 2026, with a screen recording: the cardinal and the Daimler armoured car opened, but neither appeared in the Library.
- **Affected:** v9.35 to v9.40, with the WebGPU engine (the default where the browser has it). Screenshots and other captures on WebGPU failed too.
- **Cause:** the v9.35 freeze fix (#319) marked each capture target with `rt.userData.cap = 1`. three.js render targets have no `userData`, so this threw *Cannot set properties of undefined (setting 'cap')*. The library thumbnail is made before the model is saved, so the save never ran, and nothing said so.
- **Fix (v10.00):** capture targets are kept in a WeakSet instead. A thumbnail that fails or takes over 12 s no longer stops the model being saved; it is saved without a picture.
- **Checked:** headless with WebGPU, an opened model now appears in the Library with its thumbnail (before: the Library stayed unchanged and the page error was logged); WebGL unchanged.

## [#335](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/335) Walk: the knee flicks just before the heel lands
- **Cause:** the soft reach added in v9.32 (#309) only started easing the leg in the last 6% of its reach, so the knee still straightened quickly in the frame or two before the heel landed.
- **Fix (v10.00):** the soft zone starts at 84% of the reach. Knee jerk in the test walk 2.0 to 1.28 (1 = perfectly smooth), feet .78, run unchanged.

## [#312](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/312) An upright flying bird's wing joints start at its rump
- **Cause:** each wing station took the middle of everything at that distance from the body; a cardinal flying upright with its tail fanned wide had tail feathers at those distances, which pulled the root down to the rump.
- **Fix (v10.00):** only what is in front of the hips counts as wing, and the root and first joint follow the front half of the feathers (the leading edge). The parrot's fit is unchanged.

# Bug log

Every bug found during development, with its cause and fix. Newest first. Each bug also has a GitHub issue with the `bug` label.

Status values:
- **Fixed**: the fix is in a released version.
- **Fixed before release**: found and fixed during development, never in a public release.
- **Open**: not fixed yet.

When a bug is fixed, older version folders in `versions/` are left unchanged, so the bug may still be present there.

## Summary

| Issue | Bug | Affected | Fixed in | Status |
|---|---|---|---|---|
| [#369](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/369) | Auto rig: the torus knot sample is rigged as a person | v9.31 and later (WebGPU machines) | v11.06 | Fixed |
| [#362](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/362) | The Effects chip (and L, I keys) switch without the blur | v11.00 to v11.03 | v11.04 | Fixed |
| [#359](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/359) | Gaps in the settings panel (tab row, lists) | v10.00 and later | v11.03 | Fixed |
| [#357](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/357) | The browser's right-click menu and text highlighting appear over the app | all | v11.02 | Fixed |
| [#356](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/356) | Tooltips and labels cut off at panel edges | v10.00 and later | v11.02 | Fixed |
| [#342](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/342) | Walk along a path: the body doesn't turn to face where it's going | v9.x and later | v10.03 | Fixed |
| [#340](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/340) | Gallop: the body jumps upwards at frame 21 | v9.19 and later | v10.02 | Fixed |
| [#338](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/338) | Gallop pops, and the hind paws leave the ground while they push back | v9.19 and later | v10.01 | Fixed |
| [#336](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/336) | Opened models stop being added to the Library (WebGPU) | v9.35 to v9.40 (WebGPU) | v10.00 | Fixed |
| [#335](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/335) | Walk: the knee flicks just before the heel lands | v9.32 and earlier | v10.00 | Fixed |
| [#312](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/312) | An upright flying bird's wing joints start at its rump | v9.29 and later | v10.00 | Fixed |
| [#331](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/331) | "All versions" opens a 404 page | v8.x and later | v9.40 (site) | Fixed |
| [#328](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/328) | The elephant looks like it is walking backwards | v9.30 and later | v9.38 | Fixed |
| [#326](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/326) | Generated rigs and animations aren't symmetrical (dolphin front fins) | v9.30 and later | v9.38 | Fixed |
| [#324](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/324) | After Simplify › Keep, the edges and vertices stay on the model and can't be turned off | v9.36 and earlier | v9.37 | Fixed |
| [#322](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/322) | A guppy's fins and tail are missing with WebGPU | v9.35 and earlier (WebGPU) | v9.36 | Fixed |
| [#319](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/319) | The view freezes after Recognise automatically or after opening a model with WebGPU | v9.31 (recognition), earlier (thumbnails) | v9.34 (recognition), v9.35 (opening) | Fixed |
| [#309](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/309) | Walks are stiff and the feet pop at lift-off | v9.31 and earlier | v9.32 | Fixed |
| [#315](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/315) | A person standing sideways in the file is not recognised (Spider-Gwen rigged as a chain) | v9.30 | v9.31 | Fixed |
| [#301](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/301) | A motion from a video breaks the model: the back of the head is left behind | v9.25 and earlier | v9.31 | Fixed |
| [#312](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/312) | Bird rig: joints don't mirror (fixed); a bird flying upright gets its wings rooted at the hips | v9.29 and earlier | v9.30 (mirroring) | Mirroring fixed; wing fit open |
| [#305](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/305) | Generated gallop (and other quick gaits) pop | v9.27 and earlier | v9.28 | Fixed |
| [#304](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/304) | Rig: a T-pose's arms traced down the body; recognition from shape alone | v9.26 and earlier | v9.27 | Fixed; to confirm on the reported model |
| [#301](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/301) | A video motion tips the head down, showing parts of a model that don't follow the head | v9.25 and earlier | v9.26 | Fixed (motion); model check pending |
| [#300](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/300) | Delete key flickers while an animation plays | v9.25 and earlier | v9.26 | Fixed |
| [#296](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/296) | Turning on the spot: the feet slide round | v9.19 to v9.24 | v9.25 | Fixed |
| [#280](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/280) | Animate panel: a long motion name pushes Make it off the edge | v9.07 to v9.18 | v9.19 | Fixed |
| [#275](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/275) | Dinosaurs not recognised; several figures rigged as one | all with rigging | v9.18 | Fixed |
| [#273](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/273) | Four-legged animals move wrongly | v9.08 to v9.16 | v9.17 | Fixed |
| [#266](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/266) | Ready-made animations fold up Mixamo characters | v9.07 to v9.14 | v9.15 | Fixed |
| [#263](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/263) | Motion relay: shared motions can't be sent (preflight fails) | v9.13 relay | relay update (v9.14) | Fixed |
| [#256](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/256) | glTF files with specular-glossiness materials don't open | all | v9.11 | Fixed |
| [#255](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/255) | Ready-made animations look unnatural | v9.07 to v9.09 | v9.10 | Fixed |
| [#248](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/248) | Rig: hips and thigh joints placed far too high | v8.25 to v9.05 | v9.06 | Fixed |
| [#243](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/243) | Rig: the view keeps turning with the mouse after clicking a joint | v8.19 to v9.03 | v9.04 | Fixed |
| [#241](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/241) | Export fails when a texture file is missing | all with glTF export | v9.03 | Fixed |
| [#240](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/240) | Models with a skeleton: the box goes wrong, and moving the mesh does nothing | all with the Studio | v9.03 | Fixed |
| [#237](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/237) | Vertex and edge settings slide under the shape chips in the Studio; other floating pieces overlap on tablets and phones | v9.00, v9.01 (desk); older on tablets and phones | v9.02 | Fixed |
| [#224](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/224) | Models added in the Studio get no detail levels | v8.00 to v8.21 | v8.22 | Fixed |
| [#221](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/221) | Rig: pressing on a bone and dragging turns the view instead of the bone | v8.19 | v8.20 | Fixed |
| [#218](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/218) | Every export fails in v8.17 and v8.18: "Maximum call stack size exceeded" | v8.17, v8.18 (dev only) | v8.19 | Fixed before release |
| [#216](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/216) | Adding a model: "Opened …" replaces the "Added …" message | v8.17 | v8.18 | Fixed |
| [#213](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/213) | Show differences isn't drawn for animated meshes | v8.01 to v8.16 | v8.17 | Fixed |
| [#212](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/212) | A duplicated animated model moves with the original's skeleton | v8.00 to v8.16 | v8.17 | Fixed |
| [#211](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/211) | Added models keep their own units | v8.00 to v8.16 | v8.17 | Fixed |
| [#21](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/21) | Models with several texture files can't be fully textured | v1.01 to v2.00 | v2.01 | Fixed |
| [#208](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/208) | The browser tab says Paradigm v6.20 in every version since v6.20 | v6.20 to v8.15 | v8.16 | Fixed |
| [#207](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/207) | Effects switched on in Lighting keep applying in View with no sign | v8.15 and earlier | v8.16 | Fixed |
| [#206](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/206) | iPad portrait: the closed panel can still be reached with Tab | v8.15 and earlier | v8.16 | Fixed |
| [#205](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/205) | Lighting: picking an environment clears the status line | v8.15 and earlier | v8.16 | Fixed |
| [#204](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/204) | Ray tracing: Save PNG gives no hint that the image is still noisy | v8.15 and earlier | v8.16 | Fixed |
| [#203](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/203) | Video size says "Reduced from 3731 × 2160" when it went up to 3732 | v8.15 and earlier | v8.16 | Fixed |
| [#202](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/202) | Vertex counts depend on the file format | v8.15 and earlier | v8.16 | Fixed |
| [#201](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/201) | iPad landscape: the Inspector tab reads "Materi…" | v7.11 to v8.15 | v8.16 | Fixed |
| [#200](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/200) | Library: Restore wraps, saved models come after the samples, arrows show with no results | v8.15 and earlier | v8.16 | Fixed |
| [#199](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/199) | The Triceratops sample thumbnail has an old toolbar in it | v8.15 and earlier | v8.16 | Fixed |
| [#198](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/198) | The same icon stands for different things | v8.15 and earlier | v8.16 | Fixed |
| [#197](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/197) | Format lists are out of date after v8.15 | v8.15 and earlier | v8.16 | Fixed |
| [#196](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/196) | The S key opens Lighting, and the shortcut list is incomplete | v8.15 and earlier | v8.16 | Fixed |
| [#195](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/195) | Escape doesn't leave clean view while ray tracing, and the ray-tracing bar shows in it | v8.15 and earlier | v8.16 | Fixed |
| [#194](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/194) | Studio: actions that need a selection do nothing without one | v8.15 and earlier | v8.16 | Fixed |
| [#193](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/193) | Default lighting blows white materials out to flat white | v8.15 and earlier | v8.16 | Fixed |
| [#192](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/192) | Most file opens give no confirmation, and the old model's message stays | v8.15 and earlier | v8.16 | Fixed |
| [#191](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/191) | Foldables and landscape phones: the side panel covers the bottom toolbar | v8.15 and earlier | v8.16 | Fixed |
| [#190](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/190) | iPad portrait: the panel's close button can't be tapped | v8.15 and earlier | v8.16 | Fixed |
| [#189](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/189) | OBJ, FBX, Unity and Unreal exports re-save JPEG textures as PNG, about 8x larger | v8.15 and earlier | v8.16 | Fixed |
| [#188](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/188) | A glTF with a missing .bin asks Paradigm's server for it by name | v8.15 and earlier | v8.16 | Fixed |
| [#185](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/185) | The workspace button turns purple in Lighting, Inspect and Studio | v6.00 to v8.12 | v8.13 | Fixed |
| [#184](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/184) | Built-in samples export in millimetres by default; their FBX opens 1,000 times too small | v7.06 to v8.12 | v8.13 | Fixed |
| [#183](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/183) | Blender setup script: environment half a turn out and turned the wrong way; key light almost off | v8.09 to v8.12 | v8.13 | Fixed |
| [#182](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/182) | OBJ, STL, PLY, 3MF and USDZ exports of animated models come out in the bind pose | v7.06 to v8.12 | v8.13 | Fixed |
| [#181](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/181) | Animated models fall apart in Blender when exported as FBX (also the Unity and Unreal exports) | v8.05 to v8.12 | v8.13 | Fixed |
| [#165](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/165) | Ray-traced stills never start on animated models | v6.17 to v7.12 | v8.00 | Fixed |
| [#179](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/179) | Key light shadow cut off with a straight edge when the light is low | v6.07 to v8.11 | v8.12 | Fixed |
| [#177](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/177) | Graphics memory not freed when another model opens (textures, skeletons) | up to v8.10 | v8.11 | Fixed |
| [#176](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/176) | Export › 3D model shows the picture's size note | v7.06 to v8.08 | v8.09 | Fixed |
| [#175](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/175) | Bottom tool bars show scrollbars when a button is hovered (Windows) | v6.00 to v8.07 | v8.08 | Fixed |
| [#173](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/173) | Studio tool bar too wide on upright iPhones | v8.00 to v8.06 | v8.07 | Fixed |
| [#171](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/171) | FBX: cut-out materials (leaves) exported without their transparency | v8.04 to v8.05 | v8.06 | Fixed |
| [#170](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/170) | Messages hidden behind the ray-tracing bar | v6.11 to v8.05 | v8.06 | Fixed |
| [#169](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/169) | Inspector "Materials" tab label cut off on iPad portrait | v7.11 to v8.05 | v8.06 | Fixed |
| [#168](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/168) | Header buttons pushed off screen at 1024 px; "X-ray" wraps at 1280 px | v8.00 to v8.05 | v8.06 | Fixed |
| [#164](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/164) | View freezes on WebGPU (stays on the previous model; ray tracer stuck at 0) | v6.20 to v8.05 | v8.06 | Fixed |
| [#161](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/161) | Viewport freezes when switching to the Inspector or after exporting a picture | v7.02 to v7.11 | v7.12 | Fixed (Inspector); export guarded |
| [#160](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/160) | Phones: header and view bar overcrowded; tab labels cut off | v6.00 to v7.10 | v7.11 | Fixed |
| [#159](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/159) | Inspector: long tooltips cut off at the panel's edge | v6.00 to v7.10 | v7.11 | Fixed |
| [#157](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/157) | After saving an export, the header Open button reads "Open GLB" and the saved file's Open button does nothing | v6.14 to v7.08 | v7.09 | Fixed |
| [#156](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/156) | Persp button not highlighted after switching back from Ortho | v1.02 to v7.07 | v7.08 | Fixed |
| [#153](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/153) | Performance stats: Triangles several times the face count on WebGPU | v6.16 to v6.25 | v7.00 | Fixed |
| [#146](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/146) | Text sizes inconsistent on iPhone in landscape | v6.00 to v6.21 | v6.22 | Fixed |
| [#143](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/143) | Performance dips with WebGPU effects on an animated model | v6.18 to v6.19 | v6.20 | Improved |
| [#140](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/140) | Vertex size doesn't change on WebGPU | v6.16 | v6.17 | Fixed |
| [#133](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/133) | Turntable video and Shot close the app on iPhone | v6.08 to v6.12 | v6.13 | Fixed |
| [#132](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/132) | Rotating a phone while ray tracing squeezes the picture | v6.11 to v6.12 | v6.13 | Fixed |
| [#131](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/131) | Ray tracing fails with the built-in studio room ("Can not resolve #include <cube_uv_reflection_fragment>") | v6.11 | v6.12 | Fixed |
| [#129](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/129) | Studio: a rectangle of the background colour below the desktop panel | v6.08 to v6.09 drafts | v6.08 | Fixed before release |
| [#118](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/118) | Library: storage errors are silent | v2.00 to v6.05 | v6.06 | Fixed |
| [#117](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/117) | Library: two different models with the same name and size overwrite each other | v2.00 to v6.05 | v6.06 | Fixed |
| [#114](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/114) | Animated models show no vertices or edges | v1.01 to v6.03 | v6.04 | Fixed |
| [#111](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/111) | Studio dock squeezed on landscape phones when the panel opens | v6.00 to v6.01 | v6.02 | Fixed |
| [#108](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/108) | Old icon in the taskbar, and no icon on the browser tab | v6.00 | v6.01 | Fixed |
| [#106](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/106) | Studio: performance stats cover the preset buttons on phones | v6.00 | v6.01 | Fixed |
| [#104](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/104) | Typing in a text box triggers keyboard shortcuts | v1.01 to v5.17 | v6.00 | Fixed |
| [#95](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/95) | Export dialog's top cut off on iPhone | v5.02 | v5.15 | Fixed |
| [#90](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/90) | Detail levels stay on the graphics card after opening another model | v5.11 | v5.12 | Fixed |
| [#85](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/85) | Samples menu cut off on phones; Android repaints the colours | v4.00 to v5.09 | v5.10 | Fixed |
| [#82](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/82) | Rotation sometimes stutters; Extreme tree warning is an unreadable oval | v5.04 to v5.07 (stutter), v4.02 to v5.07 (warning) | v5.08 | Fixed |
| [#77](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/77) | Landscape, rail on the right: stats stretch across the pills; slide animations look like glitches | v5.05 | v5.06 | Fixed |
| [#72](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/72) | Vertices missing on parts of models, drawn as squares | v5.00 to v5.03 | v5.04 | Fixed |
| [#69](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/69) | iPhone: bottom bar cut off in portrait; name clipped by the screen corner in landscape | v5.02 (installed app on iPhone) | v5.03 | Fixed |
| [#67](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/67) | Phones: empty strips around the 3D view in the installed app | v4.00 to v5.01 on iPhone (installed app) | v5.02 | Fixed |
| [#63](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/63) | GPU memory shows NaN; phone header shows v4.05 | v5.00 dev build | v5.00 | Fixed before release |
| [#62](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/62) | Lighting and shading differ from v4.05 after the three.js r187 port | v5.00 dev build | v5.00 | Fixed before release |
| [#61](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/61) | Draco and KTX2 decoders fail after the three.js r187 port | v5.00 dev build | v5.00 | Fixed before release |
| [#49](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/49) | Old versions load CDN scripts with no integrity check and no script lockdown | v1.01 to v3.02 | v4.04 (patched in place) | Fixed |
| [#46](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/46) | Phone: stats readout covers the vertex and edge settings | v4.00 to v4.02 on touch screens | v4.03 | Fixed |
| [#43](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/43) | iPhone landscape: double gap on the left of the button rail | v4.00 on iPhone (Chrome) | v4.01 | Fixed |
| [#41](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/41) | Mobile layout: top bar wraps, controls too large, overlays collide, views bar cut off | v3.05 on phones (earlier versions similar) | v4.00 | Fixed |
| [#38](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/38) | Face, vertex and edge counters show double the real numbers | v3.03, v3.04 (earlier very likely) | v3.05 | Fixed |
| [#33](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/33) | Black screen when the browser drops the 3D view | v1.01 to v3.02 | v3.03 | Fixed |
| [#22](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/22) | Clear in the Textures panel breaks the 3D view | v1.01 to v2.00 | v2.01 | Fixed |
| [#23](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/23) | OBJ + MTL fails: `setMaterialOptions is not a function` | v2.01 dev build | v2.01 | Fixed before release |
| [#24](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/24) | Viewer fails to start: `mk` declared twice | v2.00 dev build | v2.00 | Fixed before release |
| [#11](https://github.com/polarisXLVI/Paradigm-3D-Viewer/issues/11) | Camera moves when changing focal length | v1.02 | v2.00 | Fixed |

---

## #331: "All versions" opens a 404 page
- **Found:** by the maintainer, with a screen recording: menu › All versions from v9.34 opened GitHub's "404 File not found".
- **Cause:** the link goes to `/versions/`, a folder with one sub-folder per version but no page of its own.
- **Fix (v9.40):** the home-page builder also writes `versions/index.html`, which forwards to the list of versions on the home page. As the link's address didn't change, it works from every version, old ones included.
- **Verified:** `versions/index.html` is built with the home page and points at its Versions list.

---

## #328: The elephant looks like it is walking backwards
- **Found:** by the maintainer, with a screen recording of an elephant's Walk.
- **Cause:** the four-legged fit takes the head end to be the end whose last fifth reaches highest (a head is carried above the rump). An elephant's front fifth is mostly trunk and tusks, hanging low, so the rump won: the head joints went on the rump, the tail joints down the trunk, and every gait ran towards the tail.
- **Fix (v9.38):** a second cue, how much of the body sticks out past each pair of legs (head and neck against the tail). When the two cues disagree, bulk wins if it is at least twice as much on one side.
- **Verified:** the elephant's head joint moves from the rump (z −0.93) to the trunk (z +0.72); a fox and a horse keep their heads where they were.

---

## #326: Generated rigs and animations aren't symmetrical (dolphin front fins)
- **Found:** by the maintainer, with a screen recording of a dolphin's Swim seen from the front.
- **Cause:** in Swim, a dolphin's front fins get a mirrored stroke plus an extra up-and-down sway; the sway was added to both fins with the same sign instead of mirrored, so one fin swung 9° and the other 1°. Separately, fitted joints were never made symmetrical: each side was fitted on its own, and only joints moved by hand were mirrored.
- **Fix (v9.38):** the whole fin stroke is mirrored. With Mirror left and right on, fitted joints are made exact mirror images across the model's middle, joints down the middle are put on it, and a part found on one side only gets its twin.
- **Verified:** the dolphin's fin tips through a Swim: up to 1.6% of its size apart in v9.37, identical in v9.38. Fitted joints, worst left–right mismatch: dolphin, shark, elephant, Spider-Gwen 0.1–0.2% before, 0 after; secretary bird 26.5% before, 0 after.

---

## #324: After Simplify › Keep, the edges and vertices stay on the model and can't be turned off
- **Found:** by the maintainer, with a screen recording: Edges on during the Simplify comparison, Keep, then Edges off; the edge lines stayed.
- **Cause:** the overlay of dots and lines is built once per model and kept in a list that the Vertices and Edges buttons show and hide. The tools that change a model's shape (Simplify and Merge vertices when kept, Add model, and others) build the overlay again by starting a new list, but never took the old dots and lines off the model, so they stayed visible and no button reached them any more. Undo and Redo of those tools swapped the shape without rebuilding the overlay, so it showed the other shape.
- **Fix (v9.37):** building the overlay first removes and disposes the previous one; Undo and Redo of shape changes rebuild it.
- **Verified:** on an elephant, Edges on, Simplify to 70 %, Keep: v9.36 had 10 edge wireframes on screen (two sets) and 5 left after Edges off; v9.37 has 5, and none after Edges off.

---

## #322: A guppy's fins and tail are missing with WebGPU
- **Found:** by the maintainer, with a screen recording of guppy.glb (Sketchfab) in v9.34 with WebGPU: no fins or tail in Solid, faint in X-ray, present in Normals.
- **Cause:** the fins' and tail's materials are alpha-masked with a cut-off of 1.0, meaning "keep only what is fully opaque". three.js's WebGL engine keeps a pixel whose alpha equals the cut-off; its WebGPU engine drops it, so with WebGPU every pixel of those materials was cut away. The geometry was always there.
- **Fix (v9.36):** a material cut out at 0.99 or above is given glTF's default cut-off, 0.5, when a model is opened or added. In WebGL it looks the same as before; in WebGPU the fins appear.
- **Verified:** with WebGPU on the maintainer's computer (a diagnostic copy of v9.36): the guppy's fins and tail fan show; in WebGL they look as they did.

---

## #319: The view freezes after Recognise automatically (and sometimes after opening a model) with WebGPU
- **Found:** by the maintainer, with a screen recording on WebGPU: after opening a guppy the view kept showing the previous model (the stats said 0 triangles drawn), and after Place joints on a tiger shark the joints never appeared and dragging didn't move the view.
- **Cause:** a picture of the view in WebGPU is drawn into a picture target and read back from the graphics card. The first read-back from a new target could wait for ever. Until it finished, picture-taking stayed switched on and the renderer stayed aimed at the target, so every frame was drawn off-screen. v9.31's Recognise automatically takes pictures of the model before placing joints, and opening a model takes a library thumbnail, so either could freeze the view.
- **Fix (v9.34):** recognition uses a small WebGL renderer of its own, with its own camera and canvas, made for the moment and thrown away; the view's renderer and camera aren't touched. Every other picture of the view (thumbnails, exports) is given 3 s to read back, is drawn and read once more if it doesn't, and is then given up, so picture-taking always switches off again.
- **Verified:** reproduced on v9.32 with WebGPU in a test browser (after Place joints, picture-taking stayed on and the renderer stayed aimed at the picture); on v9.34 it switches off and the view keeps drawing through a drag. Recognition still gets 10 of 12 test models right.
- **Still froze on opening a model (v9.34, reported again):** reproduced on the maintainer's computer (Intel graphics, WebGPU) with a diagnostic copy. After the library thumbnail, the renderer's current target was the thumbnail's 320 × 240 picture: three.js's WebGPU renderer, when it draws to an output target through its tone-mapping pass, ends by making that output target its current target, and switching the output target off doesn't undo it. Every later frame went into the thumbnail; drawing a frame by hand didn't reach the screen either, until the target was cleared.
- **Fix (v9.35):** after every picture the renderer's own target is put back as it was, and an ordinary frame never draws into a picture's target. Verified on the same computer: opening a Mosasaurus from the home screen shows it at once, and Recognise automatically on a 2.7-million-face tree places its joints in 6 s with the view live throughout.

---

## #309: Walks are stiff and the feet pop at lift-off
- **Found:** by the maintainer, with a screen recording of a man's Walk: stiff, bent arms, a rigid upper body and kinked motion paths.
- **Cause:** at the end of each step the planted foot was further behind the hips than the leg could reach. The leg solver stopped at full stretch, so for several frames the foot was dragged along the straight leg instead of staying where it should be, then snapped back the moment it lifted. The walk also landed each heel with the leg locked straight, and its swing eased in and out on a cubic, so the knee whipped to a stop. The arms barely bent (12° at the elbow).
- **Fix (v9.32):** soft reach (the leg eases in to full stretch, so the foot never jumps), hips carried 3% lower with a larger bob and a slightly shorter step, the swing eased along a sine, and livelier arms (more swing forwards than back, elbows bending about 20° and lagging the shoulder, hands trailing, shoulders rolling).
- **Verified:** the sharpest change of speed, as a multiple of the usual: walking foot 3.0 to 1.0, toes 3.2 to 1.1, knee 3.9 to 2.0; running foot 2.4 to 0.65, knee 1.9 to 1.2. The hands and head were already smooth (under 0.5) and still are.

---

## #315: A person standing sideways in the file is not recognised (Spider-Gwen rigged as a chain)
- **Found:** testing the full Spider-Gwen model the maintainer sent.
- **Cause:** the person test looks for two legs and two arms side by side across the model's width (x). Spider-Gwen faces along x in her file, so her legs and T-pose arms run along z. v9.29 hid this by reading "gwen" from the file name; v9.30 stopped reading names (#308).
- **Fix (v9.31):** the test is also tried across z. A person found that way is turned a quarter to face the front while the joints are placed, which way being the one that puts the toes in front, and the joints are turned back with the same mirror axis.
- **Verified:** Spider-Gwen gets 26 joints with her knees bending forwards; the people, animals and sea creatures tested before are unchanged.

---

## #301: A motion from a video breaks the model: the back of the head is left behind
- **Found:** by the maintainer, with a screen recording of a video-referenced motion on Spider-Gwen.
- **Cause:** each point of the surface follows the bones nearest to it. The neck's bone runs from the base of the neck up to the head joint, inside the head, so a hood, hair or the back of a large skull was nearer the neck than the head's own bone. When the head turned, those parts stayed with the neck.
- **Fix (v9.31):** the head takes everything above the neck joint within its reach (as wide as the head is tall, a little more), blending in from the neck joint to the head joint so there's no seam. Shoulders are out of its reach and stay as they were.
- **Verified:** on Spider-Gwen, of the surface above her neck, 70% now follows the head fully (28% before) and most of the rest blends between neck and head; with the head turned 50°, her whole hood turns with it.

---

## #312: Bird rig: joints don't mirror, and a bird flying upright gets its wings rooted at the hips
- **Found:** by the maintainer, with a screen recording of a red bird modelled in flight.
- **Cause (mirroring):** moving a joint mirrors it only for the shapes listed in the mirroring check: Person, Animal (four legs) and Animal (two legs and a tail). Bird (wings), added in v9.29, wasn't in the list.
- **Fix (v9.30):** birds and the new Fish or sea mammal shape mirror too.
- **Verified:** on a secretary bird, raising the left wing's wrist moved the right wrist by the same amount (0.05 of the model's height); before, it didn't move.
- **Still open:** the flying-bird fit assumes the body is level, so a bird flying upright gets its spine bunched along a diagonal and each wing rooted beside the hips instead of at the shoulder. Next: find the body line from the bird's plane of symmetry and root the wings on the upper back.

---

## #305: Generated gallop (and other quick gaits) pop
- **Found:** by the maintainer, with a screen recording of a dog's Gallop.
- **Cause:** two things. A quick gait was keyed at 30 frames a second however short its stride, so a fox's 0.42 s gallop had 13 keys and a paw folding 120° moved tens of degrees between keys; and as a paw left the ground its tilt jumped from -18° to 0 while the fold started at full speed. Nothing checked an animation for such jumps after it was made.
- **Fix (v9.28):** quick gaits get at least 36 keys a stride; the swing's tilt continues from the toe-off and its fold eases in and out; and every generated animation is checked bone by bone against the smooth path between neighbouring keys, with keys that jump well beyond the bone's usual movement eased towards their neighbours (across the loop seam too), and the hips' positions checked the same way.
- **Verified:** the largest deviation from a smooth path, in degrees: fox Gallop 94 to 7, Trot 38 to 8, Walk 16 to 8, Idle 2 to 2 (nothing to fix); a person's Walk 11 to 7, Run 25 to 9, Jump 36 to 8. The feet's movement on the ground is unchanged within a percent of the height.

---

## #304: Rig: a T-pose's arms traced down the body; recognition from shape alone
- **Found:** by the maintainer, with a screenshot of a Spider-Gwen model in a T-pose: the arm joints ran down the sides of the body.
- **Cause:** the hand was searched for only up to just above the shoulder line, so arms held out at or slightly above shoulder height were missed and the farthest point lower down (the hip) was taken as the hand. Recognise automatically used only the model's shape, which also misreads models in a flight or running pose (the three.js Horse and Parrot read as chains).
- **Fix (v9.27):** the hand is searched for up to well above the shoulders (keeping clear of the head); when the arms stretch out sideways, the shoulder line moves up to where they leave the body. Recognition reads the file's own names first (file name, stored title, part, material and bone names), with a word list for people, four-legged animals, two-legged animals, birds and chains, and the T-pose and A-pose words.
- **Verified:** a T-pose mannequin named "spider_gwen_spider_man_t-pose" reads as "a person in a T-pose" with its arms traced along the arms; the three.js Horse and Parrot, which read as chains from their shape, read as a four-legged animal and a bird from their names; a person saved lying down gets the stand-it-up tip. The reported model itself still needs checking.

---

## #301: A video motion tips the head down, showing parts of a model that don't follow the head
- **Found:** by the maintainer, with a screen recording: a walk read from a reference clip left the back of the head and an ear behind while the face tipped down and away.
- **Cause:** two things together. The movement reader places a person's ears about 20° in front of their shoulders even when they look straight ahead, and Paradigm turned the head to match, so every video motion tipped the head down. On the reported model, part of the head (hair and an ear) doesn't follow the Head bone, which the ready-made animations hide because they barely move the head.
- **Fix (v9.26):** the head's tilt is measured from the person's own usual tilt over the clip (at most 25° is taken off), and the head turns at most 60° from the chest. The model's own head weights still need checking with the model file.
- **Verified:** the same reference clip on Michelle: the Head bone leans 19° to 27° from upright in v9.25 (22° on average) and 9° to 17° in v9.26 (12° on average); the chest is unchanged.

---

## #300: Delete key flickers while an animation plays
- **Found:** by the maintainer.
- **Cause:** the Delete key button is enabled whenever the playhead sits on a key, and that was checked on every frame of playback, so it switched on and off as keys went by (its shelf button followed it).
- **Fix (v9.26):** it stays off for as long as an animation plays, with "Pause to delete a key" as its tip, and is checked again on pause.
- **Verified:** a Walk on the Xbot model, sampled 40 times while playing: the button was enabled in 22 of them in v9.25 and in none in v9.26; paused on a key, it is enabled.

---

## #296: Turning on the spot: the feet slide round
- **Found:** listed as a known issue since v9.19 (Animate › Turn left, Turn right, Turn round).
- **Cause:** the turn rotated the whole skeleton about the hips, key by key, so feet planted on the floor were carried round with it.
- **Fix (v9.25):** after the body is turned, every key is posed again: each foot stays where it was set down, and the feet step round in turn (a diagonal pair at a time for four-legged animals), lifted and swung to a spot a little ahead of the body; the legs bend to reach with a two-bone reach that keeps the knee pointing the way it did.
- **Verified:** an Idle turned a quarter, a quarter the other way and a half: the planted feet slid 0.11, 0.11 and 0.25 of the body's height in v9.24, and 0.01, 0.01 and 0.02 in v9.25, with each foot lifted for about 60 frames.

---

## #280: Animate panel: a long motion name pushes Make it off the edge
- **Found:** by the maintainer, in a screenshot of the Channel Box with a sideways scrollbar.
- **Cause:** the list of ready-made animations had no rule letting it shrink, so it grew as wide as its longest entry (a motion learned from a video, "From Slow Motion Dog Run Lian M (360p)").
- **Fix (v9.19):** the list shrinks to fit and cuts long names short, like the other lists in the panel, and the From a video and Remove motion buttons wrap their text.
- **Verified:** with a long learned-motion name in the list, at 1440 px in the Studio desk, v9.18 ran 218 px past the panel's edge, and v9.19 fits with no sideways scroll.

---

## #275: Dinosaurs not recognised; several figures rigged as one
- **Found:** by the maintainer, with a recording of jwe2_indominus_rex_lux.glb, where a second body stayed behind while the other one animated.
- **Cause:** the file holds two dinosaurs side by side, and the rigger treated all four parts as one long object, giving them a chain of joints. A single two-legged animal with a tail wasn't recognised either (only people and four-legged animals were).
- **Fix (v9.18):** a new recognition and fitting for two-legged animals with a tail, with Walk, Run and Idle for them. Separate figures are found by their parts' overlap: with nothing selected Paradigm asks which one to rig, and with one part clicked it rigs every part of that figure.
- **Verified:** with nothing selected, the file reports 2 figures. With the grey one clicked, it is recognised as two-legged, 19 joints are fitted, all 3 of its parts are skinned, and it walks, runs and idles (docs/screenshots/v9.18-dinosaur.png).

---

## #273: Four-legged animals move wrongly
- **Found:** by the maintainer, with screen recordings of a dog's Walk and Run and a slow-motion dog run for reference: "quadripedal animations look REALLY wrong".
- **Cause:** the animal gaits were built like a person's walk on four legs. The paws stayed stiff, the body stayed flat and still, the walk's stride was too long, and Run was a trot, while a running dog gallops. Separately, the movement reader (MediaPipe Pose) guesses a person on an animal, and the result was kept.
- **Fix (v9.17):** the gaits were rebuilt from veterinary gait studies and animators' notes on quadrupeds. Paws fold at the wrist and hock. Walk uses a dog's lateral order, Trot was added, and Run became a rotary gallop with back flexion and extension. The head and tail counter the back, and the idle wags its tail. A video the reader is unsure of throughout is refused.
- **Verified:** side-on filmstrips of the dog's walk and gallop (docs/screenshots/v9.17-dog.png), and the regression tests.

---## #266: Ready-made animations fold up Mixamo characters
- **Found:** by Claude, studying the maintainer's Mixamo reference animations: Run, Idle and Jump crumpled the X Bot character.
- **Cause:** Mixamo FBX files carry an empty copy of each bone, hanging from it with the same name. Keys are matched to bones by name, so the copy's identity rotation overwrote the real bone's and the limbs pointed up.
- **Fix (v9.15):** a bone with the same name as the bone it hangs from (and no bones below it) is renamed with `_end`. A Mixamo spine without a Chest also uses its top spine bone as the chest.
- **Verified:** on the X Bot, Run, Idle and Jump measure like a body again (knees 4–110°, thighs swinging forwards and back, arms down at the sides), and the dog, the man and the soldier are unchanged.

---

## #263: Motion relay: shared motions can't be sent
- **Found:** by Claude, testing the live site against the running relay: "Failed to fetch".
- **Cause:** the relay answered the browser's preflight check (OPTIONS) with a 204 that carried a body, which a Cloudflare Worker refuses to build, so the check failed and nothing could be sent. Motions stayed safely queued on each device.
- **Fix:** the preflight gets an empty 204 with the CORS headers (`tools/motion-relay/worker.js`).
- **Verified:** the relay run locally answers the preflight 204 with the site allowed, files a well-formed motion (200) and refuses a GET (405). Then on the running Worker (15 Dec, after setting its `REPO` to the actual repository, `polarisXLVI/Motion-relay`): a test motion sent from the live site came back 200 and was filed in the repository.

---

## #256: glTF files with specular-glossiness materials don't open
- **Found:** by the maintainer ("this model needs KHR_materials_pbrSpecularGlossiness, which Paradigm does not support yet").
- **Cause:** three.js dropped this older material extension, and Paradigm refuses files that require an extension it can't read.
- **Fix (v9.11):** a loader plugin turns each specular-glossiness material into a physical material: diffuse → colour, specular → specular colour, and a roughness picture made from the glossiness in the specular-glossiness picture's alpha (1 − glossiness × factor).
- **Verified:** a box using only this material type opens with its colour, specular and roughness pictures (roughness 255 → 126 → 0 across a glossiness ramp), and survives GLB and USDZ export; the GLB reopens with all three.

---

## #255: Ready-made animations look unnatural
- **Found:** by the maintainer (screen recording).
- **Cause:** each joint was turned by its own sine wave, all in step; feet weren't placed (so they slid and floated), the hips didn't carry weight, keys were linear between few poses, and left and right mirrored each other.
- **Fix (v9.10):** a new generator: foot paths from the phases of a real gait reached with two-bone leg IK; pelvis height, side shift, drop and twist from the stance; counter-rotation in the spine; arms, forearms and hands lagging (overlap); head held steady; eased curves through key poses; anticipation, a ballistic arc and landing squash in the jump; an asymmetric idle. Sampled at 30 frames a second.
- **Verified:** filmed frame by frame from the front and side on the reported man and on a box-built dog: planted feet stay still, knees and elbows bend the right way, and nothing passes through the body.

---

## #248: Rig: hips and thigh joints placed far too high
- **Found:** by the maintainer (screenshot: Hips and UpLeg at the navel on a man in shorts).
- **Cause:** fitting used only the model's corner points. Shorts made of a few big faces have no corners in the middle, so the first "empty" height below the waist was the top of the shorts, and that was taken as the crotch. The thigh joints were then put 2% of the height below it, where a body's hip joints are about 5% above.
- **Fix (v9.06):** the surface is sampled evenly by area (up to 150,000 points); the crotch is the height with the most downward-facing surface in the middle between 30% and 64% of the height (falling back to the first height, looking down from the waist, where the middle isn't closed front and back); the hip joints go 4.5% of the height above it, the pelvis 7%, and the knees 60% of the way up to it.
- **Verified:** the reported man_base_mesh.glb: Hips 60% → 54% of the height (waistband), thighs 56% → 52%, knees 30% → 28%. A box-built figure (legs end at 47% of its height): Hips 60% → 55%, thighs 56% → 52.5%. The armoured test figure, against its hand-made rig, in a T-pose and with arms 40° and 70° down: all joints average 2.5–3% of its height off.

---

## #243: Rig: the view keeps turning with the mouse after clicking a joint
- **Found:** by the maintainer (video).
- **Cause:** while placing joints, the release of every short click on the view was stopped from going further, so the Studio's own click handling wouldn't undo the joint pick. The view's orbit listens for releases on the whole page; it never heard this one, so it thought the button was still down and turned with every mouse move.
- **Fix (v9.04):** the release is no longer stopped (the joint pick doesn't need it to be). As a safety net, the orbit ends whenever the mouse moves with no button down, a pointer is cancelled, or the window loses focus.
- **Verified:** clicking a joint, then empty space, dragging a joint, dragging each handle, and clicking just beside a joint, each followed by a mouse move with no button held: v9.03 turned the view after a joint click then empty space; v9.04 never does. Holding the button still turns it, and clicking a joint still selects it.

---

## #241: Export fails when a texture file is missing
- **Found:** by the export check on the Stormtrooper .dae opened without its texture.
- **Cause:** a texture whose picture never loaded has no image, and three.js's glTF and USDZ writers stop the whole export when they meet one.
- **Fix (v9.03):** before writing, such textures are taken off the materials, and put back afterwards.
- **Verified:** the Stormtrooper without its .jpg exports to GLB with its animation, and reopens with the same length and tracks.

---

## #240: Models with a skeleton: the box goes wrong, and moving the mesh does nothing
- **Found:** by the maintainer (screenshot: a figure scaled in the Studio with a box many times its size).
- **Cause:** a mesh with a skeleton is drawn where its bones put it, and its own transform doesn't move it. Moving, turning or scaling the mesh in the Studio changed only that transform, so the model stayed put while three.js's box (kept from the first time it was asked, and turned with the mesh) moved and grew.
- **Fix (v9.03):** picking such a mesh picks the nearest group holding the mesh and its skeleton, so a move takes the bones along. The box of a mesh with a skeleton is worked out from where its vertices are in the world (up to 30,000 of them), again whenever its bones move.
- **Verified:** a rigged figure moved, turned 35° and scaled 1.5×: in v9.02 the model didn't move and the box ran from 1.98 high to 1.15 deep beyond it; in v9.03 the model moves and the box matches it within 0.01. The triceratops' box after a move matches its vertices exactly.

---

## #237: Vertex and edge settings slide under the shape chips in the Studio
- **Found:** by the maintainer (screenshot), then by a new overlap check in the audit.
- **Symptoms:** In the Studio on a computer screen, turning on Vertices or Edges opened the Vertex size and colour panel with its top 26 px under the Faces, Vertices and Edges chips. The overlap check found three more: on an iPad held upright, the Lighting presets row ran under the open Lighting panel; on a phone held sideways, a tall vertex panel ran over the Studio's tool bar at the bottom; and on phones the Studio's floating undo and redo sat half under the settings sheet. The desk's workspace buttons also stuck 1 px above the window.
- **Cause:** The vertex panel was placed at a fixed height chosen for the chips' usual place; the Studio desk (v9.00) moves the chips down for its menu bar. The presets row, the vertex panel's height and the floating undo and redo never checked what else was on screen.
- **Fix (v9.02):** The vertex panel sits under the chips wherever they are and stops (and scrolls) above any bar at the bottom; the chips and presets stop where an open side panel starts; the phone undo and redo hide while the sheet covers them. These are rechecked whenever the layout, workspace, window or panel changes.
- **Verified:** A new check looks, in every workspace, tab, Studio menu, the export dialog and the main menu, with Vertices and Edges on and off, for any control covered by something else and any two floating pieces on top of each other, at nine screen sizes from a 1920 px monitor to an iPhone SE. v9.01 had overlaps at five of the sizes; v9.02 has none (the phone settings sheet covering the bottom bar is by design).

---

## #208: The browser tab says Paradigm v6.20 in every version since v6.20
- **Found:** while fixing the v8.15 audit findings.
- **Symptoms:** The browser tab, history and bookmarks named v6.20 whatever version was open.
- **Cause:** Each version is copied from the one before, and the `<title>` was never part of the version bump; nothing checked it.
- **Fix (v8.16):** The title names the version again, and `tools/verify.py` now fails if the title or either version label in the header doesn't match the page's folder.
- **Verified:** Verify.py passes on v8.16 and flags a deliberately stale title.

---

## #207: Effects switched on in Lighting keep applying in View with no sign
- **Found:** the v8.15 audit.
- **Symptoms:** Bloom, ambient occlusion and the other effects stayed on in View, Studio and the Inspector, where no control shows them; bloom turned a white floor into a glow.
- **Cause:** Effects are part of the Lighting setup, which applies everywhere, but their controls are only in Lighting › Render.
- **Fix (v8.16):** Outside Lighting, an "Effects on" chip shows whenever an effect is on; tapping it opens Lighting › Render.
- **Verified:** Turning bloom on in Lighting and switching to View shows the chip; tapping it opens Lighting with the panel open.

---

## #206: iPad portrait: the closed panel can still be reached with Tab
- **Found:** the v8.15 audit.
- **Symptoms:** With the panel closed, Tab moved focus into its hidden controls, and screen readers read them.
- **Cause:** On tablets a closed panel is only slid off screen, so it stays in the page.
- **Fix (v8.16):** A closed panel is made inert.
- **Verified:** 41 presses of Tab with the panel closed on iPad portrait never reach it.

---

## #205: Lighting: picking an environment clears the status line
- **Found:** the v8.15 audit.
- **Symptoms:** "Loading the … environment…" was replaced by an empty status line once it loaded, so nothing confirmed it.
- **Cause:** The success handler cleared the message.
- **Fix (v8.16):** It says "The … environment is on."
- **Verified:** Choosing Venice sunset shows the message once it has loaded.

---

## #204: Ray tracing: Save PNG gives no hint that the image is still noisy
- **Found:** the v8.15 audit.
- **Symptoms:** Save PNG was offered from the first pass (5 of 64) with nothing saying the picture would keep clearing up.
- **Cause:** The button had one label throughout.
- **Fix (v8.16):** It reads "Save now", with a tip explaining the grain, until the last pass, then "Save PNG".
- **Verified:** The label and tip change as expected while ray tracing.

---

## #203: Video size says "Reduced from 3731 × 2160" when it went up to 3732
- **Found:** the v8.15 audit.
- **Symptoms:** The export window said the video had been reduced to fit the device when its width had gone up by one pixel.
- **Cause:** Video sizes are rounded to even numbers for the encoder, and any change in size was described as a reduction.
- **Fix (v8.16):** A real reduction says "Reduced … to fit this device"; rounding says "Rounded … to even numbers, which video needs".
- **Verified:** The 1280 × 741 view now reads "Rounded from 3731 × 2160 to even numbers".

---

## #202: Vertex counts depend on the file format
- **Found:** the v8.15 audit.
- **Symptoms:** FBX, OBJ and STL models showed 3 vertices per triangle (the Samba dancer: 165,960 vertices for 55,320 triangles), and glTF models counted points twice along texture seams, so the same model gave different numbers in different formats.
- **Cause:** The count was the number of points stored, and those formats store each triangle's corners separately.
- **Fix (v8.16):** Points at the same place count once, in the pill and in Model. Edges are counted the same way. This reuses the typed-array hash the edge count already ran, so it adds one pass over each mesh.
- **Verified:** The built-in torus knot and its STL export both read 7,040 vertices and 21,120 edges; the Samba FBX reads 27,850.

---

## #201: iPad landscape: the Inspector tab reads "Materi…"
- **Found:** the v8.15 audit.
- **Symptoms:** The Materials tab label was cut off at 1180 × 820.
- **Cause:** The #169 fix (10 px labels) applied below 900 px wide, but in a side pane the tabs are just as narrow on wider screens.
- **Fix (v8.16):** Tab labels are 10 px in any settings pane docked beside the model.
- **Verified:** No tab label is cut at iPad landscape, iPad portrait or the foldable size.

---

## #200: Library: Restore wraps, saved models come after the samples, arrows show with no results
- **Found:** the v8.15 audit.
- **Symptoms:** At 1280 px Restore wrapped onto its own line away from Back up; your own models came after six samples; the scroll arrows stayed when a search found nothing.
- **Cause:** The bar wrapped each button on its own, samples were added before your models, and the arrows were always shown.
- **Fix (v8.16):** Back up and Restore wrap together, your models come first, and the arrows show only when the row overflows.
- **Verified:** At 1280 px the two buttons share a row, the first card is the saved model, and the arrows hide with no matches.

---

## #199: The Triceratops sample thumbnail has an old toolbar in it
- **Found:** the v8.15 audit.
- **Symptoms:** The Library card showed an old Persp, Ortho, Front… toolbar across the model.
- **Cause:** The thumbnail was captured with the interface showing.
- **Fix (v8.16):** A new thumbnail rendered in clean view.
- **Verified:** Checked by eye.

---

## #198: The same icon stands for different things
- **Found:** the v8.15 audit.
- **Symptoms:** Inspector › Materials and View › Batch export had the same icon; so did the Studio workspace, Studio's Object tab and the Move tool.
- **Cause:** Icons were reused as tabs were added.
- **Fix (v8.16):** New icons for Materials (a material ball), Object (a cube) and the Studio workspace (shapes).
- **Verified:** Every tab and workspace icon is now distinct.

---

## #197: Format lists are out of date after v8.15
- **Found:** the v8.15 audit.
- **Symptoms:** "No 3D model found" left out STEP, IGES, BREP, VRM, USDA and USDC, and the home screen left out BREP.
- **Cause:** Each message had its own copy of the list.
- **Fix (v8.16):** One list for every message, and the home screen updated.
- **Verified:** Opening a text file names every format.

---

## #196: The S key opens Lighting, and the shortcut list is incomplete
- **Found:** the v8.15 audit.
- **Symptoms:** S opened Lighting, and the key list in Model left out E, I, Ctrl+S and Ctrl+Z.
- **Cause:** S was Lighting's key when Lighting was called Studio, and the list wasn't updated as workspaces were added.
- **Fix (v8.16):** S does nothing; the list names every key.
- **Verified:** Pressing S in View stays in View.

---

## #195: Escape doesn't leave clean view while ray tracing, and the ray-tracing bar shows in it
- **Found:** the v8.15 audit. (The audit first said Escape never left clean view; it does, except while ray tracing.)
- **Symptoms:** While ray tracing, Escape stopped the render instead of leaving clean view, and the ray-tracing bar stayed on screen in clean view.
- **Cause:** The ray tracer's own Escape handler ran first, and the bar wasn't in clean view's list of hidden things.
- **Fix (v8.16):** In clean view Escape leaves clean view first; the bar is hidden there and comes back when you leave. The exit button's tip mentions Esc.
- **Verified:** Ray tracing in clean view: the bar is hidden; Escape leaves clean view and the bar returns.

---

## #194: Studio: actions that need a selection do nothing without one
- **Found:** the v8.15 audit. (The audit listed the Object tab's buttons; those are hidden until something is selected, so the real gaps were the ones below.)
- **Symptoms:** Duplicate and Group by shortcut (Ctrl+D, Ctrl+G) and Put on the ground did nothing with nothing selected; Add collision box gave no message.
- **Cause:** They returned silently when there was nothing to act on.
- **Fix (v8.16):** They say what to select first; Add collision box says what it added and that Ctrl+Z removes it.
- **Verified:** Each shows its message with nothing selected.

---

## #193: Default lighting blows white materials out to flat white
- **Found:** the v8.15 audit.
- **Symptoms:** White materials showed as pure 255 white with no shading (a USDA cube, the FBX bunny).
- **Cause:** Standard lighting adds a key light, ambient light and the environment, which together light a white surface past 1, and Standard had no tone mapping, so it clipped.
- **Fix (v8.16):** Standard uses neutral tone mapping (Khronos PBR Neutral), which leaves colours below the highlights as they are and rolls the highlights off. Setups saved as Standard by older versions get it too; custom setups keep theirs. Tone mapping in WebGL is done in the material shaders, so it costs nothing measurable.
- **Verified:** The USDA cube has no pixels at 255 any more.

---

## #192: Most file opens give no confirmation, and the old model's message stays
- **Found:** the v8.15 audit.
- **Symptoms:** Only Draco and linked-file opens said "Opened…"; after opening an STL the previous model's message stayed.
- **Cause:** The message was only shown when there was something extra to say.
- **Fix (v8.16):** Every open says "Opened <name>."
- **Verified:** All 27 open cases in the audit say what opened.

---

## #191: Foldables and landscape phones: the side panel covers the bottom toolbar
- **Found:** the v8.15 audit.
- **Symptoms:** With the panel open, Turntable video and Shot were hidden, and the view buttons and Lighting presets ran under or off the panel's edge.
- **Cause:** Beside a docked pane, the bottom bars kept their full width and were clipped by the model's area.
- **Fix (v8.16):** Beside a docked pane the bars scroll and Lighting's bar shortens its labels (as on landscape phones); bars with more to scroll fade at that edge; on landscape phones the presets stop at the panel.
- **Verified:** Screenshots at 673 × 841 and 844 × 390 in View, Studio and Lighting: Turntable, Shot and Video all show, and nothing runs under the panel.

---

## #190: iPad portrait: the panel's close button can't be tapped
- **Found:** the v8.15 audit.
- **Symptoms:** In View, Studio and the Inspector, tapping the X did nothing at 820 × 1180.
- **Cause:** The faces, vertices and edges row stretches across the view on tablets and phones, and its empty part lay over the close button.
- **Fix (v8.16):** Only the pills and presets themselves take taps.
- **Verified:** A touch tap on the X closes the panel in all three workspaces.

---

## #189: OBJ, FBX, Unity and Unreal exports re-save JPEG textures as PNG, about 8x larger
- **Found:** the v8.15 audit.
- **Symptoms:** The Alpha Blend test model (2.3 MB GLB) exported to 18.4 MB, almost all PNG textures.
- **Cause:** Every texture was drawn to a canvas and saved as PNG, which is lossless and so stores JPEG artefacts at full cost.
- **Fix (v8.16):** Textures that came in as JPEG (from glTF's own record of the type, or the file name) go out as JPEG at quality 92; PNG textures stay PNG, so transparency and normal maps stay exact.
- **Verified:** The Alpha Blend test model's OBJ, FBX and Unreal exports went from 18.4 MB to 2.3 MB; the Damaged Helmet's OBJ textures come out as JPEG (2.5 MB in all).

---

## #224: Models added in the Studio get no detail levels

- **Cause:** detail levels were built only when a model was opened (`lodBuild` from `show`); Add model goes through `addObj`, which never asked for them. A second big model was always drawn at full detail.
- **Fix (v8.22):** `addObj` builds levels for the added model. The build doesn't cancel the first model's, skips meshes that already have levels, and counts the whole scene towards the 300,000-triangle threshold.
- **Verified:** the 2.7 million-triangle Fallen tree added to the truck FBX gets levels for its 35 meshes; in v8.21 it got none.

---

## #221: Rig: pressing on a bone and dragging turns the view instead of the bone

- **Found:** reported with a screen recording, the day v8.19 went live.
- **Cause:** v8.19 picked joints when the button came up, so the press itself went to the view's orbit control, and only a press exactly on the rotate handle's rings reached the bone.
- **Fix (v8.20):** a press within reach of a joint in the Rig tab is taken before the orbit control sees it. Dragging then moves the joint (while placing joints, in the plane facing you, mirrored) or swings the bone to point at the pointer, as one undo step. Presses anywhere else still orbit, and the handles work as before.
- **Verified:** pressing on the shoulder and dragging down and right points the upper arm at the pointer, with the camera unchanged; dragging an elbow joint while placing moves it and its mirror; dragging empty space still orbits.

---

## #218: Every export fails in v8.17 and v8.18: "Maximum call stack size exceeded"

- **Found:** the apps check on every push (its export never finished on v8.17), and the v8.19 rigging tests.
- **Cause:** v8.17 added `allClips()`, the first model's animations plus those of added models. The patch that switched every place collecting animations over to it also rewrote `allClips`'s own first term, so it called itself.
- **Fix (v8.19):** its first term is the first model's animations again.
- **Verified:** GLB and FBX exports of a rigged model download and reopen with their skeleton; the Torus knot exports as OBJ. v8.17 and v8.18 were never on the live site; their folders keep the bug.

---

## #216: Adding a model: "Opened …" replaces the "Added …" message

- **Cause:** Add model goes through the same open as a new model, which ends by saying "Opened <name>." (v8.16, #192). For files whose textures take a moment, that came after the "Added …" message and replaced it, along with the note on unit scaling.
- **Fix (v8.18):** an open that adds to the scene doesn't say "Opened"; it leaves the "Added …" message, and any warning about the scene's size.
- **Verified:** the Triceratops FBX added to the tree FBX: the messages are "Added Sketchfab_Scene. It plays its own animation." and then the size warning on a touch device, with no "Opened" after them.

---

## #213: Show differences isn't drawn for animated meshes

- **Cause:** the red outline of the original was a plain mesh, which can't follow a skeleton, so v8.01 skipped skinned meshes.
- **Fix (v8.17):** for skinned meshes the outline is a skinned mesh bound to the same skeleton.
- **Verified:** Simplify on the Triceratops, then Show differences: the outline is created for its skinned mesh and drawn with the animation.

---

## #212: A duplicated animated model moves with the original's skeleton

- **Cause:** Duplicate used three.js's `clone()`, which gives a skinned mesh's copy the same skeleton object as the original.
- **Fix (v8.17):** when the copy includes the skeleton, it's cloned with three.js's SkeletonUtils, so it gets its own bones, and it plays the original's running animation in step with its own mixer. A skinned mesh copied without its skeleton becomes a plain mesh in its current pose, and Paradigm says how to copy it animated.
- **Verified:** the Mosasaurus added to the Triceratops scene and duplicated: four skeletons for five skinned meshes (the copy's are new), and the copy's bones move. Copying one skinned mesh alone gives a plain mesh and the message.

---

## #211: Added models keep their own units

- **Cause:** Add model put the new model into the first model's space as is, so its raw numbers were read in the first model's units.
- **Fix (v8.17):** each file type's usual units are applied (millimetres for STL, OBJ, PLY and 3MF, centimetres for FBX, metres for the rest), the same rule exports use, and Paradigm says when it scaled a model.
- **Verified:** a 20 mm cube (binary STL) added to the Triceratops (GLB) comes in at a scale of 0.001, with the message.

---

## #188: A glTF with a missing .bin asks Paradigm's server for it by name
- **Found:** the v8.15 audit.
- **Symptoms:** Opening a .gltf without its .bin requested the .bin (and any missing textures) from the site Paradigm is served from, then showed the loader's raw error.
- **Cause:** Files the model links to that weren't opened with it were passed on unchanged, so the browser fetched them relative to the page; the content policy allows Paradigm's own site.
- **Fix (v8.16):** Missing linked files are never fetched: they fail on the device, and Paradigm names the files to open with the model.
- **Verified:** No request leaves the page for the missing files; the hostile-file test now includes a glTF with a private file name and fails if that name reaches the site.

---

## #185: The workspace button turns purple in Lighting, Inspect and Studio
- **Found:** by the maintainer on iPhone (screen recording of v8.12).
- **Symptoms:** the current workspace's button was neutral grey in View but solid purple in Lighting, Inspect and Studio. On phones it became a purple block beside the purple Open button and read like a second main action, and it changed style with every switch.
- **Cause:** a v6 rule, from when the Lighting workspace (then called Studio) was a special mode, gave the other workspaces the accent colour. Later versions extended it to Inspect and Studio, on computers and phones.
- **Fix:** one neutral style for the current workspace everywhere; purple stays for actions and chosen modes.
- **Verified:** screenshots of all four workspaces in v8.12 and v8.13, on a 1280 px window and a 430 px phone, in the dark and light themes.

---

## #184: Built-in samples export in millimetres by default
- **Found:** exporting the torus knot to FBX and opening it in Blender 5.3: 2.7 mm across instead of 2.7 m.
- **Cause:** "The model's units are" defaulted to metres only for GLB, glTF, FBX and USDZ files. The samples have no file, so they got millimetres, and the choice was made once per session, so the first model's units stuck.
- **Fix:** metres unless the model came from a 3D-printing format (STL, OBJ, PLY, 3MF), chosen again for each model.
- **Verified:** the torus knot's FBX, Unreal FBX and Unity FBX open at its real size in Blender (tools/app_check.py).

---

## #183: Blender setup script: environment turned and key light almost off
- **Found:** running the Blender export's setup script in Blender 5.3, and reading three.js's and Cycles' equirectangular code.
- **Symptoms:** the environment faced the opposite way to Paradigm's and turned the other way with Environment turn; the key light arrived at strength 0.004.
- **Cause:** the script added half a turn, but three.js and Blender read equirectangular pictures the same way once Blender's glTF importer has turned Y-up into Z-up (the centre faces +X in both, checked by rendering a marked picture in Cycles). three.js applies the turn as the inverse rotation, Blender's Mapping node as the direct one. Blender's glTF importer reads light strengths as lux and divides by 683.
- **Fix:** no half turn, the turn negated, and lights imported as they are (`RAW`), with a fallback for older Blender. "Match theme" now sends the theme's background colour instead of dark grey.
- **Verified:** in Blender 5.3 the key light has the same strength as in Paradigm, the camera frames the model as in the view, and the world's rotation follows the turn. Paradigm's own environment couldn't be drawn by the build machine's software renderer, so the direction is checked against three.js's shader code rather than a screenshot.

---

## #182: OBJ, STL, PLY, 3MF and USDZ exports of animated models come out in the bind pose
- **Found:** comparing every export with the model on screen in Blender 5.3.
- **Symptoms:** the Mosasaurus came out standing on its tail at a quarter of its size; the Triceratops stood upright; shape keys set on screen were lost.
- **Cause:** three.js's exporters write each mesh's points as stored: for a skinned model that's the bind pose, and shape-key weights aren't applied.
- **Fix:** for these formats each skinned or shape-keyed mesh is replaced, for the export only, by a copy with the bones and shape keys applied as the view draws them, normals included.
- **Verified:** OBJ and USDZ match point for point (USDZ in Blender's USD importer), for the samples, the Khronos Fox, CesiumMan, BrainStem, RiggedFigure, Animated Morph Cube and Morph Stress Test, and two test models made by tools/app_check.py.

---

## #181: Animated models fall apart in Blender when exported as FBX
- **Found:** opening Paradigm's exports in Blender 5.3 itself for the first time. v8.04 to v8.12 were checked with three.js's own FBX reader, which ignores the parts that were wrong.
- **Symptoms:** animated models opened as a few stretched shards, or out of view. The FBX inside the Unity package and the Unreal Engine ZIP were the same files.
- **Cause:** three faults in the skin data. Each bone's `Transform` was the mesh's place in the world, but FBX files store it relative to the bone (the FBX SDK converts it as it reads, and Blender reads and writes it that way). The skeleton holder's own bind place (`TransformAssociateModel`) was missing, so Blender scaled the mesh by the holder twice. And skeletons under a scaled node have a bind pose with scales the bone tree doesn't have; Blender rebuilds bones without scale, and meshes bound to shared bones in different poses (the Mosasaurus's tongue) clashed, since FBX keeps one bind place per bone.
- **Fix:** `Transform` is written relative to the bone, the holder's bind place is written, and the bind pose is moved onto the bone tree as it is, with each point moved so that every importer's skinning puts it exactly where Paradigm draws it.
- **Verified:** in Blender 5.3, every point of the FBX, Unreal FBX and Unity FBX of the samples, four Khronos skinned models and a skinned test model under a scaled node lands within 0.004% of the model’s size of where it is shown, and the Mosasaurus’s animation follows the glTF’s in Blender over its length, within the rounding of frames at 24 and 30 fps. One Khronos stress test with skeletons nested inside other skinned meshes (Recursive Skeletons) still doesn't survive; Blender's own FBX export of it doesn't either (see KNOWN_ISSUES.md).

---

## #77: Landscape, rail on the right: stats stretch across the pills; slide animations look like glitches
- **Found:** by the maintainer on iPhone with v5.05 (screen recording and screenshot).
- **Symptoms:** with the camera cut-out and rail on the right, the stats bar stretched across the top of the view and covered the faces, vertices and edges pills. After the rotation blur, the pieces sliding in looked like a glitch.
- **Cause:** a v5.03 rule (#69) pinned the stats 30 px from the left on that side to clear the rounded corner. v5.05 added a right-hand position but the older, later rule still set the left one, so the bar spanned both. The slides started after the blur had cleared, so the layout seemed to move by itself.
- **Fix:** the old rule now applies only to the vertex settings card. With Settings open, the stats drop below the pills. The slide-in animations are removed; only the blur remains.
- **Verified:** in Chrome with simulated iPhone safe areas, both landscape sides, with Settings open and closed: the stats sit right of the pills and never overlap them.

---

## #165: Ray-traced stills never start on animated models

- **What happened:** on the Mosasaurus with WebGPU, a ray-traced still stayed on "Preparing the scene…".
- **Cause:** the WebGPU ray tracer copies skinned meshes with three.js's `copy()`, which copies their children and turns each `userData` into JSON. The vertex dots that follow animated models (v6.17) keep a reference to their model in `userData`, which is circular, so the copy failed. The error was caught, but the progress bar stayed. The same JSON step also serialised Paradigm's detail levels and material notes whenever anything was copied.
- **Fix (v8.00):** Paradigm's references on objects and materials are non-enumerable, so copies and exports skip them. A still that can't start closes its bar and says why.
- **Verified:** WebGPU (software), Mosasaurus, 1080p with a transparent background: ray tracing starts ("Ray tracing · 0 of 64 · 1853 × 1080").

---

## #179: Key light shadow cut off with a straight edge when the light is low

- **What happened:** with a low key light, the shadow on the ground ended in a square edge (screenshot from the user, torus knot, Custom lighting).
- **Cause:** the key light's shadow camera was a fixed box, ±2.6 units around the orbit point and 20 units deep from a light 10 units out. The ground a shadow can reach grows as the light drops (the model's height divided by the sine of the light's height), and past the box's far end nothing is shadowed. For the torus knot the shadow needs 21.5 units at 10° and 29 at 6°. Mosasaurus fits even at 6°, but the triceratops and fallen tree don't. Panning also moved the box off the model, because it followed the orbit point.
- **Fix (v8.12):** each frame the shadow box is centred on the model's bounding sphere, just wide enough for it (radius plus 5%), and deep enough to reach the farthest ground the shadow can fall on (up to 60 model radii for nearly flat light). The depth bias grows with the box's depth.
- **Verified:** the torus knot with an 8° key light seen from above: v8.11's shadow ends square, v8.12's tapers to a point. At 25° to 40°, shadows match v8.11 apart from being sharper.

---

## #177: Graphics memory not freed when another model opens

- **What happened:** swapping between the Mosasaurus, the fallen tree and the torus sample left 11 more textures on the graphics card each round (14, 25, 36), and one more for every animated model opened.
- **Cause:** opening a model disposed the old model's geometry only. Its materials, its textures (and their decoded pictures, held as ImageBitmaps) and its skeletons (WebGL keeps each skeleton's bones in a texture) were left for the browser, which doesn't free graphics memory on its own.
- **Fix (v8.11):** the old model's materials, textures and skeletons are disposed too, and decoded pictures are closed.
- **Verified:** three rounds of Mosasaurus, fallen tree and torus: 7 geometries and 3 textures after every round, the same as at the start (v8.10: textures 14, 25, 36). The Mosasaurus opened three times running stays at 7 textures (v8.10: 7, 8, 9). Real models still open with their textures afterwards.

---

## #176: Export › 3D model shows the picture's size note

- **What happened:** with Export open on the 3D model tab, the line above the button still said "3731 × 2160 px, PNG. The full size is rendered when you save".
- **Cause:** the picture preview writes its size into the shared status line and finishes after the tab switch; the 3D model tab didn't clear it.
- **Fix (v8.09):** opening the 3D model tab clears a picture note, and the preview doesn't write one while that tab is showing.
- **Verified:** screenshot of the 3D model tab after opening Export on the Image tab.

---

## #175: Bottom tool bars show scrollbars when a button is hovered

- **What happened:** on Windows, the Studio tool bar showed a vertical and a horizontal scrollbar (screenshot from the user).
- **Cause:** tooltips hang 6 px below their button. The bottom bars scroll sideways on narrow screens (overflow auto), so a tooltip inside one made the bar taller than its box: 77 px of content in 52. Systems with classic scrollbars then show both scrollbars, and the tip is cut off. Phones and Macs hide scrollbars, which is why the layout checks didn't show it.
- **Fix (v8.08):** tooltips on the bottom bars open above the button; the bars never show scrollbars; from 900 px wide (not on phones) they don't clip their contents at all.
- **Verified:** with classic scrollbars on, hovering in the View, Lighting and Studio bars at 1920, 1280, 1024 and 900 px: no bar overflows, and the tooltip shows in full above the button.

---

## #173: Studio tool bar too wide on upright iPhones

- **What happened:** on iPhone 13 and iPhone SE held upright, the Studio tool bar scrolled sideways and the Select tool sat off the left edge.
- **Cause:** six buttons (four tools, World, Snap) need 311 px; the bar has 352 px on iPhone 13 but only 282 on iPhone SE, and adding undo and redo would have pushed it past iPhone 13 too. The layout check looked for things outside the page, and the bar scrolls inside itself, so it wasn't flagged.
- **Fix (v8.07):** tighter tool buttons on upright phones (smaller World and Snap below 360 px wide), and undo and redo float above the bar there instead of joining it.
- **Verified:** iPhone 13, iPhone SE, iPhone sideways and iPad: the bar no longer scrolls, and undo and redo work by tap (a move undone and redone, the buttons' state and labels following).

---

## #171: FBX: cut-out materials exported without their transparency

- **What happened:** the fallen tree exported to FBX looked untextured in Blender (grey leaves, white bark, green grass).
- **Cause:** two things. All 7 textures were in the file and linked, but Blender's Solid view shows base colours (the leaves' 0.3 grey, the bark's white, the grass's plain green colours, which have no texture in the original). And the leaves' cut-out comes from the colour texture's alpha, which FBX doesn't carry unless the texture is also linked as TransparentColor, so they'd be solid cards in Material Preview, Maya or Unity.
- **Fix (v8.06):** materials that are see-through or alpha-tested link their colour texture as TransparentColor too (no separate alpha map), as Blender's own FBX exporter does.
- **Verified:** the exported tree's links read back with a binary FBX reader: each leaf material has DiffuseColor, NormalMap and TransparentColor; the bark has DiffuseColor and NormalMap. Not yet opened in Blender itself.

---

## #170: Messages hidden behind the ray-tracing bar

- **What happened:** while a still rendered, error messages sat behind the ray-tracing bar and couldn't be read (seen in the #164 recording).
- **Cause:** both are centred near the bottom of the view, and the bar is drawn on top.
- **Fix (v8.06):** on computers and tablets, messages move above the bar while it's showing (on phones the bar is at the top).

---

## #169: Inspector "Materials" tab label cut off on iPad portrait

- **Cause:** at 820 pixels wide the seven Inspector tabs are 46 px each; "Materials" needs 49.
- **Fix (v8.06):** tab labels at 10 px below 900 px wide.
- **Verified:** layout check at iPad portrait size, no cut labels.

---

## #168: Header buttons off screen at 1024 px; "X-ray" wraps at 1280 px

- **What happened:** a layout check at eight screen sizes found Library, Shot, Full screen and Panel past the right edge at 1024×768 in every workspace, and the X-ray view mode on two lines at 1280×720.
- **Cause:** v8.00 added a fourth workspace (Studio) to the header, and the workspace buttons kept their names at every width.
- **Fix (v8.06):** below 1440 px only the current workspace shows its name; below 1120 px all workspaces show icons only (names stay in tooltips); mode and workspace labels never wrap.
- **Verified:** the layout check at 1920, 1440, 1280 and 1024 wide, iPad, and three iPhone sizes finds nothing off screen, cut or wrapped (apart from long file names, which end in "…" on iPhone SE by design).

---

## #164: View freezes on WebGPU (stays on the previous model after importing)

- **What happened:** in a screen recording, the Porsche's name, counts and Lighting setup appeared, but the view kept showing the torus knot.
- **Also seen:** a ray-traced still of the Porsche and T-rex stuck at "0 of 256" with a black view and "invalid due to a previous error".
- **Cause:** the error message added in v8.00 showed "Copy … 1075×529 does not cover the entire subresource … 1344×662 … Depth24Plus". With global illumination or reflections on, three.js's TRAA (temporal anti-aliasing) copies the scene pass's depth into its history every frame. Its history is sized from the full drawing buffer, but dynamic resolution (v6.20, #143) draws the scene pass at 80% or 60% when frames are slow. The depth copy then doesn't match, WebGPU rejects it, and every later command buffer is invalid, so nothing is drawn again and the ray tracer can't run.
- **Fix (v8.06):** the scene pass stays at full resolution whenever TRAA is in the pipeline (global illumination or reflections on).
- **Verified:** reproduced in headless Chrome's WebGPU with global illumination on: v8.05 dropped to 60% and logged the same copy error, then "invalid due to a previous error", once a ray-traced still started; v8.06 stays at 100% with no errors.

---

## #161: Viewport freezes when switching to the Inspector or after exporting a picture

- **What happened:** the viewport froze for a moment when switching workspaces (into the Inspector) and sometimes after exporting a picture.
- **Cause (Inspector):** every time the checks finished, Paradigm redrew the UV map (up to 300,000 triangles as one canvas path) and rebuilt the texture and material lists, including texture thumbnails, even when those tabs were closed. Entering the Inspector runs the checks, so it held the page: 1.3 s on the 14,080-triangle torus knot in a software test, and seconds on a model like the 489,304-face Porsche.
- **Cause (export):** v7.09's resolution while moving could change the canvas size while Export was rendering its picture.
- **Fix (v7.12):** the UV map and the texture and material lists are built only when their tab is open. The UV wireframe is drawn about 8 ms at a time, so it never holds the page, and is capped at 150,000 triangles. Resolution while moving stays put while Export renders.
- **Verified (WebGPU, software):** switching into the Inspector went from a 1,285 ms stall to none; workspace switches and opening and closing Export showed no stalls over 50 ms.

---

## #160: Phones: header and view bar overcrowded; tab labels cut off

- **What happened:** on phones the header carried two workspace buttons plus Open, Export and Settings, squeezing the model name (one letter on an iPhone SE). In landscape the side rail ran off the screen and the view bar scrolled. Tab labels were cut off ("Texture …", "Environm…").
- **Cause:** the phone layouts kept every desktop control and its full label.
- **Fix (v7.11):** one workspace button with a menu, Library in the Open menu, one Persp/Ortho toggle, short view names, a "Textures" tab label and smaller tab labels on small screens.
- **Verified:** iPhone 13 (portrait and landscape) and iPhone SE: the header shows the name in full, the view bar fits without scrolling on the iPhone 13, and no tab label is cut off.

---

## #159: Inspector: long tooltips cut off at the panel's edge

- **What happened:** hovering a check such as Objects without UVs showed its explanation on one line that ran past the panel's left edge.
- **Cause:** every tooltip used `white-space:nowrap`, and the panel clips what's outside it.
- **Fix (v7.11):** tooltips inside the panel wrap, as wide as their row.
- **Verified:** the Objects without UVs explanation shows in full on two lines.

---

## #157: After saving an export, the header Open button reads "Open GLB" and the saved file's Open button does nothing

- **What happened:** after an export was saved, the main Open button lost its icon and read "Open GLB" (or PNG, MP4…). The Open button under the saved file in the Export window did nothing.
- **Cause:** both buttons had `id="bOpen"`. `getElementById` returns the first one, the header button, so the export code renamed it and set its click handler, which the header's own handler then replaced.
- **Fix (v7.09):** the export's button has its own id, `bOpenS`.
- **Verified:** after a GLB export the header still reads Open and the export's button reads Open GLB.

---

## #156: Persp button not highlighted after switching back from Ortho

- **What happened:** after switching the camera to Ortho and back to Persp, neither button was highlighted.
- **Cause:** `syncCam()` compared each button with `C.isOrthographicCamera`. A perspective camera doesn't have that property, so it was `undefined`, which never equals `false`.
- **Fix (v7.08):** the comparison uses `!!C.isOrthographicCamera`.
- **Verified:** found and checked while testing .paradigm projects, which restore the camera: Persp is highlighted after a project opens.

---

## #153: Performance stats: Triangles several times the face count on WebGPU

- **What happened:** on the Fallen curved tree (2.67M faces) with detail levels off, the performance stats showed 12,276,632 triangles on WebGPU.
- **Cause:** the count came from the renderer, which counts every pass that draws the model: the view, the key light's shadow map, the contact shadow and the effects. WebGPU adds them all up for the frame. WebGL resets its count for each render call, so it showed fewer, but still included the shadow map.
- **Fix (v7.00):** Paradigm counts the triangles drawn for the view itself, once per object (and per cluster group) per frame, from the main camera's draws. The renderer's total is shown as **All passes** when it's higher.
- **Verified:** Fallen curved tree, detail levels off: Triangles 2,667,252 on both WebGL and WebGPU, matching Faces; All passes 4,803,682.

---

## #146: Text sizes inconsistent on iPhone in landscape

- **What happened:** on an iPhone in landscape, long notes in the panels (like the live global illumination note) and some headings (like Effects) were much bigger than the controls next to them.
- **Cause:** Safari on iPhone enlarges blocks of text when the phone is in landscape ("text autosizing") unless a page sets `text-size-adjust`. Paradigm's pages didn't, so Safari picked some paragraphs and headings to enlarge.
- **Fix (v6.22):** `-webkit-text-size-adjust:100%` and `text-size-adjust:100%` on the page, so every text keeps its designed size. Pinch-zoom still works.
- **Verified:** the style is on the page in v6.22. Text autosizing only happens on a real iPhone, so it needs checking there.

---

## #143: Performance dips with WebGPU effects on an animated model

- **What happened:** WebGPU with ambient occlusion, bloom and the contact shadow on the animated Mosasaurus at 1920 × 899 dipped to about 26 fps (38.7 ms a frame, only 1.65 ms of it on the processor).
- **Cause:** the graphics card was the limit: the scene is drawn with 4x multisampling plus a normals buffer for ambient occlusion, then ambient occlusion, bloom and the look pass run at full resolution; and while the model animates, the key-light shadow and the contact shadow are redrawn every frame, so the model is drawn three times a frame. GPU time wasn't measured on WebGPU, so the panel couldn't show it.
- **Fix (v6.20):** dynamic resolution for the WebGPU effects (80%, then 60%, under about 36 fps of graphics work; back up when there's room; full resolution for exports); the contact shadow redrawn at most about 30 times a second while animating; 8-bit packed normals for ambient occlusion; GPU time on WebGPU from timestamp queries.
- **Verified:** headless Chrome, WebGPU (software renderer): GPU time per frame with ambient occlusion, bloom and the contact shadow fell from 156 ms to 70 ms as the resolution stepped down to 60%. Needs checking on the reporter's graphics card.

---

## #140: Vertex size doesn't change on WebGPU

- **What happened:** on iPhone with WebGPU (beta) turned on, the Vertex size slider did nothing, and on the Mosasaurus the dots were white, tiny and didn't follow the animation.
- **Cause:** WebGPU can only draw points one pixel wide, so a point's size is ignored there. And on animated models, v6.16 skipped the WebGL-only skinning code on WebGPU but also forgot to hand back the dots' material, so they got three.js's default (white, 1 px, not skinned).
- **Fix (v6.17):** on WebGPU, each dot is an instanced square facing the camera (a Sprite with three.js's PointsNodeMaterial), drawn at the chosen size and colour. On animated models, the positions of the dots on screen are skinned on the processor before each frame. WebGL is unchanged.
- **Verified:** headless Chrome with WebGPU: vertex size 1 and 12 on the torus knot look the same as on WebGL; the slider changes them; the Mosasaurus dots are orange and sized. WebGL in iPhone emulation: unchanged.

---

## #133: Turntable video and Shot close the app on iPhone

- **What happened:** on an iPhone, tapping Video (or Shot) in the Studio reloaded the page, and after a second try Safari showed "A problem repeatedly occurred".
- **Cause:** opening the export window rendered the whole export (4K by default) at once, just to show the preview. Since v6.08 an export with effects also draws through the effects pipeline at that size: two 4K buffers with 4x multisampling, plus ambient occlusion, bloom and depth-of-field buffers. Together with the 4K canvas that is well over a gigabyte of graphics memory, and iOS closes the page when it runs out. (Measured in headless Chrome: opening the Video tab grew the canvas to 8.1 megapixels in v6.12, and 0.95 in v6.13.)
- **Fix (v6.13):** the preview is rendered at most 1280 px across and the full size only when you press Save. The effect buffers skip multisampling above 4 megapixels and on phones. On phones, exports stay within 3.7 megapixels with effects on and 8.9 without, and the window says when it reduced a size.
- **Verified:** headless Chrome as an iPhone 13 and on desktop: the largest canvas while opening the Video and Image tabs is about 1 megapixel; saving at 1080p still writes a full-size PNG. Confirmed fixed on a real iPhone by the owner on 7 December 2026 (v6.15).

---

## #132: Rotating a phone while ray tracing squeezes the picture

- **What happened:** turning a phone between portrait and landscape during a ray-traced still left the picture squeezed or stretched.
- **Cause:** the ray tracer restarted as soon as the window said it had resized, before Paradigm had given the view its new shape, so it kept tracing with the old proportions.
- **Fix (v6.13):** each frame, the ray tracer checks the size of the view, and when it has changed it takes the camera's new shape and starts again.
- **Verified:** headless Chrome, 844 × 390 turned to 390 × 844 at sample 5: the torus knot keeps its proportions and tracing carries on.

---

## #131: Ray tracing fails with the built-in studio room

- **What happened:** Render a ray-traced still showed "Ray tracing could not start here: THREE.WebGLProgram: Can not resolve #include <cube_uv_reflection_fragment>" whenever the environment was the built-in studio room (Standard, Dramatic, View). HDR environments worked.
- **Cause:** v6.11 rendered the room into a cube map for the path tracer. three-gpu-pathtracer 0.0.28 turns cube maps into flat images with a shader that includes `cube_uv_reflection_fragment`, a three.js shader chunk that r187 no longer has. The v6.11 tests only used presets with HDR environments, so this path never ran.
- **Fix (v6.12):** Paradigm renders the room into a cube map and converts it to a flat (equirectangular) HDR image with a small shader of its own, then gives the path tracer that image. Every other shader chunk the two libraries include was checked against r187.
- **Verified:** headless Chrome, torus knot with Standard: v6.12 finishes 64 samples lit by the room; v6.11 shows the error.

---

## #129: Studio: a rectangle of the background colour below the desktop panel

- **What happened:** on desktop, with the Studio panel open and an HDR background or a post-processing effect on, a rectangle of the stage's background colour showed just below the panel, about as wide as the panel and 60 px tall.
- **Cause:** the panel is a scrolling box with an opaque background. Chrome treats the whole scrolling layer, including the part that overflows past the panel's visible edge, as an opaque cover and skips drawing the 3D view under it. Until v6.08 the view was transparent there and the stage colour behind it matched, so it never showed.
- **Fix (v6.08, before release):** the panel and the export card use a background that is 99.5% opaque. It looks the same, and Chrome draws the view under it again.
- **Verified:** headless Chrome (bundled Chromium and Google Chrome) with the Outdoor preset: the pixel below the panel is the stage colour before the fix and the 3D view after it. Making the panel `overflow: hidden` or hiding it also made it disappear, which confirmed the cause.

---

## #118: Library: storage errors are silent

- **What happened:** when the browser refused to store a model (storage full, private browsing, storage blocked, or a failed write), Paradigm said nothing. The model opened but never appeared in the Library.
- **Cause:** the Library's storage helper turned every error into "no result", and nothing checked for it.
- **Fix (v6.06):** a failed write now shows a message saying why: the storage is full (with how to free space), storage isn't allowed in this browser mode, or the error's name otherwise. Reading the Library still fails quietly, so an unavailable Library just shows as empty.
- **Verified:** headless Chrome with storage writes made to fail as "quota exceeded": the message appears and the model stays open.

---

## #117: Library: two different models with the same name and size overwrite each other

- **What happened:** the Library keyed each saved model by its file name and size (`name|size`). A second, different file with the same name and size replaced the first without a warning.
- **Fix (v6.06):** entries are keyed by a SHA-256 fingerprint of the model (plus the names and sizes of files kept with it), computed with the browser's built-in `crypto.subtle`. Opening the same files again updates their one entry. When a model saved by v6.05 or earlier is opened again, its old entry is removed only if its contents match.
- **Verified:** headless Chrome: two different 105-byte `same.stl` files make two entries (v6.05: one); opening the first again keeps two; an entry saved the old way is replaced by one fingerprinted entry.

---

## #114: Animated models show no vertices or edges

- **Reported:** by the maintainer: with Vertices and Edges on, the Mosasaurus and Triceratops samples showed neither, while the Torus knot did.
- **Cause:** the vertex and edge overlays deliberately skipped skinned meshes. A plain wireframe or point cloud draws the mesh in its rest pose, so on an animated model it would have floated away from the moving surface; leaving them out avoided that but drew nothing at all. Both samples are skinned.
- **Fix (v6.04):** skinned meshes get overlays bound to their own skeleton. The wireframe is a `SkinnedMesh` sharing the geometry; the dots and the sampled edges (for dense models) carry the mesh's bone weights and use the same bones, and the points shader is given three.js's standard skinning chunks (`skinning_pars_vertex`, `skinbase_vertex`, `skinning_vertex`).
- **Verified:** headless Chrome, Mosasaurus and Triceratops samples playing their animations, Vertices and Edges on: both show, and two frames 1.3 s apart show the dots and lines following the pose. The Torus knot is unchanged.

---

## #111: Studio dock squeezed on landscape phones when the panel opens

- **Reported:** by the maintainer, in a screen recording from an iPhone in landscape.
- **What happened:** opening the Studio panel cut the dock's "Turntable video" button off to "Turntable", and the dock jumped to its narrower width (and back when the panel closed).
- **Cause:** in landscape the dock makes room for the panel by moving its right edge in by 336 px, instantly. The Studio dock (new in v6.00) keeps its full labels, "Turntable model · 12 s per turn", "Shot" and "Turntable video", which no longer fit the narrower dock.
- **Fix (v6.02):** in landscape, while the panel is open, the dock drops the turntable details and says "Video" instead of "Turntable video". Its right edge now moves with a 0.3 s ease, in step with the panel.
- **Verified:** headless Chrome at 932 × 430 (a large iPhone in landscape), Studio panel open. v6.01: the last button ends at 602 px, past the dock's edge at 596 px. v6.02: the buttons end at 404 px.

---

## #108: Old icon in the taskbar, and no icon on the browser tab

- **Reported:** by the maintainer, with screenshots from Windows: the installed app's taskbar icon was still the old cube, and browser tabs showed no Paradigm icon.
- **Cause, tab:** v6.00 put the new mark into the page as an SVG `data:` link, but encoded only `<` and `>`. Its quote marks ended the `href` attribute early (and its `#` colours would have cut the link short anyway), so browsers saw a broken icon link and showed none.
- **Cause, taskbar:** the new icons replaced the old ones under the same file names (`app-icon-192.png`, `app-icon-512.png`). Installed apps keep the icon they were installed with and look for changes by comparing the manifest's icon list, which hadn't changed.
- **Fix (v6.01, updated in place):** the SVG link is fully percent-encoded, with a 32 px PNG as a fallback. The installed-app icons are now `app-icon-v6-192.png`, `app-icon-v6-512.png` and `app-icon-v6-maskable-512.png`, and the manifest and offline cache point to them.
- **Verified:** headless Chrome loads every tab icon link in v6.01 and the installed app (SVG and 32 px PNG); in v6.00 the SVG link fails to load. The mark reads clearly at 16, 24, 32 and 48 px.
- **Follow-up:** the home page's tab still showed the cube, because its icon kept the old address (`app-icon-rounded.svg`) and browsers cache tab icons by address. The home page icons are now `favicon-v6.svg`, `favicon-v6-32.png` and `app-icon-v6-180.png`. Installed apps check for a new icon at most about once a day, so the taskbar can lag; reinstalling the app updates it at once.
- **Note:** v6.01 was updated in place for this fix, once, at the maintainer's request, instead of making a new version.

---

## #106: Studio: performance stats cover the preset buttons on phones

- **Reported:** by the maintainer, with a screenshot from a phone in landscape: the stats bar covered the Outdoor, Night and Custom presets.
- **Cause:** in View the stats share the top row with the faces, vertices and edges pills (v5.05, #75). In the Studio, v6.00 replaced those pills with the presets, which fill the whole row, but the stats kept their place on it. In portrait, the vertex and edge settings box is hidden in the Studio but could still push the stats down by its height.
- **Fix (v6.01):** in the Studio, on phones, foldables and tablets, the stats sit on the row below the presets (52 px from the top), whatever View's settings are.
- **Verified:** headless Chrome, 844 × 390 landscape and 390 × 844 portrait, stats on. Landscape: v6.00 stats at 9 px, overlapping the presets; v6.01 at 52 px, below them (presets end at 38 px). Portrait with vertices on: v6.00 at 195 px, v6.01 at 109 px. Desktop is unchanged (stats at the bottom left).

---

## #104: Typing in a text box triggers keyboard shortcuts

- **Affected:** v1.01 to v5.17 (shortcuts grew over time; the check was always the same).
- **What happened:** typing in the export dialog's file name, width or height boxes also ran the shortcuts. Typing "grow" hid the grid, reset the view and changed the shading.
- **Cause:** the shortcut handler skipped select menus, text areas and sliders, but not `input` boxes for text and numbers.
- **Fix (v6.00):** shortcuts are skipped for every text-like input (anything but tick boxes, radio buttons and buttons), editable text, and when Alt is held. Tested by typing "grow" in the file name: the grid stays on and the view doesn't move.
- **Verified:** headless Chrome, export dialog open: typed "grow" in the file name; the grid stayed on and the Studio stayed open.

---

## #95: Export dialog's top cut off on iPhone
- **Reported:** by the maintainer, with a screenshot from the installed app on iPhone: the dialog's title and close button were behind the status bar.
- **Cause:** two things together. Since v5.02 Paradigm draws edge to edge (`viewport-fit=cover`), but the dialog's backdrop kept a fixed 12 px margin, ignoring the safe area. And the card's `max-height:100%` was measured against a grid row that grows with its content, so a dialog taller than the screen (the v5.14 video tab especially) was centred and pushed partly off the top.
- **Fix:** the backdrop's padding includes the safe-area insets on every side, and its grid row is limited to the space left (`grid-template: minmax(0,1fr) / minmax(0,1fr)`), so the card always fits and scrolls inside itself.
- **Verified:** simulated iPhone screen (430 × 932, 59 px status bar, 34 px home indicator), both tabs, portrait and landscape. Before: card top at 12 px, under the status bar. After: card between 59 and 898 px, close button fully visible.

---

## #90: Detail levels stay on the graphics card after opening another model
- **Found:** while building detail clusters (#57 stage 2), by reading how three.js frees a geometry.
- **Symptoms:** none visible. After opening another model, the old model's simplified versions kept their triangle lists in graphics memory until the browser's garbage collector got round to them. Opening several dense models in a row held memory that should already have been free; on phones that memory is shared with everything else.
- **Cause:** `lodReset()` detached each level's index buffer (`index=null`) before `dispose()`. three.js deletes the GPU buffers of whatever is still attached when `dispose()` runs, so the levels' own triangle lists were never deleted.
- **Fix:** only the shared vertex attributes (which belong to the full-detail mesh) are detached before `dispose()`, so each level's triangle list is deleted. The new cluster geometry is released the same way.
- **Verified:** the full-detail mesh still draws after its levels are released, and opening another model leaves no levels behind (regression check in the v5.12 tests).

---

## #85: Samples menu cut off on phones; Android repaints the colours
- **Found:** by the maintainer on an iPhone (Safari) and an Android phone (Chrome), landscape.
- **Symptoms:** the menu next to Open ran past the bottom of the screen, cutting off its text and the install button. On Android the pills turned navy and the buttons grey.
- **Cause:** the menu had no height limit or scrolling. The page declared only a light colour scheme, so Chrome's automatic dark mode for websites repainted its light theme.
- **Fix:** the menu is limited to the screen and scrolls; the page declares `color-scheme: light dark`.
- **Verified:** on a 932 × 340 landscape screen the menu ends 10 px above the bottom and scrolls (467 px of content in 318 px).

---

## #82: Rotation sometimes stutters; Extreme tree warning is an unreadable oval
- **Found:** by the maintainer on iPhone with v5.07 (screen recording and screenshot).
- **Symptoms:** the rotation animation was often smooth but sometimes stuttered. On a phone, choosing the Extreme tree showed its memory warning as a large oval of text over the model.
- **Cause:** during the turn the 3D view kept redrawing every frame (always with Performance stats on) under an animated blur, and the renderer resized on every intermediate size iOS reports; each redraw re-applied the blur, competing with the sliding interface. The warning reused the one-line hint pill, whose fully rounded corners turn a paragraph into an oval.
- **Fix:** drawing pauses while the screen turns; the view is resized and drawn once at its new size, and drawing resumes after the interface has slid in. The warning is now a card with Cancel and Build anyway.
- **Verified:** in a simulated turn (Chrome, phone viewport, with an extra intermediate resize) the 3D view drew 0 frames while turning, 1 at the new size, then resumed; the canvas matched the new size. The card appears for Extreme on a phone and Cancel closes it. To confirm on the iPhone.

---

## #72: Vertices missing on parts of models, drawn as squares
- **Found:** by the maintainer on iPhone with v5.03 (screenshots); reproduced in Chrome.
- **Symptoms:** with Vertices on, whole areas of a model showed no dots (one tube of the torus knot, patches of the tree), and the dots that did show were square or ragged.
- **Cause:** from three.js r151, when a points object's geometry has texture coordinates, each point samples its image at that coordinate instead of across the point. The vertex overlay shared the model's geometry, texture coordinates included, so most points sampled outside the round dot and were discarded by the alpha test. Missed when porting to r187 (#59): the pixel comparison used models without vertex dots on.
- **Fix:** the vertex overlay gets its own geometry with only the positions, drawn without the index, so each vertex is one round dot (about 6 times fewer points than before).
- **Verified:** the torus knot shows a dot at every vertex, matching v4.05; feature and compressed-model suites pass.

---

## #69: iPhone: bottom bar cut off in portrait; name clipped by the screen corner in landscape
- **Found:** by the maintainer testing v5.02 on an iPhone 17 Pro Max, installed app.
- **Symptoms:** in portrait, the lower half of the bottom bar was hidden, with a black band below it. In landscape with the cut-out on the right, the model name was clipped by the rounded corner ("orus knot"), and the stats and bottom bar sat close to the corner.
- **Cause:** iOS gives the installed app an area about 62 pt shorter than the screen and draws nothing below it. v5.02's fix for #67 sized the app to the whole screen, which pushed the bottom bar into that undrawn area. In landscape the overlays on the side without a cut-out were only 8 to 10 px from the edge, inside the rounded corners.
- **Fix:** v5.03 stays inside the area iOS draws, and drops the home-indicator margin when that area already ends above the home indicator. On the side without a cut-out, the name, stats and bottom bar keep a 20 px corner margin.
- **Verified:** in Chrome with simulated iPhone safe areas and a viewport 62 pt shorter than the screen: the bottom bar sits 10 px above the drawn area's bottom edge, and the overlays clear the corners. To confirm on the real iPhone.

---

## #67: Phones: empty strips around the 3D view in the installed app
- **Found:** by the maintainer on an iPhone 17 Pro Max, installed app, v5.01, in both landscape orientations and in portrait.
- **Symptoms:** a black strip down the right edge and along the bottom in landscape, a wide band before the button rail, and a tall black strip at the bottom in portrait.
- **Cause:** the layout padded the whole page by the safe areas (the screen's rounded corners, cut-out and home indicator), so the 3D view stopped short of the edges. iPhones report the same safe area on both sides in landscape, so the side without a cut-out was padded too. Installed on iPhone, iOS can also give the page a smaller area than the screen.
- **Fix:** the 3D view runs to the screen edges and only the controls keep clear of the safe areas. In landscape the rail moves to the cut-out's side (from the safe areas on Android, from the rotation on iPhone), and the other side runs edge to edge. Installed on iPhone, the app sizes itself to the screen when iOS reports a smaller area.
- **Verified:** in Chrome with simulated iPhone safe areas, in both landscape orientations and portrait. The landscape view is about 10% wider. To confirm on a real iPhone after release.

---

## #63: GPU memory shows NaN; phone header shows v4.05
- **Found:** testing v5.00 before release.
- **Symptoms:** Performance stats showed "GPU mem ≈ NaN KB". On phones, the header under the model name said "Paradigm v4.05".
- **Cause:** in three.js r187 the size of a render-target texture (the environment map) is in `texture.source.data`, not `texture.image`. The compact header has a second version label that the port missed.
- **Fix:** read the size from either place; updated the label.

## #62: Lighting and shading differ from v4.05 after the three.js r187 port
- **Found:** comparing v5.00 with v4.05 pixel by pixel, before release.
- **Symptoms:** scenes got darker once Brightness was touched. OBJ and FBX models were lit by the environment (r128 never did that) and still glowed with Brightness at 0. Warnings: `'skinning' is not a property of THREE.MeshBasicMaterial`.
- **Cause:** r155 moved to physical light units; the light constructors were scaled by π, but the Brightness control still set the old values. In recent three.js the scene environment also lights Phong and Lambert materials, and its strength is set per scene, overriding each material's own. The `skinning` and `morphTargets` material flags were removed in r129.
- **Fix:** Brightness scales by π too. Environment strength is set per draw: PBR materials follow Brightness, non-PBR ones get none, as in v4.05. Removed the obsolete flags.
- **Verified:** the feature suites' pixel readings match v4.05 to within 1 to 3 levels.

## #61: Draco and KTX2 decoders fail after the three.js r187 port
- **Found:** running the compressed-model tests on the first v5.00 build.
- **Symptoms:** Draco models: "the file examples/jsm/libs/draco/gltf/../../vendor/… is not on the list of verified files". Meshopt + KTX2 models: a Content Security Policy violation (`unsafe-eval`), and textures didn't transcode.
- **Cause:** r187's DRACOLoader passes the full decoder URL to `_loadLibrary`, where r128 passed only the file name. r187's KTX2Loader starts its transcoder from a `blob:` worker, which inherits the page's strict policy, and the transcoder evaluates code.
- **Fix:** the Draco loader accepts both forms. The KTX2 worker is generated ahead of time (`tools/make_basis_worker.mjs`), pinned by integrity, and rebuilt and compared byte for byte by the upstream check.
- **Verified:** Duck, CesiumMan, LittlestTokyo, bunny.drc, facecap and coffeemat open with no policy violations; tampering with any decoder file is refused with a message.

---

## #49: Old versions load CDN scripts with no integrity check and no script lockdown

- **Affected:** v1.01 to v3.02, which are still served live
- **Fixed in:** v4.04, by patching those version folders in place. This is an approved exception to the rule that old versions never change; their features are unchanged.
- **Found by:** security review after v4.03

**Problem.** These versions load 10 to 13 scripts from jsDelivr and cdnjs with no integrity check, and have no Content Security Policy. They share the current version's web address, and so its Library of saved models. A tampered CDN file could have run code on the site and read that Library.

The review first suspected the Model info panel too, which builds HTML. Testing showed it only ever inserts numbers, so a crafted model could not inject code through it.

**Fix.**
- A `sha384` integrity hash and `crossorigin="anonymous"` on every CDN script, computed from the copies in `vendor/` that were checked byte for byte against the CDN.
- A Content Security Policy allowing only those CDN paths and the page's own inline script, pinned by its hash.

**Verified.**
- With the CDN files served from the verified copies, all seven versions load and open a model.
- A modified copy of a CDN file is refused.
- A script from another site, an inline script and an injected `onerror` handler are all blocked.
- Live on GitHub Pages, v1.01, v2.00 and v3.02 load the real CDN files, which pass the integrity checks.
- `tools/verify.py` now checks these hashes on every change.

---

## #46: Phone: stats readout covers the vertex and edge settings

- **Affected:** v4.00 to v4.02, on phones, and on foldables and tablets when the view is narrow.
- **Fixed in:** v4.03
- **Reported by:** maintainer, on an iPhone 17 Pro Max, while benchmarking the Extreme tree

![Stats over the vertex settings](docs/screenshots/bugs/v4.02-iphone-stats-overlap.jpg)

**Symptom.** With Performance stats on and Vertices or Edges on, the one-line stats sat on top of the Vertex size / Vertex color / Edge color box and covered part of it, including the end of the Vertex size slider.

**Cause.** Both were placed just below the count chips: the settings box on the left and the stats on the right. On a phone-width screen they overlap.

**Fix.** On touch layouts, the stats move below the settings box whenever it is showing, and follow its height as it changes.

**Verified.** At 390 × 844 with touch emulation, with the Dense tree and Vertices and Edges on, the stats start below the box (top 339 px, box bottom 331 px).

---

## #43: iPhone landscape: double gap on the left of the button rail

- **Affected:** v4.00 on iPhone in landscape, seen in Chrome. Android was fine.
- **Fixed in:** v4.01
- **Reported by:** maintainer, with a screenshot

![v4.00 on iPhone in landscape](docs/screenshots/bugs/v4.00-iphone-landscape.jpg)

**Symptom.** The button rail on the left was about twice as wide as it should be, with a large empty band before the buttons that pushed the model view to the right.

**Cause.** In landscape, iPhones report a "safe area" at the sides, to keep content clear of the notch and the rounded corners, and v4.00 padded the rail by that amount. Chrome on iPhone already keeps the page clear of the notch itself, but still reports the safe area to the page, so the gap was added twice. In Safari the page reaches the screen edges, so there the padding is needed.

**Fix.** In landscape, if the page is narrower than the screen, the browser has already made room, so Paradigm adds no notch padding of its own. Otherwise (Safari) it keeps it.

**Verified.** Emulated in Chrome at the size Chrome on iPhone gives the page (742 × 321, on an 859-point-wide screen): no extra padding. At full screen width (as in Safari): the safe-area padding is used. Real-device check on iPhone pending.

---

## #41: Mobile layout: top bar wraps, controls too large, overlays collide, views bar cut off

- **Affected:** v3.05 on phones. Earlier versions have the same layout.
- **Fixed in:** v4.00 (design update)
- **Reported by:** maintainer, on an iPhone in Chrome.

![v3.05 on iPhone](docs/screenshots/bugs/v3.05-iphone-layout.png)

**Symptom.** In portrait on a phone:
- the top bar wraps onto two rows
- the buttons, the display-mode bar and the count pills are oversized, so the interface takes about 40% of the screen
- the performance stats panel covers the settings panel's controls
- the camera views bar is cut off at the right ("Isc")

**Cause.** The layout was designed for desktop and only shrinks on narrow screens. It wraps instead of reorganising for phones.

**Fix.** v4.00 adds layouts for phones, foldables and tablets, picked from the screen's size, shape and touch input rather than the device name:
- one slim top bar, with icons that look smaller but keep a 44-point touch area
- counts as small chips over the model
- display modes and camera views in a dock at thumb reach, with a scrolling, faded views bar
- settings as a resizable bottom sheet, with labelled tabs and switches
- a one-line performance readout that never covers the settings
- a left rail in landscape
- docked settings on unfolded foldables and tablets in landscape

Desktop is unchanged: screenshots of v3.05 and v4.00 at three desktop sizes, in light and dark themes, match pixel for pixel except the version number.

**Found while fixing.** Shrinking the page from a tablet size to a phone size (for example, folding a foldable) could keep the tablet layout. The wider tablet header made the phone browser zoom out, so the page still looked wide. Layout decisions now use the size CSS sees, so this can't happen.

**Verified.** In Chrome with touch emulation at 390 × 844 (phone), 844 × 390 (phone landscape), 712 × 820 (foldable), 820 × 1180 and 1180 × 820 (tablet):
- no sideways scrolling
- the sheet opens, resizes, goes full height and closes by dragging
- the More tab shows its sections
- switching sizes live moves the controls to the right places
- the export dialog, samples menu, library and textures tab all work on a phone

The security, file-open and compressed-model test suites pass. Not yet tested on real devices.

---

## #38: Face, vertex and edge counters show double the real numbers

- **Affected:** v3.03 and v3.04 confirmed. v3.02 and earlier load three.js from a CDN, which the test machine can't reach, but they use the same code, so they are very likely affected too.
- **Fixed in:** v3.05
- **Found by:** checking the counters against a 405,000-triangle test terrain while building the v3.05 progress tests.

**Symptom.** The Faces, Vertices and Edges counters at the top left showed twice the real numbers. A single-triangle OBJ showed 2 faces, 6 vertices and 6 edges. The Model panel showed the right triangle count, so the two disagreed. Rigged (skinned) meshes were not affected.

**Cause.** To draw the Vertices and Edges overlays, every mesh gets a hidden wireframe copy that shares its geometry. The counters walked the whole model, copies included, so each mesh was counted twice. Edges were also computed twice, doubling the counting time on large models.

**Fix.** The counters skip the overlay copies.

**Verified.** Single triangle: 1 face, 3 vertices, 3 edges. Terrain (a 450 × 450 grid): 405,000 faces and 608,400 edges, matching the formula for that grid.

---

## #33: Black screen when the browser drops the 3D view

- **Affected:** v1.01 to v3.02
- **Fixed in:** v3.03
- **Found by:** code review while planning the v3.03 safeguards. Simulated in Chrome; not yet reproduced on a real iPhone.

**Symptom.** After a WebGL context loss (iPhones and iPads cause one when you switch apps or run low on graphics memory; desktop browsers after a GPU driver reset), the 3D view stayed black with no explanation until the page was reloaded.

**Cause.** Paradigm did not handle the `webglcontextlost` and `webglcontextrestored` events. three.js re-uploads geometry and textures on restore, but the reflection environment is a rendered texture whose content is lost, and nothing told the user what was happening.

**Fix.** Paradigm accepts the context loss so the browser can restore the view, and shows a message while it waits. On restore it rebuilds the reflection environment and refreshes every material. If the view isn't back within 6 seconds, a Reload button appears, and the library is kept.

**Verified.** In headless Chrome with `WEBGL_lose_context`, the pixels after a lose-and-restore matched those before it exactly. Losing the context without restoring it showed the Reload banner after 6 seconds. On a real iPhone (Safari), v3.03 loaded and kept working after switching apps and locking the phone. iOS did not drop the view in that test, so the recovery path itself is verified by simulation only.

---

## #21: Models with several texture files can't be fully textured

- **Affected:** v1.01, v1.02, v2.00
- **Fixed in:** v2.01 (commits `183e0c2`, `678a00d`)
- **Reported by:** maintainer

**Symptom.** Models whose parts use separate texture images, such as a body, a face and clothing in different files, showed up untextured or with one texture on every part:
- OBJ ignored its `.mtl` file, so every part was plain grey.
- glTF with an external `.bin` failed to open.
- FBX could not find external textures.
- "Add textures" put the same image on every part.

**Cause.** Only the model file was handed to the loaders, so they had no way to reach the files the model refers to. The texture tool also built a single texture set shared by all materials.

**Fix.**
- Files dropped or selected with the model (or a whole dropped folder) are matched by file name to the paths the model asks for. Windows paths, subfolders and spaces in names all work.
- OBJ reads its `.mtl` file. glTF reads external `.bin` and images. FBX reads external textures, including `.tga`.
- A message names any texture the model needs that wasn't included.
- New "Apply to" setting in the Textures panel: match by file name (default), all materials, or one material. Each material keeps its own UDIM layout.
- The library stores the linked files, so reopening a model keeps its textures.

**Verified.** Browser tests with generated models covered:
- OBJ + MTL with two textures, including a Windows-style `textures\` path
- a texture added to one part by name, and to all parts
- a missing-texture report
- a multi-file glTF with a texture in a subfolder and a file name with a space
- reopening the model from the library

---

## #22: Clear in the Textures panel breaks the 3D view

- **Affected:** v1.01, v1.02, v2.00
- **Fixed in:** v2.01 (commit `378e2aa`)
- **Found by:** browser testing during v2.01 development

**Symptom.** After adding textures, pressing Clear left the old textures on screen. The console showed `TypeError: Cannot read properties of undefined (reading 'replace')` on every frame.

**Cause.** Clear set the material's texture list to an empty string. The shader patch split that into `['']` and looked up a shader chunk with an empty name, which threw during shader compilation.

**Fix.** The shader patch now skips empty and unknown entries, and Clear rebuilds the textures properly for every material.

**Verified.** In the browser, adding a texture and pressing Clear brought back the original texture, with no console errors.

---

## #23: OBJ + MTL fails with `setMaterialOptions is not a function`

- **Affected:** v2.01 development build only (commit `183e0c2`), never released
- **Fixed in:** v2.01 (commit `678a00d`)
- **Found by:** browser testing before release

**Symptom.** Opening an OBJ with its `.mtl` file showed "Could not read that file: mc.setMaterialOptions is not a function".

**Cause.** In three.js r128, `setMaterialOptions` belongs to `MTLLoader`, not to the object returned by `parse()`.

**Fix.** The option is now set on the loader before parsing.

---

## #24: Viewer fails to start because `mk` is declared twice

- **Affected:** v2.00 development build only, never released
- **Fixed in:** v2.00, before publishing
- **Found by:** syntax check (`node --check`) before release

**Symptom.** `SyntaxError: Identifier 'mk' has already been declared`, which would have stopped the whole viewer from starting.

**Cause.** The new library card helper reused the name `mk`, which already held the measuring markers.

**Fix.** The helper was renamed to `libCard`.

---

## #11: Camera moves when changing focal length

- **Affected:** v1.02
- **Fixed in:** v2.00
- **Reported by:** maintainer (issue #11, with a screen recording)

**Symptom.** Moving the focal length slider or pressing a lens preset moved the camera, which disrupted the framing you had set.

**Cause.** To keep the model the same size on screen, each lens change also moved the camera closer or further away (a "dolly").

**Fix.** Changing the lens now only changes the field of view, and the camera stays where you put it. The old behavior is still available as the "Dolly to keep subject size" option in the Camera tab.

---

## Reporting a bug

Open an issue with the `bug` label. Include:
- the version, shown under the Paradigm logo
- your device and browser
- the steps to reproduce
- the model format

A screenshot or screen recording helps a lot.
