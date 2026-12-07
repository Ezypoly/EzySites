---
description: How to get a crosshair that follows the mouse across the whole screen on Windows, for aligning elements in design, retouching and 3D work.
---

# How to get a crosshair cursor that follows the mouse on Windows

Windows can change the size and colour of the pointer, and it can show a ring around it, but it cannot draw guide lines across the screen. For aligning an element to something far away in the image, a pointer that shows only its own position is not enough.

Three ways to get a crosshair that follows the mouse.

## The pointer scheme

A crosshair pointer is one of the built-in cursor roles: applications request it themselves for drawing and map tools. You cannot paint it over the whole system from Settings, because the pointer shape belongs to whatever application has the cursor.

Where it does apply, it applies only inside that window. Move to the layer panel and the pointer becomes an arrow again.

## A ruler or a guide overlay

Design applications have their own guides: horizontal and vertical lines you drag out of the rulers, snapping and smart spacing. They are the right tool inside a document, and they stop at the canvas edge. Comparing an element in the canvas with something in another window, or with a reference image outside the application, needs something that spans the desktop.

## A screen-wide crosshair overlay

A small utility can draw two lines across the whole screen and keep them on the pointer. The lines belong to the desktop, not to an application, so they survive switching windows and work over any program.

[Ezy Cursor](https://ezypoly.gumroad.com/l/lbxbkr) does this: it is a tray utility that shows horizontal and vertical guides in thin, medium, dashed or dotted styles, and it can replace the pointer with a dot, ring or crosshair in the meantime. It is free.

## Placing the gap

Every guide style leaves a gap at the pointer. That is deliberate: lines drawn through the exact pixel you are aiming at hide the detail you were looking at.

- For retouching and pixel-level work, a small gap plus a small dot is enough.
- For layout work, a wider gap helps: the lines mark the row and column without covering the element itself.
- When the guides are for reference only and the pointer is in the way, hide the pointer and aim with the crosshair. Nothing is then covered except the point itself.

## Setting it up

1. Run the utility from any folder; it is portable.
2. Open its tray menu and pick a pointer shape. A ring reads well against busy backgrounds; a dot is the least intrusive.
3. Choose a guide style. If you only want the crosshair, hide the pointer: with no pointer visible, the guides stay on by design.
4. Adjust the colour of the guides separately from the cursor. On a light interface, a dark line; on dark, a light one.

## Where this does not help

- **Applications that draw their own cursors** ignore the system pointer, so neither the cursor shape nor the guide overlay appears inside them.
- **Exact measurements.** These are visual references, not a ruler: there is no distance readout and no snapping. If you need a number, the application's own measure tool is the answer.
- **Screen recordings.** Whether the guides are captured depends on the recording software: some capture the desktop composition, others only the application window.
