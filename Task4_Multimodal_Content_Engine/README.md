# Task 4 — Multimodal Content Engine

Turns one long video into 5 short-form Reels with summaries, viral headlines,
captions, and B-roll suggestions.

## Setup (on your PC)
1. Install ffmpeg (Whisper needs it):
   - Windows: `winget install Gyan.FFmpeg`  (or download from ffmpeg.org)
   - Mac: `brew install ffmpeg`
   - Linux: `sudo apt install ffmpeg`
2. Install Python deps:
   ```
   pip install -r requirements.txt
   ```
3. Set your OpenAI API key:
   - Windows (PowerShell): `setx OPENAI_API_KEY "sk-..."`
   - Mac/Linux: `export OPENAI_API_KEY="sk-..."`

## Run
```
python pipeline.py myvideo.mp4 --n 5 --model base
```

## Outputs
- `transcript.txt` — full timestamped transcript (Whisper)
- `reels.json`     — structured data for the 5 reels
- `reels.md`       — readable reels with headlines, captions, B-roll

## Notes
- No paid API needed for transcription — Whisper runs locally (free).
- Only the "viral segment + caption" step uses the OpenAI API. You can swap in a
  free local LLM (e.g., Ollama + Llama 3) if you prefer zero cost — just point the
  client at your local endpoint.
- `example_output.md` shows what the result looks like.
