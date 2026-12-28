---
description: >-
  Browse image folders on Windows, label each image with a tag and sort tagged
  files into folders, with XMP metadata, undo and a portable EXE.
---

# Ezy Image Sorter — Tag and Sort Image Folders on Windows

Ezy Image Sorter is a portable Windows image viewer and tag-based sorter. Open a folder, step through its images, assign one tag to each image and sort the tagged files into folders named after their tags. The app reads tag values from JPEG/PNG headers without loading pixel data, and scans files in parallel. It keeps the task in one compact window: the picture, a short list of tags and the actions you need for culling and organising a folder.

<figure><img src="../.gitbook/assets/ezy-image-sorter.png" alt="Ezy Image Sorter showing a photo, the tag list, and an unknown Family tag with a plus button"><figcaption>The viewer, tag list and sort controls. An image label that is not in the list yet gets a plus button to add it.</figcaption></figure>

## What is Ezy Image Sorter useful for?

| Use case | How it helps |
| --- | --- |
| Culling a photo shoot | Mark keepers and categories as you flip through the folder, then move the tagged files into folders. |
| Organising a design reference library | Assign tags such as People, Nature, Architecture or References and collect each group in one place. |
| Processing scans and renders | Rotate the current image in place, tag it and continue with the next file without opening another application. |
| Turning a tagged folder into subfolders | Sort the whole folder by its tags while untagged images stay where they are. |
| Correcting a missed tag | Add an existing image label to the tag list with one click when the metadata uses a name you have not configured yet. |

## Features

- **Compact image viewer.** Previous and next navigation, fit-to-window, mouse-wheel zoom and drag panning. The pointer stays a normal arrow while you pan.
- **One tag per image.** Assign a tag by clicking it or by pressing its number key; pressing the same tag again clears it. The active tag is highlighted in the list.
- **Tags from embedded metadata.** JPEG and PNG images use the standard XMP `xmp:Label` field without re-encoding the pixels. An existing label from Lightroom or another application is read as the image tag. ExifTool is used when available for extended XMP and other formats; otherwise a local `.ezy-image-sorter.json` index beside the images keeps the labels.
- **Unknown labels are easy to adopt.** When an image carries a label that is not in the tag list, the sidebar shows **Tag not in list: Name** with a **+** button. Press **+** to add that tag to the list with the next free number shortcut; the image label itself is left as it was.
- **Tags with shortcuts and ordering.** Drag tags to reorder them. Right-click a tag to rename it, remove it from the list or change its shortcut. Tag number keys stay visible in front of the tag name, without brackets; toolbar action shortcuts appear as tooltips when you hover the button.
- **Sort into folders.** The app reads tags from JPEG/PNG headers without decoding pixel data, scans files in parallel, and moves tagged images in background threads, so the window stays responsive. Folders named after tags are created in the current folder when missing; an existing tag folder is reused. It shows how many files will move before moving them. Files are moved, not copied. Untagged images stay in the original folder; name collisions receive `_1`, `_2` suffixes.
- **Undo.** Undo restores the last sort or deletion, including after restarting the app. Deleted images are moved to a `.ezy-image-sorter-trash` subfolder rather than the Recycle Bin, so Undo can bring them back.
- **Rotation and cleanup.** Rotate the current JPEG, PNG, BMP or WebP image in place. JPEG is re-encoded at quality 95; other formats are rotated losslessly where supported.
- **Remembers the last folder.** On the next launch it reopens the folder you used last, and the Open folder dialog starts from that path.
- **Portable EXE.** The release archive includes Python and Qt, so no separate installation is needed.

## Tags and metadata

Each image has at most one tag. Applying a new tag replaces the previous one. For JPEG and PNG the tag is written to the standard XMP `xmp:Label` field; the image pixels are not re-encoded for a tag change, and the rest of the XMP packet is preserved at XML level. The formatting of the original packet may change.

For extended XMP and other formats, install ExifTool or place `exiftool.exe` next to the application or on `PATH`. Without ExifTool, a local index keeps the tags for those files. The local tags are not embedded metadata: if you move files outside the app, keep the index file with the folder.

The local index is also used when the embedded metadata cannot be written. The status below the tag list shows whether the current tag comes from embedded XMP or the local index.

## Sorting, undo and the recovery folder

**Sort into folders** reads tags in the background, then shows the number of files and the folder names before moving anything. Tag folders are created in the current folder if they do not exist; existing folders with the same tag name are reused. The move itself also runs in the background. Only tagged images move; untagged files stay where they are. If a destination file with the same name exists, the moved file gets a numbered suffix.

**Delete** moves the current image into `.ezy-image-sorter-trash` inside its folder without asking and opens the next image. The move runs in a background thread, so the window stays responsive on slow network folders while it finishes. The file is not re-encoded. **Ctrl+Z** restores the last deletion or sort in reverse order, and the history is kept on disk for that folder. Empty folders created by sorting remain after undo.

## Default keyboard shortcuts

Action shortcuts appear in tooltips when you hover the toolbar button; tag number keys stay visible in front of the tag name, without brackets. Right-click a toolbar button or tag to assign a different key, combination or mouse-wheel gesture.

| Action | Default shortcut |
| --- | --- |
| Open folder | `Ctrl+O` |
| Previous / next image | `Left` / `Right` |
| Rotate left / right | `Q` / `E` |
| Fit image | `F` |
| Delete current image | `Del` |
| Add a tag | `Ctrl+T` |
| Sort into folders | `Ctrl+Shift+S` |
| Undo | `Ctrl+Z` |
| Assign a tag | `1`–`9` for the listed tags |

## Download Ezy Image Sorter

Ezy Image Sorter 0.6.8 is a free download from [GitHub Releases](https://github.com/Ezypoly/Ezy-Releases/releases/download/ezyimagesorter-v0.6.8/EzyImageSorter-v0.6.8-win-x64.zip).

## Get started

1. Download the archive, unpack it to a writable folder and run **EzyImageSorter.exe**. Windows 10/11 x64 is required; the build already contains Python, PySide6 and Pillow.
2. Click **Open folder** or press `Ctrl+O`, then choose a folder. Subfolders are not scanned; the image list is sorted by name with natural number ordering.
3. Click a tag or press its number key to label the current image. To create a new tag, press `Ctrl+T` or use **+ Add**.
4. Use **Sort into folders** to move tagged images into folders named after their tags. Use **Undo** if a move was not what you wanted.

For the first run, work on a copy of a small folder: metadata and rotation changes are saved immediately, while undo covers only file moves such as sorting and deletion.

## Frequently asked questions

### Can I keep the labels without writing metadata to the images?

Yes. When ExifTool is unavailable for a format, or embedded writing fails, Ezy Image Sorter uses `.ezy-image-sorter.json` beside the images.

### Can I undo a sort after closing the app?

Yes. Sort, delete and restoration history is stored in the folder and is available after restarting the app.

### Does it process subfolders?

No. It lists images directly in the chosen folder; subfolders are ignored. Sorting creates tag-named subfolders in that folder.

### Does it need Python installed?

No. The portable release is a self-contained folder with `EzyImageSorter.exe` and its `_internal` runtime. Python is needed only to run the source code or rebuild the EXE.

## Removing the app

Ezy Image Sorter requires no installer and writes no uninstall entries. Close it, delete its folder, and remove any `.ezy-image-sorter.json` index or `.ezy-image-sorter-trash` folder you no longer need from the image folders you sorted. Settings are stored in the application configuration folder under `EzyTools\EzyImageSorter`.
