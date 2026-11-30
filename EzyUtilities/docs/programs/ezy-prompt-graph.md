---
description: Visual AI prompt builder for reusable text blocks, prompt variations and reference boards, with a browser editor and Windows desktop edition.
---

# Ezy Prompt Graph — Node-Based AI Prompt Editor

Ezy Prompt Graph is a **node-based AI prompt editor**. Build a prompt from connected text blocks, reuse shared instructions across variations, and keep image and video references next to the text they inform. Use it to plan generative AI projects and copy the assembled prompt into the tool you generate with.

## Why build prompts as a graph?

A long prompt often mixes things that change at different rates. In an AI video project, the character and visual style may stay the same across several shots while the action, camera movement and framing change. Put each part in a separate text node and connect the parts to a **Combine** node for each shot. When a shared description changes, the connected prompts pick up the edit from the same source.

| Use case | How the graph helps |
| --- | --- |
| AI video shot planning | Keep character, look and continuity instructions shared across shot prompts. |
| Image prompt variations | Connect a stable subject description to different composition, lighting or style blocks. |
| Visual reference boards | Arrange images and video references alongside the relevant prompt blocks. |
| Prompt iteration | Preview and copy a combined prompt, then change one connected block to make another version. |
| Multiple creative projects | Keep independent graph documents in desktop project tabs with a pinned Notes tab. |

## Features

- **Text and Combine nodes.** Write prompt fragments once, connect them into a complete prompt, preview the result and copy it as plain text. Text and Combine nodes support trimming the output range.
- **Linked portals.** Route an input to multiple linked outputs and reuse the same source in different areas of a large graph.
- **Image, video and reference board nodes.** Keep visual references in the workspace with the prompts. A **Video Combine** node plays connected videos in sequence for review.
- **Canvas layout controls.** Group related nodes with frames, use alignment and distribution controls, and enable snapping or guides as you lay out the graph.
- **Graph documents.** Use **Save**, **Save As** and **Open** to work with graph files. The desktop edition keeps projects in separate tabs and provides a **Files** button for the current project's storage.
- **Optional generation workflow.** Generation nodes and the Jobs panel let you work with provider-backed jobs. OpenRouter credentials for the desktop edition are stored in application settings outside graph JSON.

## Build a reusable prompt for several shots

1. Create **Text** nodes for the subject, visual style and continuity instructions.
2. Add a separate **Text** node for the action and camera direction of each shot.
3. Connect the shared blocks and the shot-specific block to that shot's **Combine** node.
4. Add a **Board**, **Image** or **Video** node for references. Use **Preview Text** to review the assembled wording and **Copy Text** to use it in your generator.

## Open the editor

- **Browser edition:** open `Ezy_Prompt_Editor_2.0.html` in a modern browser.
- **Windows desktop edition:** use the supplied **Ezy Prompt Graph** shortcut or `Run_Ezy_Prompt_Graph.cmd`. The Tauri edition uses the system WebView2 and runs without a separate Python bridge.

## Frequently asked questions

### Do I need an API key to build prompts?

You can edit a graph and copy its assembled text without sending a generation request. Set up provider access separately if you use a generation feature that requires it.

### Can one prompt block feed several versions?

Yes. Connect the same source to multiple Combine nodes, or use a portal to share the source across distant parts of the canvas.

### Will local videos travel with the graph file?

Dragged media in the desktop edition can reference the original absolute path. Keep the source media available when moving a graph to another computer. Generated job files and clipboard-only videos have separate per-project storage.

## Related tools

- [Ezy Lighting Sandbox](ezy-lighting-sandbox.md)
- [Ezy Voice Dictation](../utilities/ezy-voice-dictation.md)
