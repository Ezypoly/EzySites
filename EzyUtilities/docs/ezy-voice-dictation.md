---
description: Local voice typing for Windows with hotkey dictation, audio and video transcription, and offline speech translation after model setup.
---

# EzyVoiceDictation

Ezy Voice Dictation is a portable Windows speech-to-text tool for **writing by voice** and transcribing audio or video files. It runs recognition locally once the required models are downloaded. Use it to draft notes, dictate into a text editor, or turn recordings into searchable text.

## Why use it?

| Use case | How it helps |
| --- | --- |
| Voice typing in Windows apps | Start dictation with a global hold or toggle hotkey and paste confirmed text as you speak. |
| Transcribing audio and video | Process files in batches and save timestamped UTF-8 text. |
| Dictating into English | Use a compatible multilingual Whisper model to translate spoken audio into English. |
| Translating selected text | Use a separate hotkey with an installed Argos translation model to replace selected text in place. |

Live dictation produces plain text without subtitle markers. File transcription keeps timestamps for finding passages in the recording. Faster-Whisper uses overlapping chunks for near-live updates, so model size and hardware affect responsiveness. Gemma 3n microphone recognition runs after you stop recording.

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
