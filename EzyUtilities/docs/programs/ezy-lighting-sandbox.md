---
description: Browser-based scene lighting and color palette sandbox for testing key, fill and rim lighting, material roughness, and colors from reference images.
---

# EzyLightingSandbox

Ezy Lighting Sandbox is a browser-based tool for exploring **scene lighting and color palettes** before setting up a full scene in Blender, Unreal Engine or another 3D application. Use it to see how light colors and material choices affect each other.

## What makes it different from a palette generator?

A palette generator helps pick swatches. This sandbox puts those colors into a scene preview, where you can compare light roles, brightness, shadows and reflections. Test whether a cool fill preserves a warm key, whether a rim light separates the subject from the background, or how the same scheme reads on metallic and dielectric materials.

- Set key, fill, rim and practical light roles.
- Compare rough and glossy surfaces using material and roughness controls.
- Start with a scene plan such as **Portrait**, **Product**, **Golden Hour** or **Noir**, or generate a random scene.
- Use **Build From Reference** to start from a reference image.
- Save and reload scenes or settings. Copy the palette as an image or as a color prompt.

## Get started

Open **Ezy_Color_Scheme.html** in a browser. The current file loads p5.js from a CDN, so it needs network access to load that dependency. Choose a scene plan, adjust the lights and material, then export the palette when it reads the way you want.

## Can I transfer the lighting setup to my renderer?

Use the palette and scene preview as reference when rebuilding the setup. Rendering engines, exposure settings and material models affect how the colors will look in the final scene.
