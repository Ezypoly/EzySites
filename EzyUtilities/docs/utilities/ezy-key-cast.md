---
description: >-
  Show keyboard shortcuts on screen in Windows recordings and live demos, map
  keystrokes to command names, and practice hotkeys with custom presets.
---

# Ezy Key Cast

<figure><img src="../.gitbook/assets/keycast-overlay.png" alt=""><figcaption></figcaption></figure>



Ezy Key Cast is a Windows keystroke overlay and hotkey trainer for tutorials, streams and live demonstrations. Show the keys you press or display a command name your audience can understand, such as **UNDO** for **Ctrl+Z**.



<figure><img src="../.gitbook/assets/keycast-commands.png" alt=""><figcaption></figcaption></figure>

## When it helps

| Use case                         | How it helps                                                        |
| -------------------------------- | ------------------------------------------------------------------- |
| Blender or design tutorials      | Turn shortcuts into action labels such as MOVE, ROTATE and SCALE.   |
| Screen recordings and live demos | Place the overlay on the monitor you use for the demonstration.     |
| Learning a new keymap            | Build a training pool from the shortcuts you want to practice.      |
| Switching between workflows      | Keep separate presets for editing, modeling and other applications. |

A basic keystroke overlay shows the keys pressed. Ezy Key Cast can map combinations to readable labels, hide individual combinations and keep the mappings with each preset. Unmapped keys still show their normal labels. Standalone modifiers can be shown or hidden, with per-preset exceptions.

## Features

* **On-screen keystrokes.** Show keyboard combinations during demonstrations. Target all displays or one selected monitor and choose English key labels or the current Windows layout.
* **Command names per application.** Map physical keys or combinations to labels such as **SAVE AS**. Use an empty label to hide a specific shortcut. Standalone modifiers have their own display setting.
* **Overlay styling.** Set position, font size, colors, opacity, fade timing and effects per preset. Adjust the overlay so it stays readable over the application you are demonstrating.
* **Hotkey practice.** Build an exercise from a comma-separated pool of your own keys and combinations. Use short exercises for a new keymap or a longer set to rehearse related commands.
* **Editable presets.** Keep separate INI files for each workflow. Bundled examples include Blender, OBS Studio, DaVinci Resolve and ZBrush.
* **Auto-update.** On launch the app checks the public Ezy-Releases repository, verifies a newer build with SHA-256 and restarts into it. Switch it off in the tray menu.

## Show keyboard input in a tutorial

Select a preset for the app, map the actions you will explain and choose the monitor your recorder captures. Position the overlay where it leaves important controls visible. Record a quick preview to check that the overlay appears in your capture mode. Pause it from the tray when you finish the demonstration.

## Showing keystrokes in a recording

Windows has no built-in keystroke overlay, so the keys you press stay invisible in a recording unless a tool draws them. The options differ in one respect: whether the overlay is tied to the recorder.

- **An overlay inside OBS.** A browser source fed by a community plugin renders keycaps in the stream. It works when OBS is the only recorder, and it disappears the moment you record with something else or demonstrate live in a call.
- **A script of your own.** AutoHotkey can draw the pressed key in a window above other applications, at the cost of maintaining positioning, fonts, hotkeys, multi-monitor setups and cleanup yourself.
- **A standalone overlay.** A separate window on the desktop appears in OBS captures, in a Teams or Zoom share and in a face-to-face demo, because it is simply another window on screen. Ezy Key Cast works this way.

What matters for the viewer is readability: show the command rather than the key, keep the card off the controls you are demonstrating, set the font size against a downscaled preview and let the card disappear after 600–900 ms.

The overlay sees what reaches the Windows keyboard hook. Keys swallowed by a low-level driver, or pressed in an application running as administrator while the overlay does not, will not appear; nor will anything an application suppresses, which is usually what you want for passwords.

## Download Ezy Key Cast

Ezy Key Cast is a free download from [GitHub Releases](https://github.com/Ezypoly/Ezy-Releases/releases/download/ezykeycast-v1.3.0/EzyKeyCast-v1.3.0-win-x64.zip). Every build, including older versions, stays in the [Ezy Releases repository](https://github.com/Ezypoly/Ezy-Releases/releases).

## Get started

Run **EzyKeyCast.exe** on Windows 10 or 11. The native app requires neither AutoHotkey nor .NET. Right-click its tray icon to choose a preset, configure the display or open **Training**. Left-click the tray icon to pause or resume the overlay.

Close the app from the tray menu, or press **Ctrl+Alt+Shift+Q**. That shortcut is global, so it works while another application is focused; the app warns you if another program already owns the combination.

Use **Edit active preset** to edit its INI file. The app reloads saved changes automatically. Copy a bundled example under a new name before modifying it. Presets control appearance, displayed labels and the training pool.

## Frequently asked questions

### Can it show a command name instead of the shortcut?

Yes. Add a mapping such as `Ctrl + Z=UNDO` in the preset's `[DisplayMap]`.

### Can I practice only the shortcuts I care about?

Yes. Set the training pool and exercise length in the preset. Exercises can contain 1–12 commands.

## Removing the app

Ezy Key Cast needs no installer. To remove it:

1. Exit it from the tray menu, or press **Ctrl+Alt+Shift+Q**.
2. Turn off the start-with-Windows option in its settings so the autostart entry is removed.
3. Delete `EzyKeyCast.exe` and the `Ezy Key Cast` folder in `%APPDATA%`, which holds the settings and your presets. Older builds used `Ezy Key Cast Trainer` there; the new version copies those settings over on first start, so the old folder can be removed as well.
