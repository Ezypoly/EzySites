---
description: How to display the keys you press on screen while recording a tutorial, a demo or a stream on Windows 11, with the options that actually work.
---

# How to show key presses on screen while recording on Windows

Windows has no built-in keystroke overlay. If you record a tutorial, a live demo or a stream, the keys you press stay invisible unless you add a tool that draws them.

There are three practical ways, and they differ in one thing: whether the overlay is tied to your recording app.

## Option 1: an overlay inside your recorder

OBS Studio users can add an input overlay through a browser source. A community plugin feeds it the key events and it renders keycaps in the stream.

- **Works when:** you record and stream exclusively through OBS.
- **Breaks when:** you record with something else, share your screen in a call, or demonstrate software live on the machine. The overlay exists only inside the OBS scene.

## Option 2: a script you write yourself

AutoHotkey can draw a window with the pressed key and it can be shown over any application. The trade-off is that you maintain the script: positioning, fonts, hotkeys, multi-monitor setups and cleanup on exit are all yours to handle.

## Option 3: a standalone overlay

A separate overlay sits on top of the desktop, independent of the recorder. It appears in OBS captures, in Teams or Zoom shares, and in a face-to-face demo, because it is simply another window on screen.

[Ezy Key Cast](https://ezypoly.gumroad.com/l/ufoczm) works this way: it runs in the tray, draws the pressed keys in a card you position once, and can show command names instead of raw keys. It is free and it stores its settings in a preset file.

## What actually matters for viewers

A keystroke overlay is only useful if the audience can read it.

- **Show the command, not the key.** `Ctrl+Shift+E` means nothing to a viewer; `EXPORT` does. Map common combinations to the words your application uses.
- **Keep the card out of the way.** Place it where the interface has no controls: bottom centre, or a corner of the second monitor. A card covering the very menu you are demonstrating defeats the purpose.
- **Match the size to the recording.** A card that is comfortable at 1440p becomes unreadable after the video is scaled down for a stream. Set the font size while looking at a downscaled preview.
- **Let it disappear.** A card that stays on screen after the key press adds clutter. A delay of 600–900 ms is long enough to read and short enough not to linger.

## Setting it up

1. Run the overlay, then right-click its tray icon and open **Settings**.
2. Drag the card where you want it and set the font size against your recording resolution.
3. Open the preset file from the tray menu and fill the display map, one line per shortcut:

```ini
[DisplayMap]
Ctrl + Z=UNDO
Ctrl + Shift + E=EXPORT
Ctrl + S=SAVE
```

4. Press the shortcuts you care about. Anything without a mapping falls back to the raw key names, so partial maps are fine.

## Limitations to know

An overlay shows what reaches the Windows keyboard hook. Keys consumed by a low-level driver or by an elevated application running as administrator may not appear unless the overlay also runs elevated. Some applications suppress keystrokes entirely; those stay invisible, which is usually what you want for passwords.

If you need the keys inside a recording you take on another machine, a standalone overlay travels with its settings folder: copy `%APPDATA%\Ezy Key Cast` and it is set up the same way.
