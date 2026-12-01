# Changelog

Format: newest first. Version rules are in the README.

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
