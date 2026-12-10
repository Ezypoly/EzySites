---
description: Back up and migrate Windows settings, presets and plug-ins for Blender, Maya, Unreal Engine and other creative apps, with restore preview and rollback.
---

# Ezy Graphics Settings Migrator — Back Up & Transfer Creative Software Settings

Ezy Graphics Settings Migrator, distributed as **Ezy CG Soft Migrator**, is a portable Windows tool for moving creative software settings to a new PC or application version. It discovers supported settings on the current machine and lets you choose which sets to save or restore.

## Why use it instead of manually copying folders?

Creative applications store user data in different places. The migrator presents discovered profiles, preferences, presets, scripts and plug-ins as separate sets. You can review proposed destinations and see what will be copied or replaced before restoring. The saved copy includes a manifest and SHA-256 checksums, and restore creates a rollback package for affected data.

## Features

- **Discover installed creative apps and settings.** Scan known Windows locations and choose the profiles, presets, scripts or plug-ins you want to move instead of copying a whole user directory.
- **Save a portable backup.** Store the selected data in a folder with a manifest and checksums. Refresh individual settings sets in the **Update snapshot** tab as your setup changes.
- **Map settings to another installation.** Review the proposed destination per settings set and edit the path when the detected version is different from the one you want.
- **Preview and verify before restore.** See which files will be copied or replaced. Payload files are checked against the saved SHA-256 values.
- **Recover after a restore.** Rollback uses the recovery package created before changes are written. Files changed since the restore can be skipped rather than overwritten or removed.

## Typical workflows

- **Move to a new workstation.** Save selected settings sets, copy the saved folder to the destination PC, and restore to the detected applications.
- **Upgrade Blender, Maya or another creative app.** Launch the new version once, close it, then review the proposed settings destination and restore only the categories you need.
- **Keep a reusable backup.** Use **Update snapshot** to refresh selected sets in an existing backup.

The scanner covers dozens of Windows creative applications, including Blender, Maya, 3ds Max, Houdini, Adobe apps, Unreal Engine and Unity. Available categories depend on what the scanner finds. The tool copies settings files and supported registry data. Application versions can still be incompatible with particular plug-ins or preferences.

## Get started

1. Close the affected applications and keep an independent copy of important data. The migrator is experimental.
2. Choose **Save**, scan the PC and select the settings sets you want.
3. On the destination PC, choose **Open / restore** and either drop the snapshot folder onto the window or select it with **Open snapshot…**. Selecting the save library is enough: the newest snapshot inside it is resolved automatically.
4. Review destination paths and run **Preview restore** before restoring. Keep the rollback package until you have verified the result.

Ezy CG Soft Migrator is a free download from [GitHub Releases](https://github.com/Ezypoly/Ezy-Releases/releases/download/ezycgsoftmigrator-v1.8.1/EzyCGMigrator-win-x64.zip). Every build, including older versions, stays in the [Ezy Releases repository](https://github.com/Ezypoly/Ezy-Releases/releases).

## Does restoring replace my entire settings folder?

Restore merges the saved files into the destination. Unrelated files are preserved. Existing files and registry values that will be overwritten are captured for rollback.

## Can I move settings to a newer app version?

Review the proposed destination and restore only the categories you need. The migrator copies data between installations. It cannot convert preference formats or make an older native plug-in compatible with a newer host. Keep the source backup and verify the destination application before removing the recovery files.

## Removing the app

Ezy CG Soft Migrator is portable. To remove it:

1. Delete `EzyCGSoftMigrator.exe`.
2. Delete `%LOCALAPPDATA%\EzyCGSoftMigrator` to clear the remembered paths, appearance and selection memory.
3. Saved copies, rollback packages and anything restored into your applications are ordinary files and folders. The migrator does not delete them for you: remove them yourself once you no longer need them. Rollback packages are created in `Documents\EzyCGSoftMigrator Rollbacks`.
