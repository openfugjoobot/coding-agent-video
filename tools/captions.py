#!/usr/bin/env python3
"""Generate the captions composition from whisper word timings."""
import json, pathlib, re
from timing import load_words

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "compositions" / "captions.html"

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def groups(words, chapter_offset, chapter_num):
    out, cur = [], []
    def flush():
        if not cur:
            return
        text = cur[0]["text"]
        for w in cur[1:]:
            if re.match(r"^[,.;:!?)]", w["text"]):
                text += w["text"]
            else:
                text += " " + w["text"]
        start = max(0.0, cur[0]["start"] - 0.05)
        end = cur[-1]["end"] + 0.40
        out.append({"text": text, "start": start + chapter_offset, "end": end + chapter_offset,
                    "chapter": chapter_num})
        cur.clear()

    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        pause = (nxt["start"] - w["end"]) if nxt else 99
        sentence_end = bool(re.search(r"[.!?]$", w["text"]))
        comma = bool(re.search(r"[,;:]$", w["text"])) and len(cur) >= 3
        if len(cur) >= 6 or sentence_end or comma or pause > 0.15:
            flush()
    flush()
    return out

def main():
    meta = {m["id"]: m for m in json.loads((ROOT / "tools" / "chapters.json").read_text())}
    all_groups = []
    for num in ["01", "02", "03", "04", "05", "06", "07"]:
        cid = f"ch{num}"
        if cid not in meta:
            continue
        path = ROOT / "assets" / "audio" / f"ch{num}.json"
        if not path.exists():
            print(f"skip {num}: no transcript")
            continue
        words = load_words(num)
        off = meta[cid]["start"] + meta[cid]["card"]
        all_groups += groups(words, off, num)

    # avoid overlaps
    for a, b in zip(all_groups, all_groups[1:]):
        if a["end"] > b["start"] - 0.02:
            a["end"] = max(a["start"] + 0.7, b["start"] - 0.02)

    parts, tl = [], []
    for i, g in enumerate(all_groups):
        gid = f"cap{i:03d}"
        d = max(0.7, g["end"] - g["start"])
        parts.append(
            f'  <div class="clip cap-wrap" id="{gid}" data-start="{g["start"]:.2f}" '
            f'data-duration="{d:.2f}" data-track-index="1">'
            f'<div class="cap" id="{gid}-t">{esc(g["text"])}</div></div>'
        )
        tl.append(
            f'tl.fromTo("#{gid}-t", {{opacity:0,y:10}}, {{opacity:1,y:0,duration:0.14,ease:"power2.out"}}, {g["start"]+0.02:.2f});'
        )
        tl.append(
            f'tl.to("#{gid}-t", {{opacity:0,duration:0.10,ease:"power2.in"}}, {g["end"]-0.12:.2f});'
        )
        tl.append(f'tl.set("#{gid}-t", {{visibility:"hidden"}}, {g["end"]:.2f});')

    total = max(m["start"] + m["duration"] for m in meta.values()) if meta else 10
    html = f"""<template>
<style>
  #root {{ position: absolute; inset: 0; }}
  .cap-wrap {{
    position: absolute; left: 0; right: 0; bottom: 72px;
    display: flex; justify-content: center; pointer-events: none;
  }}
  .cap {{
    font-family: "Nunito", sans-serif; font-weight: 700; font-size: 40px;
    line-height: 1.24; color: #0f2733; text-align: center; max-width: 1460px;
    padding: 0 36px; text-shadow: 0 1px 0 #fff, 0 0 10px rgba(255,255,255,.95), 0 2px 18px rgba(255,255,255,.9);
  }}
</style>
<div id="root" data-composition-id="captions" data-width="1920" data-height="1080">
{chr(10).join(parts)}
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
{chr(10).join("  " + x for x in tl)}
  window.__timelines["captions"] = tl;
</script>
</template>
"""
    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT} with {len(all_groups)} groups, total {total:.1f}s")

if __name__ == "__main__":
    main()
