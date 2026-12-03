#!/usr/bin/env python3
"""Generate chapter narration with OpenRouter TTS (Gemini 3.8 Flash TTS, voice Kore)."""
import json, os, re, sys, urllib.request, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "audio"
OUT.mkdir(parents=True, exist_ok=True)

MODEL = "google/gemini-3.8-flash-tts"
VOICE = "Kore"
INSTRUCTIONS = "Warm, klar und ruhig, wie ein guter Dozent. Deutsch mit natürlicher Betonung, deutliche Aussprache, gleichmäßiges Tempo."

def chapters():
    text = (ROOT / "script.md").read_text(encoding="utf-8")
    parts = re.split(r"(?m)^## ", text)[1:]
    for p in parts:
        lines = p.strip().splitlines()
        header = lines[0].strip()
        body = "\n".join(lines[1:]).strip()
        sentences = [s.strip() for s in re.split(r"\n+", body) if s.strip()]
        yield header, " ".join(sentences)

def synth(text: str) -> bytes:
    key = os.environ["OPENROUTER_API_KEY"]
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/audio/speech",
        data=json.dumps({
            "model": MODEL, "voice": VOICE, "input": text,
            "response_format": "wav", "instructions": INSTRUCTIONS,
        }).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()

def main():
    only = sys.argv[1:]  # optional chapter prefixes, e.g. 01 03
    for header, text in chapters():
        num = header.split("—")[0].strip()[:2]
        if only and num not in only:
            continue
        raw = OUT / "raw" / f"ch{num}.wav"
        dst = OUT / f"ch{num}.wav"
        raw.parent.mkdir(exist_ok=True)
        print(f"synthesize {raw.name}: {len(text)} chars …", flush=True)
        data = synth(text)
        raw.write_bytes(data)
        import subprocess
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error", "-i", str(raw),
            "-af", "atempo=0.96,loudnorm=I=-16:TP=-1.5:LRA=11",
            "-ar", "24000", "-ac", "1", str(dst),
        ], check=True)
        print(f"  → {dst} ({dst.stat().st_size//1024} KB)", flush=True)

if __name__ == "__main__":
    main()
