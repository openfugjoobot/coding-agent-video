#!/usr/bin/env python3
"""Audit: every beat and every reveal vs. the sentence spoken at that moment."""
import json, pathlib, re, sys
from timing import sent_times, load_sentences

ROOT = pathlib.Path(__file__).resolve().parent.parent
META = {m["id"]: m for m in json.loads((ROOT / "tools" / "chapters.json").read_text())}
AUDIO = {"ch01": 35.65, "ch02": 162.735, "ch03": 188.654, "ch04": 178.754,
         "ch05": 173.24, "ch06": 109.194, "ch07": 33.45}
def sentence_at(sents, t):
    best = sents[0]
    for s in sents:
        if s["start"] <= t + 0.05:
            best = s
    return best["text"]

def main(only=None):
    for cid, m in META.items():
        num = cid[2:]
        if only and num not in only:
            continue
        card = m["card"]
        sents = sent_times(num, AUDIO[cid], card if num != "01" else 0.0)
        html = (ROOT / "compositions" / f"{cid}.html").read_text()
        beats = []
        for tag in re.findall(r'<div[^>]*data-start="[\d.]+"[^>]*>', html):
            mstart = re.search(r'data-start="([\d.]+)"', tag)
            mid = re.search(r'id="(b\d+|c01-[a-z]+)"', tag)
            if mstart and mid:
                beats.append((mid.group(1), float(mstart.group(1))))
        tl = re.findall(r'^\s*tl\.\w+\("#([^"]+)"[^;]*?,\s*([\d.]+)\);', html, re.M)
        print(f"\n=== {cid}  start={m['start']:.2f}  dur={m['duration']:.2f}")
        for i, s in sorted(beats, key=lambda x: x[1]):
            print(f"  beat  {s:7.2f}  {i:10s} | {sentence_at(sents, s)[:78]}")
        print("  --- reveals ---")
        for sel, st in tl:
            st = float(st)
            print(f"  reveal {st:7.2f}  {sel:22s} | {sentence_at(sents, st)[:70]}")

if __name__ == "__main__":
    main(sys.argv[1:] or None)
