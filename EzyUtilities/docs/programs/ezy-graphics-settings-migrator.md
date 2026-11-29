---
description: Back up and migrate Windows settings, presets and plug-ins for Blender, Maya, Unreal Engine and other creative apps, with restore preview and rollback.
---

# EzyGraphicsSettingsMigrator

Ezy Graphics Settings Migrator, distributed as **Ezy CG Soft Migrator**, is a portable Windows tool for moving creative software settings to a new PC or application version. It discovers supported settings on the current machine and lets you choose which sets to save or restore.

## Why use it instead of manually copying folders?

Creative applications store user data in different places. The migrator presents discovered profiles, preferences, presets, scripts and plug-ins as separate sets. You can review proposed destinations and see what will be copied or replaced before restoring. The saved copy includes a manifest and SHA-256 checksums, and restore creates a rollback package for affected data.

## Typical workflows

- **Move to a new workstation.** Save selected settings sets, copy the saved folder to the destination PC, and restore to the detected applications.
- **Upgrade Blender, Maya or another creative app.** Launch the new version once, close it, then review the proposed settings destination and restore only the categories you need.
- **Keep a reusable backup.** Use **Update saved copy** to refresh selected sets in an existing backup.

The scanner covers dozens of Windows creative applications, including Blender, Maya, 3ds Max, Houdini, Adobe apps, Unreal Engine and Unity. Available categories depend on what the scanner finds. The tool copies settings files and supported registry data. Application versions can still be incompatible with particular plug-ins or preferences.

## Get started

1. Close the affected applications and keep an independent copy of important data. The migrator is experimental.
2. Choose **Save**, scan the PC and select the settings sets you want.
3. On the destination PC, choose **Open / restore** and open the folder containing `manifest.json`.
4. Review destination paths and run **Preview** before restoring. Keep the rollback package until you have verified the result.

[Download Ezy CG Soft Migrator](https://github.com/Ezypoly/EzyCGSoftMigrator/releases/latest)

## Does restoring replace my entire settings folder?

Restore merges the saved files into the destination. Unrelated files are preserved. Existing files and registry values that will be overwritten are captured for rollback.
