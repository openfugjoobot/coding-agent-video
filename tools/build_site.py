#!/usr/bin/env python3
"""Build a static, read-only web player: site/ with compositions, audio, player."""
import json, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
meta = json.loads((ROOT / "tools" / "chapters.json").read_text())
TOTAL = max(m["start"] + m["duration"] for m in meta)

for d in ["compositions", "assets/audio"]:
    (SITE / d).mkdir(parents=True, exist_ok=True)

for f in (ROOT / "compositions").glob("*.html"):
    shutil.copy2(f, SITE / "compositions" / f.name)
import subprocess
for f in (ROOT / "assets" / "audio").glob("ch*.wav"):
    out = SITE / "assets" / "audio" / (f.stem + ".m4a")
    if not out.exists() or out.stat().st_mtime < f.stat().st_mtime:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(f),
                        "-c:a", "aac", "-b:a", "128k", str(out)], check=True)
(SITE / "assets" / "base.css").write_text((ROOT / "assets" / "base.css").read_text(), encoding="utf-8")

scenes = [
    {"id": m["id"], "src": f"compositions/{m['id']}.html", "start": round(m["start"], 2),
     "duration": round(m["duration"] + 0.15, 2)}
    for m in meta
]
audios = [
    {"src": f"assets/audio/{m['id']}.m4a", "start": round(m["start"] + m["card"], 2),
     "duration": round(m["audio"], 2)}
    for m in meta
]
captions = {"src": "compositions/captions.html", "start": 0, "duration": round(TOTAL, 2)}
TITLES = {
    "ch01": "01 · Einstieg", "ch02": "02 · Grundlagen", "ch03": "03 · Agenten",
    "ch04": "04 · Anatomie", "ch05": "05 · Landschaft", "ch06": "06 · Praxis", "ch07": "07 · Glossar",
}
chapter_opts = "".join(f'<option value="{m["start"]:.2f}">{TITLES.get(m["id"], m["id"])}</option>' for m in meta)

player = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Was ist ein Coding Agent? — Das Glossar</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
  html,body{margin:0;height:100%;background:#f5f8fa;color:#0f2733;font-family:Nunito,sans-serif;overflow:hidden}
  #frame{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}
  #stage{position:relative;width:min(100vw,177.7778vh);aspect-ratio:16/9;background:#ffffff;
    box-shadow:0 0 0 1px rgba(42,66,77,.06), 0 24px 80px rgba(15,39,51,.18);overflow:hidden;border-radius:20px}
  #scenes,#caps{position:absolute;inset:0}
  #caps{pointer-events:none;z-index:80}
  .scene{position:absolute;inset:0;display:none}
  .scene.active{display:block}
  #cover{position:fixed;inset:0;background:#ffffff;
    display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;z-index:200;
    transition:opacity .5s;cursor:pointer}
  #cover h1{font-size:clamp(28px,5vw,64px);font-weight:900;letter-spacing:-.02em;margin:0;text-align:center;line-height:1.05;color:#0f2733}
  #cover h1 span{color:#a80a90}
  #cover p{margin:0;color:#006897;font-family:"JetBrains Mono",monospace;font-size:14px;letter-spacing:.16em;text-transform:uppercase}
  #bigplay{width:96px;height:96px;border-radius:50%;border:none;background:#006897;
    display:flex;align-items:center;justify-content:center;transition:transform .2s,background .2s;
    box-shadow:0 10px 30px rgba(0,104,151,.35)}
  #cover:hover #bigplay{transform:scale(1.06);background:#007eb5}
  #bigplay svg{margin-left:6px}
  #bar{position:fixed;left:0;right:0;bottom:0;padding:14px 22px;display:flex;gap:14px;align-items:center;
    background:#ffffff;border-top:1px solid #d6e1e5;opacity:0;transition:opacity .3s;z-index:150;
    font-family:"JetBrains Mono",monospace;font-size:13px;color:#0f2733}
  #bar.show{opacity:1}
  #scrub{flex:1;height:6px;background:#e7eef1;border-radius:6px;cursor:pointer;position:relative}
  #scrub i{position:absolute;left:0;top:0;bottom:0;width:0;background:#006897;border-radius:6px}
  #time{min-width:96px;text-align:right;color:#4b6673}
  button.ctrl,a.ctrl{background:#ffffff;border:1px solid #d6e1e5;color:#0f2733;border-radius:999px;
    padding:7px 14px;cursor:pointer;font:inherit;text-decoration:none;box-shadow:0 1px 2px rgba(42,66,77,.08)}
  button.ctrl:hover,a.ctrl:hover{border-color:#006897;color:#006897}
  select.ctrl{max-width:230px;background:#ffffff;color:#0f2733;border:1px solid #d6e1e5;border-radius:999px;
    padding:7px 10px;font:inherit;cursor:pointer}
  select.ctrl:hover{border-color:#006897;color:#006897}
</style>
</head>
<body>
<div id="frame"><div id="stage"><div id="scenes"></div><div id="caps"></div></div></div>

<div id="bar">
  <button class="ctrl" id="pp">Pause</button>
  <button class="ctrl" id="capBtn">Untertitel</button>
  <div id="scrub"><i id="fill"></i></div>
  <span id="time">0:00 / __TOTAL__</span>
  <select id="chapters" class="ctrl">__CHAPTERS__</select>
  __DL__
  <button class="ctrl" id="fs">Vollbild</button>
</div>

<div id="cover">
  <p>Das Glossar</p>
  <h1>Was ist ein <span>Coding Agent?</span></h1>
  <div id="bigplay"><svg width="34" height="38" viewBox="0 0 34 38"><path d="M2 2 L32 19 L2 36 Z" fill="#ffffff"/></svg></div>
  <p style="text-transform:none;letter-spacing:.02em;font-family:Inter;font-size:15px;color:#8b94a7">
    13 Minuten &middot; 31 Begriffe &middot; Ton an
  </p>
</div>

<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script>
const SCENES = __SCENES__;
const AUDIO = __AUDIOS__;
const CAPTIONS = __CAPTIONS__;
const TOTAL = __TOTAL__;

const stage = document.getElementById('stage');
const scenesHost = document.getElementById('scenes');
const capsHost = document.getElementById('caps');
const cover = document.getElementById('cover');
const bar = document.getElementById('bar');
const pp = document.getElementById('pp');
const fill = document.getElementById('fill');
const timeEl = document.getElementById('time');


let playing = false;
let t0 = 0;            // performance.now() at t=0
let offset = 0;       // timeline position when paused
let activeId = null;
let currentT = 0;
const mounted = {};   // id -> {el, tl, duration, start}
const audios = [];

function fmt(s){const m=Math.floor(s/60), sec=Math.floor(s%60);return m+':'+String(sec).padStart(2,'0');}

function parseScene(html, id){
  const doc = new DOMParser().parseFromString(html, 'text/html');
  const tpl = doc.querySelector('template');
  const frag = tpl.content.cloneNode(true);
  const styles = [...frag.querySelectorAll('style')].map(s=>s.textContent).join('\\n')
    .replaceAll('#root', '#root-' + id);
  [...frag.querySelectorAll('style')].forEach(s=>s.remove());
  const rootEl = frag.querySelector('#root');
  if (rootEl) rootEl.id = 'root-' + id;
  const script = frag.querySelector('script');
  const code = script ? script.textContent : '';
  if (script) script.remove();
  return {frag, styles, code};
}

const parsed = {};
async function prefetch(){
  await Promise.all(SCENES.concat([{id:'captions', src:CAPTIONS.src}]).map(async s=>{
    const html = await fetch(s.src).then(r=>r.text());
    parsed[s.id] = parseScene(html, s.id);
  }));
}

function mountScene(s){
  if (mounted[s.id]) return mounted[s.id];
  const p = parsed[s.id];
  const el = document.createElement('div');
  el.className = 'scene';
  el.dataset.scene = s.id;
  el.appendChild(p.frag.cloneNode(true));
  (s.id === 'captions' ? capsHost : scenesHost).appendChild(el);

  const styleEl = document.createElement('style');
  styleEl.textContent = p.styles;
  document.head.appendChild(styleEl);

  window.__timelines = window.__timelines || {};
  try {
    new Function('gsap', p.code)(window.gsap);
  } catch(e) { console.error('scene script', s.id, e); }
  const tl = window.__timelines[s.id] || null;
  const clips = [...el.querySelectorAll('[data-start]')].map(c=>({
    el: c,
    start: parseFloat(c.dataset.start) || 0,
    dur: c.dataset.duration ? parseFloat(c.dataset.duration) : 3,
  }));
  mounted[s.id] = {el, tl, start:s.start, duration:s.duration, styleEl, clips};
  updateClips(mounted[s.id], 0);
  return mounted[s.id];
}

function updateClips(m, t){
  for (const c of m.clips){
    const on = t >= c.start && t < c.start + c.dur;
    const v = on ? '' : 'none';
    if (c.el.style.display !== v) c.el.style.display = v;
  }
}

function unmountScene(id){
  const m = mounted[id];
  if (!m) return;
  m.el.remove();
  if (m.styleEl) m.styleEl.remove();
  delete mounted[id];
}

function activate(t){
  const s = SCENES.find(x=>t >= x.start && t < x.start + x.duration) || SCENES[SCENES.length-1];
  if (!s) return;
  if (activeId !== s.id){
    if (activeId) unmountScene(activeId);
    const m = mountScene(s);
    m.el.classList.add('active');
    activeId = s.id;
  }
  const chSelEl = document.getElementById('chapters');
  if (chSelEl) chSelEl.value = s.start.toFixed(2);
  const m = mounted[s.id];
  if (m && m.tl) m.tl.seek(Math.max(0, t - s.start), false);
  if (m) updateClips(m, Math.max(0, t - s.start));
  // captions
  if (!mounted['captions']){ mountScene({id:'captions', ...CAPTIONS}); mounted['captions'].el.classList.add('active'); }
  const c = mounted['captions'];
  if (c && c.tl) c.tl.seek(t, false);
  if (c) updateClips(c, t);
}

function primeAudio(t){
  for (const a of audios){
    a.active = false;
    a.playPending = false;
    try { a.el.pause(); } catch(e){}
    const local = t - a.start;
    if (local > 0 && local < a.duration - 0.05 && a.el.readyState > 0){
      try { a.el.currentTime = local; } catch(e){}
    }
  }
}

function syncAudio(t){
  if (!playing) return;
  const act = audios.find(a => t >= a.start - 0.05 && t < a.start + a.duration + 0.05) || null;
  for (const a of audios){
    if (a === act){
      const want = Math.max(0, t - a.start);
      if (!a.active){
        a.active = true;
        try { a.el.currentTime = want; } catch(e){}
        if (!a.playPending){
          a.playPending = true;
          a.el.play().then(()=>{ a.playPending = false; }).catch(()=>{ a.playPending = false; });
        }
      } else if (!a.el.paused && a.el.readyState >= 3 && Math.abs(a.el.currentTime - want) > 1.2){
        a.el.currentTime = want;
      }
    } else if (a.active){
      a.active = false;
      a.playPending = false;
      a.el.pause();
    }
  }
}

function frame(now){
  if (!playing) return;
  const t = Math.min(TOTAL, offset + (now - t0) / 1000);
  currentT = t;
  activate(t);
  syncAudio(t);
  fill.style.width = (100 * t / TOTAL) + '%';
  timeEl.textContent = fmt(t) + ' / ' + fmt(TOTAL);
  if (t >= TOTAL){ pause(); return; }
  requestAnimationFrame(frame);
}

function play(){
  if (playing) return;
  playing = true;
  offset = currentT;
  t0 = performance.now();
  pp.textContent = 'Pause';
  activate(currentT);
  syncAudio(currentT);
  requestAnimationFrame(frame);
}

function pause(){
  playing = false;
  pp.textContent = 'Weiter';
  for (const a of audios){ a.active = false; a.playPending = false; a.el.pause(); }
}

function seek(t){
  currentT = Math.max(0, Math.min(TOTAL - 0.05, t));
  activate(currentT);
  primeAudio(currentT);
  fill.style.width = (100 * currentT / TOTAL) + '%';
  timeEl.textContent = fmt(currentT) + ' / ' + fmt(TOTAL);
  if (playing){
    offset = currentT; t0 = performance.now();
    syncAudio(currentT);
  }
}

async function init(){
  const qp = new URLSearchParams(location.search);
  const m = qp.get('t');
  const startAt = m ? parseFloat(m) : 0;

  await prefetch();
  for (const a of AUDIO){
    const el = document.createElement('audio');
    el.src = a.src; el.preload = 'auto';
    audios.push({el, start:a.start, duration:a.duration});
  }

  activate(startAt);
  seek(startAt);

  if (location.search.includes('still') || m){
    cover.style.display = 'none';
    bar.classList.add('show');
  }
  if (new URLSearchParams(location.search).get('play') === '1'){
    cover.style.display = 'none';
    bar.classList.add('show');
    play();
  }

  cover.addEventListener('click', ()=>{ cover.style.opacity = 0; setTimeout(()=>cover.style.display='none',450);
    play(); });
  pp.addEventListener('click', ()=>{ playing ? pause() : play(); });
  document.getElementById('fs').addEventListener('click', ()=>{
    if (!document.fullscreenElement) document.documentElement.requestFullscreen();
    else document.exitFullscreen();
  });
  const ccBtn = document.getElementById('capBtn');
  const applyCaptions = (on)=>{ capsHost.style.display = on ? '' : 'none'; ccBtn.style.borderColor = on ? '#f5b63f' : '#2a3342'; ccBtn.style.color = on ? '#f5b63f' : '#c9cfdb'; };
  let capsOn = new URLSearchParams(location.search).get('caps') === '1';
  applyCaptions(capsOn);
  ccBtn.addEventListener('click', ()=>{ capsOn = !capsOn; applyCaptions(capsOn); });
  const chSel = document.getElementById('chapters');
  chSel.addEventListener('change', ()=>{ seek(parseFloat(chSel.value)); });
  document.getElementById('scrub').addEventListener('click', (e)=>{
    const r = e.currentTarget.getBoundingClientRect();
    seek(TOTAL * (e.clientX - r.left) / r.width);
  });
  let hideTimer = null;
  document.addEventListener('mousemove', ()=>{
    bar.classList.add('show');
    clearTimeout(hideTimer);
    hideTimer = setTimeout(()=>{ if (playing) bar.classList.remove('show'); }, 2600);
  });
  document.addEventListener('keydown', (e)=>{
    if (e.code === 'Space'){ e.preventDefault(); playing ? pause() : play(); }
    if (e.code === 'ArrowRight') seek(currentT + 10);
    if (e.code === 'ArrowLeft') seek(currentT - 10);
  });
  window.__player = {play, pause, seek, get t(){return currentT;}};
}

init();
</script>
</body>
</html>
"""

html = (player
        .replace("__SCENES__", json.dumps(scenes))
        .replace("__AUDIOS__", json.dumps(audios))
        .replace("__CAPTIONS__", json.dumps(captions))
        .replace("__TOTAL__", f"{TOTAL:.2f}")
        .replace("__CHAPTERS__", chapter_opts))

dl = ""
mp4 = SITE / "renders" / "coding-agent.mp4"
if mp4.exists():
    ver = int(mp4.stat().st_mtime)
    dl = f'<a class="ctrl" href="renders/coding-agent.mp4?v={ver}" download style="text-decoration:none">MP4 laden</a>'
html = html.replace("__DL__", dl)
(SITE / "index.html").write_text(html, encoding="utf-8")
(SITE / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
print(f"site built: {SITE} ({TOTAL:.1f}s)")
