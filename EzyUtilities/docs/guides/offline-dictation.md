---
description: How to dictate text offline on Windows 11, what the built-in voice typing sends to Microsoft, and how local speech recognition works.
---

# How to dictate text offline on Windows

Typing by voice on Windows works out of the box: `Win+H` opens voice typing in most text fields. The catch is where the audio goes.

## What the built-in voice typing does

Windows voice typing streams audio to Microsoft's speech service and returns text. It needs a network connection, it improves with an online model, and the audio leaves the machine. For dictating a shopping list that is fine. For client calls, medical notes, unpublished drafts or anything covered by an NDA, it is a policy question rather than a technical one.

Some language packs add on-device recognition, but which languages get it, and how accurate it is, depends on the Windows build and the installed packs. It is not something you can rely on being available for a specific language.

## What "offline" actually means

Offline dictation means the acoustic model runs on your own processor. Nothing is uploaded; the recogniser, the language model and the text stay on the machine. The usual engines for this are Whisper-family models, which run on the CPU and, if you have an NVIDIA card, considerably faster on the GPU.

The trade-off is size. A model good enough for everyday dictation is hundreds of megabytes and is loaded into memory while running. That is the price of not sending your voice anywhere.

## Choosing a tool

Three questions separate the options:

1. **Where does the audio go?** If the answer is "a server", it is not offline, whatever the marketing says.
2. **Does it ship the model, or download it?** A bundled model makes installers huge; a download keeps the installer small but needs one online step.
3. **Does it type into other applications?** Dictation is only useful if the text lands where you are working, not in a separate window you copy from.

[Ezy Voice Dictation](https://ezypoly.gumroad.com/l/nuoie) is built around local models: the download ships without them and fetches the one you pick on first run, then works without a network. It types into the active application, and it can also transcribe audio and video files.

## Setting it up

1. Install and start the app.
2. Pick a model in its settings. A small model is enough for clear speech in a quiet room; a larger one handles accents and noisy input better at the cost of speed.
3. Assign the dictation hotkey. A combination you can press with one hand matters more than a memorable one.
4. Dictate into any text field: the app sends the recognised text to the window that has focus.

If you have an NVIDIA GPU, the GPU runtime makes recognition noticeably faster. It is a separate download and is not required.

## Where dictation still fails

- **Punctuation and formatting.** Most engines accept spoken commands for punctuation to some degree; the syntax differs, and it is worth learning the few commands you use daily.
- **Names and jargon.** Product names, surnames and technical terms are the weak spot of every recogniser. A personal dictionary, where the tool has one, fixes the repeat offenders.
- **Multiple speakers.** Interview recordings with overlapping voices need diarisation, which is a different feature from dictation.
- **Very long sessions.** Recognition is cheap; review is not. Proofreading an hour of dictated text takes real time, and it is often faster to dictate in short bursts and fix as you go.
