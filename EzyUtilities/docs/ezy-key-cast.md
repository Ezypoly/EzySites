---
description: Show keyboard shortcuts on screen in Windows recordings and live demos, map keystrokes to command names, and practice hotkeys with custom presets.
---

# EzyKeyCast

Ezy Key Cast is a Windows keystroke overlay and hotkey trainer for tutorials, streams and live demonstrations. Show the keys you press or display a command name your audience can understand, such as **UNDO** for **Ctrl+Z**.

## When it helps

| Use case | How it helps |
| --- | --- |
| Blender or design tutorials | Turn shortcuts into action labels such as MOVE, ROTATE and SCALE. |
| Screen recordings and live demos | Place the overlay on the monitor you use for the demonstration. |
| Learning a new keymap | Build a training pool from the shortcuts you want to practice. |
| Switching between workflows | Keep separate presets for editing, modeling and other applications. |

A basic keystroke overlay shows the keys pressed. EzyKeyCast can map combinations to readable labels, hide individual combinations and keep the mappings with each preset. Unmapped keys still show their normal labels. Standalone modifiers can be shown or hidden, with per-preset exceptions.

## Get started

Run **EzyKeyCastTrainer.exe** on Windows 10 or 11. The native app requires neither AutoHotkey nor .NET. Right-click its tray icon to choose a preset, configure the display or open **Training**. Left-click the tray icon to pause or resume the overlay.

Use **Edit active preset** to edit its INI file. The app reloads saved changes automatically. Copy a bundled example under a new name before modifying it. Presets control appearance, displayed labels and the training pool.

## Frequently asked questions

### Can it show a command name instead of the shortcut?

Yes. Add a mapping such as `Ctrl + Z=UNDO` in the preset's `[DisplayMap]`.

### Can I practice only the shortcuts I care about?

Yes. Set the training pool and exercise length in the preset. Exercises can contain 1–12 commands.
