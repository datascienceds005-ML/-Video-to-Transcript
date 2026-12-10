---
title: Video to Transcript
emoji: 🎬
colorFrom: indigo
colorTo: purple
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
license: mit
short_description: Transcribe any-language audio from a 1–2 min video into text.
---

# 🎬 Video to Transcript

A minimal, single-purpose web app that turns a **short video (1–2 minutes)** into a clean **text transcript** — in **any language**, with automatic language detection.

Upload a video → get the transcript in a large, readable **Transcript Box**.

Built to run smoothly on a **Hugging Face Free CPU Space (~16 GB RAM)** by reusing proven open-source patterns (`faster-whisper` + `Gradio` + `ffmpeg`).

---

## ✨ What It Does

- 🎥 Accepts a **video file (1–2 minutes)** — e.g. `MP4`, `MOV`, `MKV`.
- 🌍 Transcribes speech in **any language** via **automatic language detection** (no manual selection needed).
- 📝 Displays the result in a large **Transcript Box** on the same page.
- ⚡ Runs on **CPU only**, with quantized inference for efficiency.
- 🧹 Cleans up temporary files after each request.

---

## 🚫 Out of Scope (For Now)

This tool is intentionally minimal. The following are **not** included:

- Longer videos or live/streaming input
- Subtitle export (SRT/VTT)
- Timestamps or speaker diarization
- User accounts, history, or persistent storage
- Editing or correcting the transcript inside the app
- OCR of on-screen text in the video

---

## 🧠 How It Works (High-Level)

```
[User uploads video]
        │
        ▼
[System validates file type and duration (≤ 2 min)]
        │
        ▼
[ffmpeg extracts audio → 16 kHz mono WAV]
        │
        ▼
[faster-whisper transcribes audio (auto language detection, CPU int8)]
        │
        ▼
[Transcript shown in the Transcript Box]
        │
        ▼
[Temporary files cleaned up]
```

- **UI layer:** [Gradio](https://www.gradio.app/)
- **Transcription engine:** [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (CPU + `int8`)
- **Audio extraction:** `ffmpeg`
- **Hosting:** Hugging Face Spaces (Free CPU)

---

## 🛠️ Tech Stack

| Layer             | Choice                              |
| ----------------- | ----------------------------------- |
| UI                | Gradio                              |
| Speech-to-Text    | faster-whisper (Whisper models)     |
| Audio Processing  | ffmpeg                              |
| Runtime           | Python 3.10+                        |
| Hosting           | HF Spaces – Free CPU (~16 GB RAM)   |

---

## 📁 Project Files

| File               | Purpose                                              |
| ------------------ | ---------------------------------------------------- |
| `README.md`        | This file — description, setup, and usage            |
| `app.py`           | Gradio UI + transcription logic                      |
| `requirements.txt` | Python dependencies                                  |
| `packages.txt`     | System packages (e.g. `ffmpeg`) for the Space       |

---

## 🚀 Deploy on Hugging Face Spaces

### Option A — Duplicate an existing Space (recommended starting point)

1. Open a minimal `faster-whisper` + Gradio Space on Hugging Face (used as a reference pattern).
2. Click **“Duplicate this Space”** to create your own copy.
3. Replace its files with the ones from this project (see file list above).
4. Commit → the Space rebuilds automatically.

### Option B — Create a New Space

1. Go to [huggingface.co/new-space](https://huggingface.co/new-space).
2. Choose:
   - **SDK:** Gradio
   - **Hardware:** CPU basic (free, ~16 GB RAM)
   - **Visibility:** Public or Private
3. Upload the project files (see above).
4. The Space installs dependencies and starts automatically.

---

## 📖 Usage

1. Open the Space URL.
2. Upload a video (**1–2 minutes**, e.g. `MP4`, `MOV`, `MKV`).
3. Click **Transcribe**.
4. Wait a few seconds — the transcript appears in the **Transcript Box**.
5. Copy the text if needed.

> ⏱️ Processing time depends on video length and CPU load, but for 1–2 minute clips it typically completes within a few seconds to under a minute.

---

## ⚠️ Practical Limits

- **File size:** Limited by Gradio/HF Space defaults (typically ~50 MB is safe for short videos). Very high-resolution videos may exceed this.
- **Video length:** Designed for **1–2 minutes**; longer videos are rejected by the app.
- **Accuracy:** Language auto-detection works well on normal speech, but may struggle on very noisy or very short audio.
- **CPU speed:** CPU-only inference is slower than GPU; expect modest wait times.
- **No persistence:** Uploaded files and outputs are **not stored** after processing.

---

## 📜 License

MIT — feel free to fork, reuse, and adapt.

---

## 🙏 Credits

This project reuses patterns and ideas from the open-source community:

- [openai/whisper](https://github.com/openai/whisper) — original Whisper models
- [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) — fast CPU inference
- [Gradio](https://github.com/gradio-app/gradio) — UI framework
- Hugging Face Spaces — hosting

---

## 🇮🇳 हिंदी सारांश (Quick Summary in Hindi)

यह एक सरल वेब टूल है जो **1–2 मिनट के वीडियो** से **किसी भी भाषा** का ऑडियो निकालकर उसका **टेक्स्ट ट्रांसक्रिप्ट** एक बड़े **Transcript Box** में दिखाता है।

- भाषा स्वतः पहचानी जाती है (auto-detect)।
- CPU-only Hugging Face Free Space (~16 GB RAM) पर चलता है।
- `faster-whisper` + `Gradio` + `ffmpeg` के मौजूदा open-source patterns पर आधारित।
