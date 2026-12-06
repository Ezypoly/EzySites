---
description: Local voice typing for Windows with hotkey dictation, audio and video transcription, and offline speech translation after model setup.
---

# Ezy Voice Dictation — Offline Voice Typing & Transcription for Windows

Ezy Voice Dictation is a portable Windows speech-to-text tool for **writing by voice** and transcribing audio or video files. It runs recognition locally once the required models are downloaded. Use it to draft notes, dictate into a text editor, or turn recordings into searchable text.

## Why use it?

| Use case | How it helps |
| --- | --- |
| Voice typing in Windows apps | Start dictation with a global hold or toggle hotkey and paste confirmed text as you speak. |
| Transcribing audio and video | Process files in batches and save timestamped UTF-8 text. |
| Dictating into English | Use a compatible multilingual Whisper model to translate spoken audio into English. |
| Translating selected text | Use a separate hotkey with an installed Argos translation model to replace selected text in place. |

Live dictation produces plain text without subtitle markers. File transcription keeps timestamps for finding passages in the recording. Faster-Whisper uses overlapping chunks for near-live updates, so model size and hardware affect responsiveness. Gemma 3n microphone recognition runs after you stop recording.

## Features

- **Global dictation shortcuts.** Set separate hold-to-talk and toggle shortcuts for regular and translated dictation. Use the tray to keep dictation available while working in another app.
- **Near-live speech to text.** Faster-Whisper confirms chunks as you speak. Optional silence detection can stop dictation after a pause of your chosen length.
- **Transcript panel.** Recognized text stays in the **Live transcript** panel, with **Copy last transcript** and **Clear transcript**, so a dictated passage remains available when insertion into another window is interrupted.
- **One instance at a time.** Launching the app again brings the running window forward instead of starting a second copy that would compete for the microphone.
- **Audio and video batch transcription.** Choose spoken and output languages separately and save timestamped UTF-8 text. Files on mounted cloud or network drives can be used when Windows can access them.
- **Speech and text translation.** Compatible Whisper models translate speech into English. Optional Gemma 3n models can translate directly into a selected output language. The selected-text shortcut uses a separate local Argos model.
- **Model management.** Download recognition models, choose the active model and update installed models from the app. Use the smaller models when responsiveness matters and test larger models against your own recordings.

## Dictate a draft or transcribe a recording

For a note or email, place the caret in the target field and use a dictation hotkey. Review recognized text before sending it. For an interview or lecture, open **Files**, select the recording and choose the spoken and output languages. The timestamps in the resulting text help you jump back to a passage in the original recording.

## Get started

1. Open **EzyVoiceDictation.exe** from its portable folder.
2. In **Models & Runtime**, download and select a recognition model.
3. Open **Live Dictation** and configure your hold or toggle hotkeys. Use **Files** for batch transcription.

Internet access is needed to download and update models. Faster-Whisper can use compatible NVIDIA CUDA libraries or fall back to CPU. Keep the portable folder together when moving it between computers and include physical model files if you want to run without downloading them again.

## Frequently asked questions

### Can I dictate without sending audio to a cloud service?

Yes. Faster-Whisper and the optional Gemma 3n engines run locally after setup.

### Can I transcribe a video to a text file instead of subtitles?

Yes. The file workflow saves timestamped UTF-8 text. Live dictation outputs clean text without timestamps.

### Can every Whisper model translate speech?

No. Whisper speech translation targets English and needs a compatible multilingual model such as medium or large-v3. Turbo models are for transcription.

## Removing the app

Ezy Voice Dictation runs from a portable folder and installs nothing system-wide. To remove it:

1. Exit it from the tray menu and turn off **Start EzyVoice Dictation with Windows** so the autostart entry is cleared.
2. Delete the application folder. It also contains the downloaded models and the `data` folder with your settings, so keep a copy first if you intend to move the tool to another computer.

## Related tools

- [Ezy Key Cast](ezy-key-cast.md)
- [Ezy Prompt Graph](../programs/ezy-prompt-graph.md)
