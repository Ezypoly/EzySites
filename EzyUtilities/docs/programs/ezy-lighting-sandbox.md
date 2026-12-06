---
description: Browser-based scene lighting and color palette sandbox for testing key, fill and rim lighting, material roughness, and colors from reference images.
---

# Ezy Lighting Sandbox — Browser-Based 3D Lighting & Color Palette Simulator

Ezy Lighting Sandbox is a browser-based tool for exploring **scene lighting and color palettes** before setting up a full scene in Blender, Unreal Engine or another 3D application. Use it to see how light colors and material choices affect each other.

## What makes it different from a palette generator?

A palette generator helps pick swatches. This sandbox puts those colors into a scene preview, where you can compare light roles, brightness, shadows and reflections. Test whether a cool fill preserves a warm key, whether a rim light separates the subject from the background, or how the same scheme reads on metallic and dielectric materials.

## Features

- **Key, fill, rim and practical lights.** Give each light a role, edit its color and adjust brightness independently. Compare subject contrast, shadow color and separation from the background.
- **Material response.** Switch between dielectric and metallic surfaces and adjust roughness to see how reflections and highlights affect the palette.
- **Scene plans and reference images.** Start with **Portrait**, **Product**, **Golden Hour** or **Noir**, generate a random scene, or use **Build From Reference** to start from an image.
- **Lighting controls.** Adjust global intensity, reflections, ambient light and shadow lift. Advanced controls include falloff, bounce and specular strength.
- **Reusable palettes and setups.** Save and reload scenes or settings; the current scene is also kept automatically between visits. Copy the palette table as an image or copy the color prompt for another workflow.

## Plan a three-point lighting setup

Start with **Portrait** and use the key light to set the main color and value. Adjust the fill to open the shadows, then set a rim light that separates the subject from the background. Switch the material and vary roughness to check whether highlights overpower the palette. Save the scene if you want to compare another version later.

## Get started

Open **Ezy_Color_Scheme.html** in a browser. The page is a single self-contained file: the rendering library is embedded, so it works offline and needs no network access. Choose a scene plan, adjust the lights and material, then export the palette when it reads the way you want. The working scene is kept automatically and restored the next time you open the page.

## Can I transfer the lighting setup to my renderer?

Use the palette and scene preview as reference when rebuilding the setup. Rendering engines, exposure settings and material models affect how the colors will look in the final scene.

## Removing the app

The sandbox is a single HTML file with no installer and no background process, so deleting the file removes the tool. Your scenes and settings stay in the browser's storage for that page: clear the site data for `Ezy_Color_Scheme.html` if you want those removed as well.

## Related tools

- [Ezy Prompt Graph](ezy-prompt-graph.md)
- [Ezy Screenshot Frame](../utilities/ezy-screenshot-frame.md)
