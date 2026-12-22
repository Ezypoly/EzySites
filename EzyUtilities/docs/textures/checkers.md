---
description: Free UV checker textures for 3D — four clean pixel-perfect checker maps with bright corner dots, 0-0 origin and A1–H8 coordinates for tracking UV unwraps in Blender, Maya, 3ds Max and Unreal Engine.
---

# UV Checker Textures — Pixel-Perfect Engineering Checkers for 3D

Four free UV checker textures for inspecting UV unwraps: **Blueprint**, **Draft**,
**Graphite** and **Teal**. Every map is a clean 1024 × 1024 pixel grid with an
8 × 8 layout, A1–H8 coordinate labels and bright cross dots at the grid corners,
including the 0-0 UV origin in the bottom-left cell. Use them with texture
anti-aliasing turned off so the grid stays pixel-perfect and you can see exactly
where a UV island sits, whether it is stretched, flipped or rotated.

## Download

All four checkers are 1024 × 1024 PNG files:

| Checker | Palette | Download |
| --- | --- | --- |
| Blueprint | Saturated blue | <a href="../.gitbook/assets/ezy-uv-checker-blueprint-1024.png" download>ezy-uv-checker-blueprint-1024.png</a> |
| Draft | Light grey | <a href="../.gitbook/assets/ezy-uv-checker-draft-1024.png" download>ezy-uv-checker-draft-1024.png</a> |
| Graphite | Dark grey | <a href="../.gitbook/assets/ezy-uv-checker-graphite-1024.png" download>ezy-uv-checker-graphite-1024.png</a> |
| Teal | Dark teal | <a href="../.gitbook/assets/ezy-uv-checker-teal-1024.png" download>ezy-uv-checker-teal-1024.png</a> |

## The four checkers

### Blueprint

<figure><img src="../.gitbook/assets/ezy-uv-checker-blueprint-1024.png" alt="Blueprint UV checker texture, 1024 x 1024, A1-H8 grid"><figcaption>Blueprint — 1024 × 1024 PNG</figcaption></figure>

### Draft

<figure><img src="../.gitbook/assets/ezy-uv-checker-draft-1024.png" alt="Draft UV checker texture, 1024 x 1024, A1-H8 grid"><figcaption>Draft — 1024 × 1024 PNG</figcaption></figure>

### Graphite

<figure><img src="../.gitbook/assets/ezy-uv-checker-graphite-1024.png" alt="Graphite UV checker texture, 1024 x 1024, A1-H8 grid"><figcaption>Graphite — 1024 × 1024 PNG</figcaption></figure>

### Teal

<figure><img src="../.gitbook/assets/ezy-uv-checker-teal-1024.png" alt="Teal UV checker texture, 1024 x 1024, A1-H8 grid"><figcaption>Teal — 1024 × 1024 PNG</figcaption></figure>

## What the markings mean

- **0-0 origin.** The bottom-left corner of the map is the 0-0 UV point, marked
  with a bright cross in cell A1. If an island does not sit on it in the UV
  editor, the model is offset from the origin.
- **Bright dots.** Every grid corner carries a cross, so a sparse unwrap still
  shows where the cells and the origin are, even at small sizes.
- **A1–H8 coordinates.** Columns are lettered A to H from left to right, rows are
  numbered 1 to 8 from bottom to top. A flipped or rotated island is obvious from
  the labels alone.
- **Pixel-perfect grid.** Lines, crosses and labels are drawn for an exact
  1024 × 1024 map, so every cell and border is where it should be when the image
  is shown 1:1.

## How to use a checker

1. Assign the PNG as an image texture on the material or object you are checking.
2. Turn texture anti-aliasing off: set magnification and minification filtering
   to **Closest** / **Nearest** / **Point**, and disable mipmaps and anisotropic
   filtering where the software offers them. In Blender set the Image Texture
   node's **Interpolation** to **Closest**; in Maya and 3ds Max use the point /
   unfiltered sampling mode.
3. Show the texture at 100% zoom so one texture pixel lands on one screen pixel.
   The grid should look crisp; blurry or shimmering lines mean filtering is still
   on.
4. Check the unwrap: cells should stay square and the labels should read
   correctly. Stretched cells mean uneven texel density, mirrored letters mean a
   flipped island, and a misaligned origin means the UVs are offset from 0-0.

## Which checker to pick

- **Blueprint** is the most contrasty map and reads well on dark viewports and
  small previews.
- **Draft** is the quietest map, suited for checking large models where strong
  colors would distract from the surface.
- **Graphite** and **Teal** sit in between and stay readable on bright scenes
  and on dark UI themes.

All checkers are free to use in personal and commercial 3D projects.

## FAQ

### What are these UV checkers for?

To see how a UV unwrap maps onto a model: where the islands land, how even the
texel density is, whether anything is stretched, flipped or rotated, and where
the 0-0 origin sits.

### Why turn texture anti-aliasing off?

Any filtering blends the grid lines with the background and hides one-pixel
details. With filtering off, the lines and the crosses stay exact and you can
judge the unwrap down to the pixel.

### Do they work in Blender, Maya, 3ds Max, Unreal Engine and Unity?

Yes — they are ordinary PNG textures, so any 3D program that can load an image
texture can use them. The only requirement is to switch its texture filtering to
the nearest / point mode.

### Are the textures seamless?

Every map is designed on a full 0-1 UV square with the grid laid out to the edges,
so it tiles cleanly across the 0-1 boundary.
