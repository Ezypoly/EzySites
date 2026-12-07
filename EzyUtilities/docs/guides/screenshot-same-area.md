---
description: How to capture the same screen region every time on Windows 11, instead of selecting the area again for every screenshot.
---

# How to screenshot the same area every time on Windows

The built-in snip (`Win+Shift+S`) starts from a fresh selection every time. For a documentation set, a bug report or a design review, that means dragging the same rectangle dozens of times, and the resulting images never line up.

Windows itself does not remember a capture region. Three tools do.

## Snipping Tool

It captures rectangles, windows and full screens, and it can record video. It cannot keep a region between captures: each new snip begins with the selection cursor, and the last rectangle is not restored. For a one-off it is the fastest option; for a series it is the slowest.

## ShareX

A mature open-source capture tool with saved region presets, uploads and automation. It can remember regions and run workflows after each capture. The cost is a dense settings tree and a footprint far beyond one task.

## A frame that stays on screen

Instead of remembering coordinates in a settings dialog, a persistent frame shows you exactly what will be captured.

[Ezy Screenshot Frame](https://ezypoly.gumroad.com/l/ndnpym) keeps a resizable frame on screen. You place it once; a hotkey captures precisely what is inside it. It is free and runs as a single executable.

## Why a visible frame helps

- **What you see is what you get.** No surprises about whether the region moved after a window was resized or a monitor was replugged.
- **Review before capture.** Problems in the frame (a tooltip, a notification, a highlighted row) are visible before the shot exists.
- **Alignment across a series.** Two screenshots taken minutes apart share the same crop, so they can be compared or dropped into the same document slide.

## Setting it up

1. Run the frame and drag it over the part of the window you capture repeatedly.
2. Resize it by dragging the edges; the width and height can also be typed into the toolbar fields, which is faster when you need an exact size.
3. Assign the hotkeys you will actually use. Save and Copy are the ones worth setting first.
4. Capture, then keep working: the frame stays where it is.

## Annotations without a second app

Cropping is usually half the job; the other half is an arrow, a rectangle or a step number. Adding those in a separate editor means a round trip through an image application.

A frame tool that annotates before export removes that trip: draw inside the frame, then copy or save once. Keep annotations thin and dark if the screenshot will be viewed on a light page, and avoid the blur tool around text you want readable.

## Limitations

A frame is a window, so it cannot be included in its own capture; whatever it covers is not part of the screenshot. On multi-monitor setups it lives on one monitor at a time. And captured regions cannot exceed the screen: for a long scrolling page, stitching several shots is still the answer.
