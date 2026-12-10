---
description: >-
  Windows precision mouse pointer with predefined cursor shapes, mouse-following
  crosshair guides with a center gap, and live color controls for design and
  alignment.
---

# Ezy Cursor

<figure><img src="../.gitbook/assets/Untitled-1.png" alt=""><figcaption></figcaption></figure>



<figure><img src="../.gitbook/assets/image (2).png" alt="Ezy Cursor controls"><figcaption></figcaption></figure>

Ezy Cursor (also known as EzyCursor) is a Windows tray utility that replaces the standard mouse pointer with one of 14 predefined cursor shapes whose colors and outline can be adjusted, can hide the pointer entirely, and optionally displays horizontal and vertical screen-wide guides that follow the pointer. It helps you see exactly where you are pointing, compare positions on screen and reduce visual clutter when working with detailed graphics.

<figure><img src="../.gitbook/assets/image (3).png" alt="Ezy Cursor preview"><figcaption></figcaption></figure>

## What is Ezy Cursor useful for?

| Use case                                       | How Ezy Cursor helps                                                                                                              |
| ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| 3D modeling and digital art                    | A small dot or crosshair makes it easier to see the detail beneath the pointer.                                                   |
| UI and UX design                               | Horizontal and vertical guides provide a quick visual reference when comparing interface elements.                                |
| Photoshop, Blender and Unreal Engine workflows | Choose a less intrusive system pointer for detailed work where the application uses the Windows cursor.                           |
| Image editing and visual inspection            | Compare the alignment of edges, objects and features across an image.                                                             |
| Screen recording and tutorials                 | A contrasting cursor or ring can make pointer movements easier for viewers to follow, where the recording software captures them. |
| Finding the mouse pointer                      | Choose a distinctive shape, color and outline to improve visibility against busy backgrounds.                                     |
| Desktop alignment and visual measurement       | Use a mouse-following crosshair as a visual reference across the screen, without measuring numerical distances.                   |

## Features

* **14 predefined cursor shapes:** 4, 6 and 8 pixel dots, crosshair, small and medium rings, ring with center dot, X cross, compact plus, square, slim arrow and three angular pointers. **None** at the top of the list hides the pointer completely.
* **Four screen guide styles:** thin solid, medium solid, dashed and dotted. All four leave a gap around the pointer. **Use screen guides** switches the crosshair on or off independently of the cursor, and the last style you picked comes back when you switch it on again.
* **Always on top:** the guides stay above other windows, including applications that keep themselves in front, and pause while the tray menu is open.
* **Live color controls:** adjust hue, saturation and brightness independently for the cursor, guide lines and cursor outline. Changes preview as you drag. **OK** saves the color and **Cancel** restores the previous color.
* **Optional cursor outline:** adjust contrast against light, dark or complex backgrounds.
* **Context-sensitive cursor control:** text, links, pen, crosshair, up-arrow and the touch pointers either keep the standard Windows cursors or use the selected shape. Wait, busy, resize and forbidden cursors always stay standard, because replacing them would hide what the system is telling you.
* **Quick tray controls:** switch custom cursors and screen guides on or off independently, change shapes and guide styles, and optionally start with Windows. The shape picker stays open while you try different cursors. Click outside the menu to close it.
* **Auto-update:** on launch the app checks the public Ezy-Releases repository, verifies a newer build with SHA-256 and restarts into it. Switch it off in the tray menu.
* **Persistent settings:** your preferences are retained between launches.
* **Direct executable:** the C# WinForms app runs from `EzyCursor.exe`. The Slim arrow has a redrawn silhouette with its click point at the tip.

## Why choose an alternative cursor instead of the default Windows arrow?

A standard arrow works well for general navigation, but its shape can obscure fine visual details. Ezy Cursor lets you select a compact marker or a more visible ring depending on the task. Unlike guides confined to a single editor, its screen overlay provides a visual reference outside individual document canvases. Cursor shapes and guides can be adjusted separately, so you can use a minimal pointer without guides or combine a pointer with a full-screen crosshair when alignment matters.

## Crosshairs and guide lines across the screen

Windows can change the size and colour of the pointer, but it cannot draw guide lines across the screen. A crosshair pointer is a cursor role that applications request themselves, so it applies inside that window only: move to the layer panel and the arrow is back.

Design applications have their own guides — horizontal and vertical lines dragged from the rulers, with snapping and smart spacing. They are the right tool inside a document and they stop at the canvas edge, which is why comparing an element with something in another window needs a reference that spans the desktop.

Every guide style in Ezy Cursor leaves a gap at the pointer, deliberately: lines drawn through the exact pixel you are aiming at hide the detail you were looking at. For retouching, a small gap and a small dot is enough; for layout, a wider gap marks the row and column without covering the element.

