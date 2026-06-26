#!/usr/bin/env python3
"""
TASK 4 — The Multimodal Content Engine
=====================================
Turns one long video into 5 short-form "Reels" with summaries, viral headlines,
captions, and AI-suggested B-roll.

PIPELINE:
  video/audio --> (Whisper) transcript with timestamps
              --> (LLM) pick 5 most viral segments
              --> (LLM) summary + headline + caption + B-roll for each
              --> reels.json + reels.md

RUN THIS ON YOUR PC. See README.md in this folder for setup.
"""

import os
import json
import argparse

# pip install openai-whisper openai   (see requirements.txt)
import whisper
from openai import OpenAI


def transcribe(video_path: str, model_size: str = "base") -> dict:
    """Step 1: Speech-to-text with timestamps using Whisper."""
    print(f"[1/3] Transcribing {video_path} with Whisper ({model_size})...")
    model = whisper.load_model(model_size)
    result = model.transcribe(video_path, verbose=False)
    # result['segments'] -> list of {start, end, text}
    return result


def format_transcript(result: dict) -> str:
    """Make a timestamped transcript string the LLM can reason over."""
    lines = []
    for seg in result["segments"]:
        start = int(seg["start"])
        m, s = divmod(start, 60)
        lines.append(f"[{m:02d}:{s:02d}] {seg['text'].strip()}")
    return "\n".join(lines)


def find_viral_reels(transcript: str, client: OpenAI, n: int = 5) -> list:
    """Step 2 & 3: Ask the LLM to pick viral segments and produce assets."""
    print(f"[2/3] Identifying the {n} most viral segments...")
    system = (
        "You are a viral short-form video editor. You receive a timestamped "
        "transcript and select the most engaging segments for Reels/Shorts."
    )
    user = f"""From the transcript below, choose the {n} MOST viral-worthy segments
(strong hook, emotion, insight, or surprise). For EACH, return:
- "start" and "end" timestamps (mm:ss) from the transcript
- "why_viral": one sentence on why it will perform
- "summary": 1-2 sentence summary of the segment
- "headline": a punchy viral title (<=8 words)
- "caption": a social caption with 3-5 relevant hashtags
- "broll": 2-3 AI-suggested B-roll shot descriptions to overlay

Return ONLY valid JSON: a list of {n} objects with those exact keys. No prose.

TRANSCRIPT:
{transcript}
"""
    resp = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": system},
                  {"role": "user", "content": user}],
        temperature=0.7,
    )
    raw = resp.choices[0].message.content.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()
    return json.loads(raw)


def write_outputs(reels: list, out_dir: str = "."):
    """Step 3: Save creative assets as JSON and readable Markdown."""
    print("[3/3] Writing reels.json and reels.md...")
    with open(os.path.join(out_dir, "reels.json"), "w", encoding="utf-8") as f:
        json.dump(reels, f, indent=2, ensure_ascii=False)

    md = ["# Generated Reels\n"]
    for i, r in enumerate(reels, 1):
        md += [
            f"## Reel {i}: {r.get('headline','')}",
            f"- **Timestamp:** {r.get('start','?')} → {r.get('end','?')}",
            f"- **Why it's viral:** {r.get('why_viral','')}",
            f"- **Summary:** {r.get('summary','')}",
            f"- **Caption:** {r.get('caption','')}",
            f"- **B-roll:** {', '.join(r.get('broll', []))}",
            "",
        ]
    with open(os.path.join(out_dir, "reels.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print("Done. See reels.md")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", help="Path to your video/audio file (mp4, mp3, wav...)")
    ap.add_argument("--n", type=int, default=5, help="Number of reels")
    ap.add_argument("--model", default="base", help="Whisper size: tiny/base/small/medium")
    args = ap.parse_args()

    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])  # set this on your PC

    result = transcribe(args.video, args.model)
    transcript = format_transcript(result)
    with open("transcript.txt", "w", encoding="utf-8") as f:
        f.write(transcript)

    reels = find_viral_reels(transcript, client, args.n)
    write_outputs(reels)


if __name__ == "__main__":
    main()
