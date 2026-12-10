---
description: Capture the same screen area repeatedly on Windows with a reusable screenshot frame, instant clipboard copy, PNG export and built-in annotations.
---

# Ezy Screenshot Frame — Reusable Screen Capture Regions for Windows

Ezy Screenshot Frame is a portable Windows screenshot tool with a **reusable capture region**. Position and resize the frame over part of your screen, then capture the same area again as the content changes. For a quick one-off screenshot, drag over an area and release to copy it straight to the clipboard.

<figure><img src="../.gitbook/assets/screenshot-frame-anatomy.png" alt="The frame border carries the toolbars; the middle is the capture area"><figcaption>The border holds the controls, the capture area in the middle stays free.</figcaption></figure>

## What makes a reusable screenshot frame useful?

In a typical drag-to-snip workflow, each screenshot starts with a new selection. Ezy Screenshot Frame lets you define the region once and keep adjusting it until the edges are where you want them. You can then save a PNG, copy the region or send it to your configured image editor using the same framing. The capture and drawing controls sit outside the frame so they leave the selected area visible.

| Use case | How the frame helps |
| --- | --- |
| Before-and-after screenshots | Capture matching crops while changing a design, adjusting a render or testing a fix. |
| Bug reports and QA | Reuse the same region across UI states and mark the problem with an arrow or rectangle. |
| Tutorials and documentation | Keep screenshots of the same dialog or panel consistently framed across several steps. |
| Quick feedback in chat | Copy a one-off region directly to the clipboard and paste it into the conversation. |
| Screenshots with exact dimensions | Enter the capture width and height, then move the frame over the content you need. |

## Choose a capture mode

- **Instant region copy** works like a quick snip. Drag a rectangle and release to copy its contents to the clipboard.
- **Place persistent frame** starts with the same drag gesture and leaves the frame on screen with its controls. Use it to fine-tune the crop, annotate the region or capture it repeatedly.
- **Auto-update** checks the public Ezy-Releases repository on launch and restarts into a newer build after verifying its SHA-256. Switch it off in the tray menu.

At any time during either selection gesture, press **Esc** or right-click to cancel. Click the tray icon to show or hide the frame.

<figure><img src="../.gitbook/assets/screenshot-frame-modes.png" alt="Instant region copy and the persistent frame"><figcaption>Both start with the same drag; the difference is what stays on screen.</figcaption></figure>

## Save, copy or send to an editor

- **SAVE** writes a PNG to your configured screenshot folder.
- **COPY** copies the selected region to the clipboard. With the pointer over the frame, **Ctrl+C** copies and hides the frame.
- **SEND** opens the capture in your configured image editor.
- **OPEN** opens your screenshot folder.
- **The width and height fields** in the action toolbar set the capture size. Click one, type the value, and press **Enter**; **Tab** moves to the other field and **Esc** cancels. The frame resizes in place, so you never leave the capture to set it up.

Hotkeys are global while the frame is on screen: save, copy and send work from any application and are released when the frame hides. Showing the frame, the instant region copy and placing a frame stay available while the app runs.

**Esc**, **Ctrl+C** and **Ctrl+Z** apply anywhere over the frame as well, the capture area included. Outside the frame the key reaches the application underneath, so shortcuts in your other windows keep working.

## Annotate the selected area

Choose **Freehand**, **Rectangle**, **Arrow**, **Line** or **Eraser** from the drawing toolbar, where every button shows the tool itself, or press **1–5** with the pointer anywhere over the frame, the capture area included. Each tool remembers its own color and stroke width. Scroll to change the active stroke width, press **Ctrl+Z** to undo, or press **Delete** to clear the drawings. Hiding the frame clears its annotations, so you can reuse the crop for a fresh screenshot.

## Compared with other capture tools

The built-in snip (**Win+Shift+S**) starts from a fresh selection every time and does not restore the last rectangle, which makes it the slowest option for a series of shots. **ShareX** remembers regions and runs workflows after each capture, at the cost of a dense settings tree and a footprint beyond one task.

A visible frame takes a third route: instead of storing coordinates in a dialog, it shows what will be captured. You place it once and a hotkey captures exactly what is inside it.

- **What you see is what you get.** No surprises after a window resize or a monitor swap.
- **Review before capture.** A tooltip, a notification or a highlighted row inside the frame is visible before the shot exists.
- **Alignment across a series.** Two screenshots taken minutes apart share the same crop, so they can be compared or placed on the same slide.

Limitations: the frame cannot be part of its own capture, it lives on one monitor at a time, and a capture cannot exceed the screen.

## Download Ezy Screenshot Frame

Ezy Screenshot Frame is a free download from [GitHub Releases](https://github.com/Ezypoly/Ezy-Releases/releases/download/ezyscreenshotframe-v1.3.0/EzyScreenshotFrame-v1.3.0-win-x64.zip). Every build, including older versions, stays in the [Ezy Releases repository](https://github.com/Ezypoly/Ezy-Releases/releases).

## Get started

Run **EzyScreenshotFrame.exe** from a writable folder on Windows x64. If .NET 10 Desktop Runtime x64 is missing, the launch dialog offers a download from Microsoft. Right-click the tray icon for the frame actions, the folders, the theme, hotkeys and startup behavior. The app stores its settings, including frame geometry, in `settings.json` next to the executable.

| Action | Default shortcut |
| --- | --- |
| Copy a newly selected region | **Win+Alt+S** |
| Place a reusable screenshot frame | **Print Screen** |
| Show or hide the frame | **Ctrl+Print Screen** |
| Save as PNG | **Ctrl+Alt+S** |
| Copy the framed region | **Ctrl+Alt+C** |
| Open the capture in an image editor | **Ctrl+Alt+E** |

## Frequently asked questions

### How do I take multiple screenshots of the exact same area?

Use **Place persistent frame**, position it once and keep it in place while the content changes. Use **SAVE** after each change to capture matching crops.

### Can I copy a screen region without saving a file?

Yes. Use **Instant region copy** for a one-off region, or **COPY** for the area already inside the frame.

### Can I use my own screenshot editor?

Yes. Configure your editor and use **SEND** or **Ctrl+Alt+E** to open a capture there.

## Removing the app

Ezy Screenshot Frame is portable, so it has no entry in Windows **Settings → Apps**. To remove it completely:

1. Exit it from the tray menu.
2. Turn off **Run at Windows startup**. This clears the registry entry and any shortcut the app placed in your Startup folder.
3. Delete `EzyScreenshotFrame.exe` and its `settings.json`.
4. Optionally delete `%TEMP%\EzyScreenshotFrame`, where **SEND** keeps temporary captures.