These are visual references, not a ruler: there is no distance readout and no snapping. Applications that draw their own cursor ignore the system pointer, and whether the guides appear in a recording depends on the recording software.

## Download Ezy Cursor

Ezy Cursor is a free download from [GitHub Releases](https://github.com/Ezypoly/Ezy-Releases/releases/download/ezycursor-v7.1.0/EzyCursor-v7.1.0-win-x64.zip). Every build, including older versions, stays in the [Ezy Releases repository](https://github.com/Ezypoly/Ezy-Releases/releases).<br>

## Get started

1. On Windows x64, run the portable **EzyCursor.exe** from any folder.
2. If .NET 8 Desktop Runtime x64 is missing, follow the launch prompt to download it from Microsoft. Install the runtime and run **EzyCursor.exe** again.
3. Click or right-click the Ezy Cursor icon in the Windows notification area.
4. Choose a cursor under **Cursor shape** — **None** sits at the top and hides the pointer — then switch on **Use screen guides** and pick a style if needed.
5. Adjust colors and the cursor outline in the appearance menu.
6. Use **Exit** in the tray menu to close the utility and restore the original Windows cursor settings.

Launching the app a second time brings the running copy forward instead of starting another one. Exit it before replacing the executable with a newer build.

## Frequently asked questions

### How can I get a full-screen crosshair that follows my mouse on Windows?

Launch Ezy Cursor, open its tray menu, switch on **Use screen guides** and pick a style. Horizontal and vertical lines follow the mouse pointer and stop short of its center. Turn **Use screen guides** off to hide them while the cursor stays as it is.

### Can I replace the Windows arrow with a small dot or a ring?

Yes. Ezy Cursor offers three dot sizes, ring shapes, crosshairs and several pointer shapes.

### Can I import or draw my own cursor shape?

No. Ezy Cursor offers predefined shapes with adjustable colors and outline; it is not a cursor shape editor.

### Can I use the screen guides without replacing the standard mouse pointer?

Yes. **Use screen guides** is a separate switch: turn **Use custom cursor** off and the guides keep working, so you can keep the standard Windows arrow and still use the full-screen crosshair. The two switches do not affect each other.

To keep the guides but hide the pointer instead, choose **None** as the cursor shape.

### Can I hide the mouse pointer and work with only the guides?

Choose **None** as the cursor shape and make sure **Use screen guides** is on. The pointer becomes invisible and the crosshair is what you aim with; the usual gap around the pointer position is kept.

Because the switches are independent, the guides can also be on while the standard pointer is visible, or off while the pointer is hidden. If you turn both off, nothing is drawn on screen.

### Does Ezy Cursor measure distances or snap objects into alignment?

No. Its guides are visual references, not a numerical ruler, snapping tool or replacement for an editor's precision controls.

### Does it work in every application?

Windows applications may provide their own cursors, overriding the system cursor scheme. Application-specific compatibility and capture of cursors or guides in recordings can vary.

### Does Ezy Cursor require installation?

Ezy Cursor is portable. Run `EzyCursor.exe` directly from a folder. The app requires .NET 8 Desktop Runtime x64, which you only need to install if it is missing.

### Where are the settings stored?

Generated cursors, `settings.json`, `originals.json` (the saved original cursor scheme) and a diagnostic `EzyCursor.log` are stored in `%LOCALAPPDATA%\EzyCursorTray`.

### How do I restore the normal Windows mouse cursor?

Disable **Use custom cursor** to switch to standard Windows cursors; the guides keep their own setting. Or select **Exit** to restore the original cursor settings and close the application. Ezy Cursor also repairs cursor values left behind by a session that was closed abruptly.

## Removing the app

Choose **Uninstall…** at the bottom of the tray menu. It removes the whole application in one step:

1. restores the normal Windows cursors, including values left behind by a session that was closed abruptly;
2. removes the **Start with Windows** entry;
3. deletes `%LOCALAPPDATA%\EzyCursorTray`, which holds the settings, the saved original cursor scheme, the log and the generated cursor files;
4. asks whether to delete `EzyCursor.exe` as well — the file disappears a few seconds after the application closes.

To remove the application by hand instead:

1. Choose **Exit** in the tray menu so the normal cursors are restored.
2. Clear **Start with Windows** in the tray menu.
3. Delete `EzyCursor.exe`.
4. Delete `%LOCALAPPDATA%\EzyCursorTray`.

Deleting only the executable is not enough: the autostart entry keeps pointing at a missing file, the settings folder stays behind, and if the application was closed while a custom cursor was active, Windows keeps pointing at generated cursor files inside that folder.
