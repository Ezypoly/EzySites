---
description: >-
  Local voice typing for Windows with hotkey dictation, audio and video
  transcription, and offline speech translation after model setup.
---

# Ezy Voice Dictation

Ezy Voice Dictation is a portable Windows speech-to-text tool for **writing by voice** and transcribing audio or video files. It runs recognition locally once the required models are downloaded. Use it to draft notes, dictate into a text editor, or turn recordings into searchable text.



<figure><img src="../.gitbook/assets/Screenshot_2026-12-06_14-51-12-003 (1).png" alt=""><figcaption></figcaption></figure>

## Why use it?

| Use case                     | How it helps                                                                                       |
| ---------------------------- | -------------------------------------------------------------------------------------------------- |
| Voice typing in Windows apps | Start dictation with a global hold or toggle hotkey and paste confirmed text as you speak.         |
| Transcribing audio and video | Process files in batches and save timestamped UTF-8 text.                                          |
| Dictating into English       | Use a compatible multilingual Whisper model to translate spoken audio into English.                |
| Translating selected text    | Use a separate hotkey with an installed Argos translation model to replace selected text in place. |

Live dictation produces plain text without subtitle markers. File transcription keeps timestamps for finding passages in the recording. Faster-Whisper uses overlapping chunks for near-live updates, so model size and hardware affect responsiveness. Gemma 3n microphone recognition runs after you stop recording.

## Features

* **Global dictation shortcuts.** Set separate hold-to-talk and toggle shortcuts for regular and translated dictation. Use the tray to keep dictation available while working in another app.
* **Near-live speech to text.** Faster-Whisper confirms chunks as you speak. Optional silence detection can stop dictation after a pause of your chosen length.
* **Transcript panel.** Recognized text stays in the **Live transcript** panel, with **Copy last transcript** and **Clear transcript**, so a dictated passage remains available when insertion into another window is interrupted.
* **One instance at a time.** Launching the app again brings the running window forward instead of starting a second copy that would compete for the microphone.
* **Audio and video batch transcription.** Choose spoken and output languages separately and save timestamped UTF-8 text. Files on mounted cloud or network drives can be used when Windows can access them.
* **Speech and text translation.** Compatible Whisper models translate speech into English. Optional Gemma 3n models can translate directly into a selected output language. The selected-text shortcut uses a separate local Argos model.
* **Model management.** Download recognition models, choose the active model and update installed models from the app. Use the smaller models when responsiveness matters and test larger models against your own recordings.
* **Optional GPU acceleration.** The app ships with the CPU libraries; **Download CUDA support** adds the GPU ones on demand and **Device** offers them after a restart. On a machine without them the list stays at `auto` and `cpu`.

## Dictate a draft or transcribe a recording

For a note or email, place the caret in the target field and use a dictation hotkey. Review recognized text before sending it. For an interview or lecture, open **Files**, select the recording and choose the spoken and output languages. The timestamps in the resulting text help you jump back to a passage in the original recording.

## Get started

1. Open **EzyVoiceDictation.exe** from its portable folder.
2. In **Models & Runtime**, download and select a recognition model.
3. Open **Live Dictation** and configure your hold or toggle hotkeys. Use **Files** for batch transcription.

The download is about 300 MB and contains no speech models: they are fetched on first use, and internet access is needed only for downloads and updates. Keep the portable folder together when moving it between computers, and include the model folders if you want to run without downloading them again.

## Models and the GPU

Speech models are not shipped with the app. In **Models & Runtime**, pick one in **Available models** and press **Download selected model**; installed models leave that list, and **Update installed models** refreshes everything already installed. Each model remembers its own folder, so a portable copy can carry them along.

The build is also shipped without the NVIDIA CUDA libraries, because they add roughly two gigabytes and most computers cannot use them. If your machine has an NVIDIA card, press **Download CUDA support** in the same tab: the app fetches the matching PyTorch wheel from the official PyTorch index (about 1.9 GB), copies the GPU libraries next to the bundled ones and asks you to restart. The address is derived from the PyTorch version inside the app, so it always matches the build.

Without those libraries **Device** shows only `auto` and `cpu`, so the app never offers a runtime it cannot run. `auto` uses the GPU when it is present and falls back to CPU int8 otherwise.

## Why offline matters

Windows voice typing (**Win+H**) streams audio to Microsoft and needs a network connection. For a shopping list that is fine; for client calls, medical notes or unpublished drafts it is a policy question, not a technical one. Some language packs add on-device recognition, but which languages get it depends on the Windows build.

Offline dictation means the acoustic model runs on your own processor: nothing is uploaded, and the recogniser, the language model and the text stay on the machine. The price is size — a model good enough for everyday dictation is hundreds of megabytes and is loaded into memory while running.

Three questions separate the tools: where the audio goes, whether the model ships with the installer or is downloaded, and whether the text lands in the application you are working in rather than in a separate window.

Where dictation still fails: names and jargon (the weak spot of every recogniser), overlapping speakers (that is diarisation, a different feature), and long sessions (proofreading an hour of text takes real time, so short bursts work better).

## Download Ezy Voice Dictation

Ezy Voice Dictation is a free download from [GitHub Releases](https://github.com/Ezypoly/Ezy-Releases/releases/download/ezyvoice-v1.4.1/EzyVoice-v1.4.1-win-x64.zip). Every build, including older versions, stays in the [Ezy Releases repository](https://github.com/Ezypoly/Ezy-Releases/releases).

## Frequently asked questions

### Can I dictate without sending audio to a cloud service?

Yes. Faster-Whisper and the optional Gemma 3n engines run locally after setup.

### Can I transcribe a video to a text file instead of subtitles?

Yes. The file workflow saves timestamped UTF-8 text. Live dictation outputs clean text without timestamps.

### Can every Whisper model translate speech?

No. Whisper speech translation targets English and needs a compatible multilingual model such as medium or large-v3. Turbo models are for transcription.

### Does it work without an NVIDIA graphics card?

Yes. CPU recognition is the default and needs nothing extra; the CUDA support download only makes long recordings finish faster.

## Removing the app

Ezy Voice Dictation runs from a portable folder and installs nothing system-wide. To remove it:

1. Exit it from the tray menu and turn off **Start EzyVoice Dictation with Windows** so the autostart entry is cleared.
2. Delete the application folder. It also contains the downloaded models and the `data` folder with your settings, so keep a copy first if you intend to move the tool to another computer.
