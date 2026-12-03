#!/usr/bin/env python3
"""Align script sentences with whisper word timings -> per-sentence timings."""
import difflib, json, re, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

def norm(w: str) -> str:
    return re.sub(r"[^\wäöüß]", "", w.lower())

def load_sentences(num: str):
    text = (ROOT / "script.md").read_text(encoding="utf-8")
    part = re.split(r"(?m)^## ", text)[1:]
    sec = next(p for p in part if p.strip().startswith(num))
    body = "\n".join(sec.strip().splitlines()[1:])
    return [s.strip() for s in body.splitlines() if s.strip()]

def load_words(num: str):
    d = json.loads((ROOT / "assets" / "audio" / f"ch{num}.json").read_text())
    words = d["words"] if isinstance(d, dict) else d
    return [w for w in words if norm(w["text"])]

def align(num: str):
    sents = load_sentences(num)
    words = load_words(num)
    a = [norm(w) for w in sents for w in w.split()]
    b = [norm(w["text"]) for w in words]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    # map script word index -> transcript word index
    mapping = {}
    for i, j, size in sm.get_matching_blocks():
        for k in range(size):
            mapping[i + k] = j + k
    out, wi = [], 0
    for s in sents:
        n = len(s.split())
        js = [mapping[i] for i in range(wi, wi + n) if i in mapping]
        start = words[js[0]]["start"] if js else (out[-1]["end"] + 0.25 if out else 0.0)
        end = words[js[-1]]["end"] if js else start + 0.4 + 0.35 * n
        out.append({"text": s, "start": round(start, 2), "end": round(end, 2)})
        wi += n
    return out

if __name__ == "__main__":
    num = sys.argv[1] if len(sys.argv) > 1 else "01"
    for s in align(num):
        print(f'{s["start"]:7.2f} {s["end"]:7.2f}  {s["text"]}')


def estimate(num: str, dur: float):
    """Proportional sentence timing (fallback until the transcript exists)."""
    sents = load_sentences(num)
    total = sum(len(s) for s in sents)
    out, t = [], 0.0
    for s in sents:
        d = dur * len(s) / total
        out.append({"text": s, "start": round(t, 2), "end": round(t + d * 0.92, 2)})
        t += d
    return out


def sent_times(num: str, audio_dur: float, offset: float = 0.0):
    path = ROOT / "assets" / "audio" / f"ch{num}.json"
    ts = align(num) if path.exists() else estimate(num, audio_dur)
    return [{**s, "start": s["start"] + offset, "end": s["end"] + offset} for s in ts]


def term_time(num: str, sentence_index: int, term: str, audio_dur: float, card: float) -> float:
    """When the word itself is spoken inside its sentence (falls back to sentence start + 0.7s)."""
    sents = sent_times(num, audio_dur, card)
    s = sents[sentence_index]
    want_parts = [norm(x) for x in re.split(r"[^\wäöüß]+", term.replace("&", " ")) if norm(x)]
    cands = []
    for w in load_words(num):
        t = w["start"] + card
        if s["start"] - 2.5 <= t <= s["end"] + 0.2:
            cands.append((t, norm(w["text"])))
    for t, txt in cands:
        if any(txt.startswith(wp) for wp in want_parts):
            return t
    # fuzzy: transcription slips (RAG→Rack, Hooks→Hux, Tool Use→Tool-Use)
    import difflib
    for wp in want_parts:
        best = max(cands, key=lambda c: difflib.SequenceMatcher(None, c[1], wp).ratio(), default=None)
        if best and difflib.SequenceMatcher(None, best[1], wp).ratio() >= 0.55:
            return best[0]
    return s["start"] + 0.7
