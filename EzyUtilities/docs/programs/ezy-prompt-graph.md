---
description: Visual workspace for generative AI projects: node-based prompt design, image and video reference boards, shot planning, sequence review and provider-backed generation.
---

# Ezy Prompt Graph — Visual Workspace for Generative AI

Ezy Prompt Graph is a **node-based creative workspace for generative AI**, bringing visual research, modular prompt construction, media organization, shot planning and optional AI generation into one connected canvas. Use it as a visual notebook, a reference board, a prompt builder or a workspace for developing an entire image or video project.

Unlike a conventional prompt editor, the graph lets you keep the materials that inform a creative decision beside the instructions and generated results. You can organize ideas before choosing a generation provider, then reuse the same graph as the project develops.

## Visual research and reference boards

Use Image, Video and Board nodes to collect and arrange visual references alongside notes and prompt components. Group related material with frames, and use alignment, distribution, snapping and guides to keep larger canvases readable. This makes the workspace useful for moodboards, visual development, concept exploration and comparing media without requiring a generation request.

## Modular prompt construction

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
- **Graph documents.** Use **Save**, **Save As** and **Open** to work with graph files. Projects live in separate tabs with a pinned Notes tab, and a **Files** button opens the storage folder of the current project.
- **Optional generation workflow.** Generation nodes and the Jobs panel let you work with provider-backed jobs. OpenRouter credentials are stored in application settings outside graph JSON.

## AI generation and shot review

Generation nodes and the Jobs panel support optional provider-backed workflows. You can also copy assembled prompts into external tools without using integrated generation. For video projects, connect clips to a Video Combine node to play them in sequence and review how shots work together. Shared prompt blocks help maintain consistent descriptions across shots, but do not guarantee consistency in the generated output.

## Project organization

Save and reopen graph documents as your ideas evolve. Independent project tabs, a pinned Notes tab and the Files button help organize separate creative projects and access their storage. Linked portals let you reuse information across distant parts of a canvas without duplicating the source.

## Build a reusable prompt for several shots

1. Create **Text** nodes for the subject, visual style and continuity instructions.
2. Add a separate **Text** node for the action and camera direction of each shot.
3. Connect the shared blocks and the shot-specific block to that shot's **Combine** node.
4. Add a **Board**, **Image** or **Video** node for references. Use **Preview Text** to review the assembled wording and **Copy Text** to use it in your generator.

## Example: from visual research to a shot sequence

1. Collect reference images and clips on a board and add notes about the intended visual direction.
2. Create shared text nodes describing the subject, environment and style.
3. Build shot-specific branches for framing, action and camera direction.
4. Review assembled prompts and generate through a configured provider or copy the text into an external generator.
5. Bring resulting clips into the workspace and connect them to Video Combine for sequence review.

## Who is it for?

AI filmmakers, cinematic artists, concept artists, art directors and visual researchers can use the same workspace for reference gathering, creative planning, prompt iteration and media review. It is also useful for anyone who needs a flexible visual notebook for a project involving text, images and video.

## License and activation

Ezy Prompt Graph is a paid application with an offline license key. Editing graphs, saving, importing and the Notes tab work without a license, so you can evaluate the workspace first. **Generation** and video export require activation.

Paste the key into **License** in the toolbar and press **Activate**. Activation needs no network connection — the key is verified locally — and it is stored with the application settings, never inside graph files.

## Get started

Ezy Prompt Graph is a Windows desktop application built on Tauri and the system WebView2, so it runs as a native window without a Python server.

1. Start **Ezy Prompt Graph** from the Start menu after installing it, or run the executable from the portable folder.
2. The first launch opens a project with a pinned **Notes** tab. Keep one tab per project; **Files** in the toolbar opens the storage folder of the current project.
3. Build the workspace from **Text**, **Combine**, **Image**, **Video**, **Board** and **Generation** nodes and connect them.
4. To generate images or video, activate a license with **License** in the toolbar and paste an OpenRouter **API key** into the Generation node.

Projects, generated jobs and media are stored in the application data folder, not next to the executable.

## Frequently asked questions

### Do I need an API key to build prompts?

You can edit a graph and copy its assembled text without sending a generation request. Set up provider access separately if you use a generation feature that requires it.

### Can I try Ezy Prompt Graph before buying?

Yes. Editing, saving and importing work without a license. Generation and video export unlock after you activate a key in the **License** dialog.

### Can one prompt block feed several versions?

Yes. Connect the same source to multiple Combine nodes, or use a portal to share the source across distant parts of the canvas.

### Will local videos travel with the graph file?

Dragged media can reference the original absolute path. Keep the source media available when moving a graph to another computer. Generated job files and clipboard-only videos have separate per-project storage.

## Removing the app

The app keeps your work outside the installation, so removing it does not delete your projects unless you ask it to.

1. If it was installed from an installer, remove it through Windows **Settings → Apps**; a portable copy is enough to delete as a folder.
2. Open the **License** dialog and press **Remove** if you want the stored key cleared. Nothing has to be released online — licenses are verified locally.
3. Delete the application data folder `%APPDATA%\com.ezypo.ezypromptgraph`. It holds your projects, the generated jobs and media, the settings file with the OpenRouter API key and the license.

That data folder **is** your project storage: keep it if you plan to return, and delete it only when the graphs and media are no longer needed.

## Related tools

- [Ezy Lighting Sandbox](ezy-lighting-sandbox.md)
- [Ezy Voice Dictation](../utilities/ezy-voice-dictation.md)
