---
description: >-
  Windows precision mouse pointer with predefined cursor shapes, mouse-following
  crosshair guides with a center gap, and live color controls for design and
  alignment.
---

# Ezy Cursor — Windows Cursor Customizer & Screen Crosshair

<figure><img src="../.gitbook/assets/image (2).png" alt="Ezy Cursor controls"><figcaption></figcaption></figure>

Ezy Cursor (also known as EzyCursor) is a Windows tray utility that replaces the standard mouse pointer with one of 14 predefined cursor shapes whose colors and outline can be adjusted, can hide the pointer entirely, and optionally displays horizontal and vertical screen-wide guides that follow the pointer. It helps you see exactly where you are pointing, compare positions on screen and reduce visual clutter when working with detailed graphics.

## What is Ezy Cursor useful for?

<figure><img src="../.gitbook/assets/image (3).png" alt="Ezy Cursor preview"><figcaption></figcaption></figure>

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
* **Four screen guide styles:** thin solid, medium solid, dashed and dotted. All four leave a gap around the pointer. Select **None** to hide the guides while a cursor shape is visible; when the pointer itself is hidden, the guides stay on automatically.
* **Always on top:** the guides stay above other windows, including applications that keep themselves in front, and pause while the tray menu is open.
* **Live color controls:** adjust hue, saturation and brightness independently for the cursor, guide lines and cursor outline. Changes preview as you drag. **OK** saves the color and **Cancel** restores the previous color.
* **Optional cursor outline:** adjust contrast against light, dark or complex backgrounds.
* **Context-sensitive cursor control:** text, links, pen, crosshair, up-arrow and the touch pointers either keep the standard Windows cursors or use the selected shape. Wait, busy, resize and forbidden cursors always stay standard, because replacing them would hide what the system is telling you. This choice is unavailable while the cursor is drawn by the overlay.
* **Graphical cursor:** with **Draw cursor in the overlay** enabled the shape is painted by the application instead of being a Windows cursor, so it keeps showing while Windows hides the pointer during typing. Every pointer role is blanked in that mode, so a second cursor never appears, and the shape is drawn at the display scale of the monitor the pointer is on.
* **Quick tray controls:** switch custom cursors on or off, change shapes and guides, and optionally start with Windows. The shape picker stays open while you try different cursors. Click outside the menu to close it.
* **Persistent settings:** your preferences are retained between launches.
* **Direct executable:** the C# WinForms app runs from `EzyCursor.exe`. The Slim arrow has a redrawn silhouette with its click point at the tip.

## Why choose an alternative cursor instead of the default Windows arrow?

A standard arrow works well for general navigation, but its shape can obscure fine visual details. Ezy Cursor lets you select a compact marker or a more visible ring depending on the task. Unlike guides confined to a single editor, its screen overlay provides a visual reference outside individual document canvases. Cursor shapes and guides can be adjusted separately, so you can use a minimal pointer without guides or combine a pointer with a full-screen crosshair when alignment matters.

## Download Ezy Cursor

Ezy Cursor is intended to be available as a free download on Gumroad.

## Getting started

1. On Windows x64, run the portable **EzyCursor.exe** from any folder.
2. If .NET 8 Desktop Runtime x64 is missing, follow the launch prompt to download it from Microsoft. Install the runtime and run **EzyCursor.exe** again.
3. Click or right-click the Ezy Cursor icon in the Windows notification area.
4. Choose a cursor under **Cursor shape** — **None** sits at the top and hides the pointer — then select a guide style if needed.
5. Adjust colors and the cursor outline in the appearance menu.
6. Use **Exit** in the tray menu to close the utility and restore the original Windows cursor settings.

Launching the app a second time brings the running copy forward instead of starting another one. Exit it before replacing the executable with a newer build.

## Frequently asked questions

### How can I get a full-screen crosshair that follows my mouse on Windows?

Launch Ezy Cursor, open its tray menu and select a guide style. Horizontal and vertical lines follow the mouse pointer and stop short of its center. Select **None** to hide them while a cursor shape is visible.

### Can I replace the Windows arrow with a small dot or a ring?

Yes. Ezy Cursor offers three dot sizes, ring shapes, crosshairs and several pointer shapes.

### Can I import or draw my own cursor shape?

No. Ezy Cursor offers predefined shapes with adjustable colors and outline; it is not a cursor shape editor.

### Can I use the screen guides without replacing the standard mouse pointer?

Not while the custom cursor is off. **Use custom cursor** is the master switch: turning it off returns the standard Windows pointer and switches the guides off with it. Switching it back on restores the guide style you had before.

To keep the guides but hide the pointer, choose **None** as the cursor shape.

### Can I hide the mouse pointer and work with only the guides?

Choose **None** as the cursor shape. The pointer becomes invisible and the crosshair is what you aim with; the usual gap around the pointer position is kept.

While the pointer is hidden the guides always stay on: **None** is disabled in the guide style menu, and if the app starts with the pointer hidden and no guide style it restores the last style used. Otherwise there would be nothing on screen to aim with. Selecting a visible cursor shape again brings **None** back for the guides.

### Why does the pointer disappear when I start typing?

Windows hides the pointer as soon as you type. Turn on **Draw cursor in the overlay** in the tray menu: the shape is then painted by the application rather than by Windows, so it stays visible while typing. In that mode the pointer roles are blanked, so the system cursor does not appear next to the drawn shape, and the shape is scaled to the display scale of the monitor under the pointer. Turn it off to go back to a normal Windows cursor.

### Does Ezy Cursor measure distances or snap objects into alignment?

No. Its guides are visual references, not a numerical ruler, snapping tool or replacement for an editor's precision controls.

### Does it work in every application?

Windows applications may provide their own cursors, overriding the system cursor scheme. Application-specific compatibility and capture of cursors or guides in recordings can vary.

### Does Ezy Cursor require installation?

Ezy Cursor is portable. Run `EzyCursor.exe` directly from a folder. The app requires .NET 8 Desktop Runtime x64, which you only need to install if it is missing.

### Where are the settings stored?

Generated cursors, `settings.json`, `originals.json` (the saved original cursor scheme) and a diagnostic `EzyCursor.log` are stored in `%LOCALAPPDATA%\EzyCursorTray`.

### How do I restore the normal Windows mouse cursor?

Disable **Use custom cursor** to switch to standard Windows cursors; the guides are switched off with it. Or select **Exit** to restore the original cursor settings and close the application. Ezy Cursor also repairs cursor values left behind by a session that was closed abruptly.

### How do I uninstall Ezy Cursor?

Choose **Uninstall…** at the bottom of the tray menu. It restores the normal Windows cursors, removes the **Start with Windows** entry, deletes the settings folder and offers to delete `EzyCursor.exe` itself.

Deleting only the executable is not enough: the autostart entry and the folder above remain, and if the app was closed while a custom cursor was active, Windows keeps pointing at generated cursor files in that folder.

## Related tools

- [Ezy Key Cast](ezy-key-cast.md)
- [Ezy Screenshot Frame](ezy-screenshot-frame.md)
