#!/usr/bin/env python3
"""Build a static, read-only web player (Vimeo/YouTube-style): site/."""
import json, pathlib, shutil, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
meta = json.loads((ROOT / "tools" / "chapters.json").read_text())
TOTAL = max(m["start"] + m["duration"] for m in meta)

for d in ["compositions", "assets/audio", "assets/img", "renders"]:
    (SITE / d).mkdir(parents=True, exist_ok=True)

for f in (ROOT / "compositions").glob("*.html"):
    shutil.copy2(f, SITE / "compositions" / f.name)
for f in (ROOT / "assets" / "audio").glob("ch*.wav"):
    out = SITE / "assets" / "audio" / (f.stem + ".mp3")
    if not out.exists() or out.stat().st_mtime < f.stat().st_mtime:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(f),
                        "-c:a", "libmp3lame", "-b:a", "160k", str(out)], check=True)
for f in (ROOT / "assets" / "img").iterdir():
    if f.is_file():
        shutil.copy2(f, SITE / "assets" / "img" / f.name)
(SITE / "assets" / "base.css").write_text((ROOT / "assets" / "base.css").read_text(), encoding="utf-8")

TITLES = {
    "ch01": "Einstieg", "ch02": "LLM-Grundlagen", "ch03": "Vom Chat zum Agenten",
    "ch04": "Anatomie eines Coding Agent", "ch05": "Die Landschaft", "ch06": "Praxis",
    "ch07": "Glossar",
}
scenes = [
    {"id": m["id"], "src": f"compositions/{m['id']}.html", "start": round(m["start"], 2),
     "duration": round(m["duration"] + 0.15, 2)}
    for m in meta
]
audios = [
    {"src": f"assets/audio/{m['id']}.mp3", "start": round(m["start"] + m["card"], 2),
     "duration": round(m["audio"], 2)}
    for m in meta
]
chapters = [
    {"id": m["id"], "t": round(m["start"] + m["card"], 2), "title": TITLES.get(m["id"], m["id"])}
    for m in meta
]

PLAYER = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Was ist ein Coding Agent? — Coding-Agent-Glossar</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23006897'/%3E%3Crect x='9' y='8' width='14' height='16' rx='3' fill='%2397bf0d'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
  :root{
    --ink:#0f2733; --muted:#4b6673; --line:#d6e1e5; --panel:#f5f8fa;
    --blue:#006897; --blue-hi:#007eb5; --lilac:#a80a90; --green:#97bf0d;
    --shadow:0 1px 2px rgba(42,66,77,.06), 0 8px 24px rgba(15,39,51,.08);
  }
  *{box-sizing:border-box}
  html,body{margin:0;background:var(--panel);color:var(--ink);font-family:Nunito,sans-serif}
  a{color:var(--blue)}
  .wrap{max-width:1240px;margin:0 auto;padding:0 24px 80px}
  header.top{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:18px 0 22px}
  .brand{display:flex;align-items:center;gap:12px;font-weight:900;font-size:19px;letter-spacing:-.01em;color:var(--ink);text-decoration:none}
  .brand i{width:26px;height:26px;border-radius:8px;background:var(--blue);display:block;position:relative}
  .brand i::after{content:"";position:absolute;left:7px;top:6px;width:12px;height:14px;border-radius:3px;background:var(--green)}
  .top-actions{display:flex;align-items:center;gap:10px}
  .btn{display:inline-flex;align-items:center;gap:9px;border-radius:999px;padding:11px 18px;font:inherit;font-weight:700;
    text-decoration:none;cursor:pointer;border:1px solid var(--line);background:#fff;color:var(--ink);transition:background .15s,border-color .15s,color .15s}
  .btn:hover{border-color:var(--blue);color:var(--blue)}
  .btn.primary{background:var(--blue);border-color:var(--blue);color:#fff}
  .btn.primary:hover{background:var(--blue-hi);border-color:var(--blue-hi);color:#fff}
  .btn svg{display:block}

  .player{position:relative;background:#0f2733;border-radius:18px;overflow:hidden;box-shadow:var(--shadow);aspect-ratio:16/9}
  .player #scenes{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;display:none}
  .player.playing #scenes{display:block}
  .scene{position:absolute;inset:0;display:none}
  .scene.active{display:block}
  #poster{position:absolute;inset:0;z-index:20;cursor:pointer;background:#0f2733}
  #poster img{width:100%;height:100%;object-fit:cover;opacity:.55}
  #poster .center{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;text-align:center;padding:0 8%}
  #poster h2{margin:0;color:#fff;font-size:clamp(22px,3.2vw,46px);font-weight:900;letter-spacing:-.02em;line-height:1.06}
  #poster h2 em{font-style:normal;color:#a9ddf4}
  #poster .sub{color:#cfe3ee;font-family:"JetBrains Mono",monospace;font-size:13px;letter-spacing:.14em;text-transform:uppercase}
  .playbtn{width:84px;height:84px;border-radius:50%;background:var(--blue);border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;
    box-shadow:0 12px 34px rgba(0,0,0,.4);transition:transform .18s,background .18s}
  #poster:hover .playbtn{transform:scale(1.07);background:var(--blue-hi)}
  .ctrl{position:absolute;left:0;right:0;bottom:0;z-index:30;padding:10px 14px 12px;
    background:linear-gradient(transparent,rgba(15,39,51,.86));opacity:0;transition:opacity .2s}
  .player:hover .ctrl,.ctrl.show{opacity:1}
  .scrub{height:4px;border-radius:4px;background:rgba(255,255,255,.3);cursor:pointer;position:relative}
  .scrub i{position:absolute;left:0;top:0;bottom:0;width:0;background:var(--blue-hi);border-radius:4px}
  .scrub:hover{height:6px}
  .ctrlrow{display:flex;align-items:center;gap:14px;margin-top:10px;color:#fff;font-family:"JetBrains Mono",monospace;font-size:12.5px}
  .ctrlrow button{background:none;border:none;color:#fff;cursor:pointer;padding:0;display:flex;align-items:center;opacity:.92}
  .ctrlrow button:hover{opacity:1}
  .spacer{flex:1}

  h1.title{font-size:clamp(24px,3vw,38px);font-weight:900;letter-spacing:-.02em;line-height:1.12;margin:26px 0 10px}
  .metarow{display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;color:var(--muted);font-size:15px;margin-bottom:22px}
  .metarow .dot{width:4px;height:4px;border-radius:50%;background:var(--line)}
  .lede{font-size:19px;line-height:1.6;max-width:70ch;margin:0 0 26px}
  .chapters{border-top:1px solid var(--line);padding-top:22px;margin-top:8px}
  .chapters h3{font-size:15px;text-transform:uppercase;letter-spacing:.14em;color:var(--muted);margin:0 0 12px;font-family:"JetBrains Mono",monospace;font-weight:400}
  .chapters ol{list-style:none;margin:0;padding:0}
  .chapters li{margin:0}
  .chapters button{width:100%;display:flex;gap:18px;align-items:baseline;background:none;border:none;border-bottom:1px solid var(--line);
    padding:13px 6px;font:inherit;text-align:left;cursor:pointer;color:var(--ink)}
  .chapters button:hover{background:#fff}
  .chapters button:hover .ct{color:var(--blue-hi)}
  .chapters .ct{font-family:"JetBrains Mono",monospace;font-size:14px;color:var(--blue);min-width:56px}
  .chapters .cn{font-size:17px;font-weight:700}
  .credits{margin-top:34px;font-size:13.5px;color:var(--muted);line-height:1.6;max-width:80ch}
  .credits a{color:var(--muted);text-decoration:underline}
  footer.pagefoot{margin-top:26px;padding-top:18px;border-top:1px solid var(--line);color:var(--muted);font-size:14px;display:flex;flex-wrap:wrap;gap:8px 20px}
</style>
</head>
<body>
<div class="wrap">

  <header class="top">
    <a class="brand" href="./"><i></i>Coding-Agent-Glossar</a>
    <div class="top-actions">
      <a class="btn" href="https://github.com/openfugjoobot/coding-agent-video" target="_blank" rel="noopener">Quellcode</a>
      __DL__
    </div>
  </header>

  <div class="player" id="player">
    <div id="scenes"></div>

    <div id="poster">
      <img src="assets/img/hero-zug.jpg" alt="">
      <div class="center">
        <div class="sub">STA &middot; Interne Schulung</div>
        <h2>Was ist ein <em>Coding Agent?</em></h2>
        <button class="playbtn" aria-label="Abspielen">
          <svg width="30" height="34" viewBox="0 0 30 34"><path d="M2 2 L28 17 L2 32 Z" fill="#fff"/></svg>
        </button>
        <div class="sub">13:12 &middot; 31 Begriffe &middot; mit Ton</div>
      </div>
    </div>

    <div class="ctrl" id="ctrl">
      <div class="scrub" id="scrub"><i id="fill"></i></div>
      <div class="ctrlrow">
        <button id="pp" aria-label="Wiedergabe/Pause">
          <svg id="ppicon" width="18" height="20" viewBox="0 0 18 20"><path d="M1 1 L17 10 L1 19 Z" fill="#fff"/></svg>
        </button>
        <span id="time">0:00 / __TOTAL__</span>
        <span class="spacer"></span>
        <button id="fs" aria-label="Vollbild">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="#fff" stroke-width="2">
            <path d="M2 7V2h5M18 13v5h-5M13 2h5v5M7 18H2v-5"/></svg>
        </button>
      </div>
    </div>
  </div>

  <h1 class="title">Was ist ein Coding Agent? — das Glossar</h1>
  <div class="metarow">
    <span>13:12 Minuten</span><span class="dot"></span>
    <span>31 Begriffe</span><span class="dot"></span>
    <span>Deutsch, ohne Untertitel</span><span class="dot"></span>
    <span>1920&times;1080, 30 fps</span>
  </div>

  <p class="lede">
    Vom Sprachmodell bis zum Pull Request: Das Video erklärt in 31 Begriffen, wie ein Coding Agent
    funktioniert, worin er sich von einem Chatbot unterscheidet und welche Werkzeuge heute im Einsatz sind —
    durchgehend am Beispiel eines Login-Bugs. Kapitel lassen sich direkt anspringen.
  </p>

  <div class="chapters">
    <h3>Kapitel</h3>
    <ol id="chaplist"></ol>
  </div>

  <div class="credits">
    <strong>Material</strong>: Bildschirmaufnahme des eigenen Repos (github.com/openfugjoobot/coding-agent-video).
    Stimme: Gemini TTS. Schnitt und Rendering: HyperFrames. Skript, Szenen und Build-Skripte liegen im Repository.
  </div>

  <footer class="pagefoot">
    <span>Internes Schulungsmaterial</span>
    <a href="https://github.com/openfugjoobot/coding-agent-video" target="_blank" rel="noopener">Quellcode &amp; Skript auf GitHub</a>
  </footer>
</div>

<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script>
const SCENES = __SCENES__;
const AUDIO = __AUDIOS__;
const CHAPTERS = __CHAPTERS__;
const TOTAL = __TOTAL__;

const player = document.getElementById('player');
const scenesHost = document.getElementById('scenes');
const poster = document.getElementById('poster');
const ctrl = document.getElementById('ctrl');
const pp = document.getElementById('pp');
const ppicon = document.getElementById('ppicon');
const fill = document.getElementById('fill');
const timeEl = document.getElementById('time');

const ICON_PLAY = 'M1 1 L17 10 L1 19 Z';
const ICON_PAUSE = 'M1 1h5v18H1zM12 1h5v18h-5z';

let playing = false, t0 = 0, offset = 0, activeId = null, currentT = 0;
const mounted = {}, audios = [];

const fmt = s => Math.floor(s/60) + ':' + String(Math.floor(s%60)).padStart(2,'0');

function fit(){
  const k = player.clientWidth / 1920;
  scenesHost.style.transform = 'scale(' + k + ')';
}

function parseScene(html, id){
  const doc = new DOMParser().parseFromString(html, 'text/html');
  const frag = doc.querySelector('template').content.cloneNode(true);
  const raw = [...frag.querySelectorAll('style')].map(s=>s.textContent).join('\\n');
  const styles = scopeCss(raw, id);
  [...frag.querySelectorAll('style')].forEach(s=>s.remove());
  const rootEl = frag.querySelector('#root'); if (rootEl) rootEl.id = 'root-' + id;
  const script = frag.querySelector('script');
  const code = script ? script.textContent : '';
  if (script) script.remove();
  return {frag, styles, code};
}

function scopeCss(css, id){
  const scope = '#root-' + id;
  css = css.replace(/\/\*[\s\S]*?\*\//g, '');   // Kommentare entfernen
  let out = '';
  const re = /([^{}]+)\{([^{}]*)\}/g;
  let m;
  while ((m = re.exec(css))){
    const sel = m[1].trim(), body = m[2];
    if (!sel || sel.startsWith('@')){ out += m[0]; continue; }
    const scoped = sel.split(',').map(x=>{
      x = x.trim();
      if (x === ':root' || x === '#root') return scope;
      if (x.startsWith('#root')) return scope + x.slice(5);
      if (x.startsWith(scope)) return x;
      return scope + ' ' + x;
    }).join(', ');
    out += scoped + '{' + body + '}';
  }
  return out;
}

const parsed = {};
async function prefetch(){
  await Promise.all(SCENES.map(async s=>{ parsed[s.id] = parseScene(await fetch(s.src).then(r=>r.text()), s.id); }));
}

function mountScene(s){
  if (mounted[s.id]) return mounted[s.id];
  const p = parsed[s.id];
  const el = document.createElement('div');
  el.className = 'scene'; el.dataset.scene = s.id;
  el.appendChild(p.frag.cloneNode(true));
  scenesHost.appendChild(el);
  const styleEl = document.createElement('style'); styleEl.textContent = p.styles; document.head.appendChild(styleEl);
  window.__timelines = window.__timelines || {};
  try { new Function('gsap', p.code)(window.gsap); } catch(e){ console.error('scene', s.id, e); }
  const clips = [...el.querySelectorAll('[data-start]')].map(c=>({
    el:c, start:parseFloat(c.dataset.start)||0, dur:c.dataset.duration?parseFloat(c.dataset.duration):3 }));
  mounted[s.id] = {el, tl:window.__timelines[s.id]||null, start:s.start, duration:s.duration, styleEl, clips};
  updateClips(mounted[s.id], 0);
  return mounted[s.id];
}
function updateClips(m,t){ for (const c of m.clips){ const on = t>=c.start && t<c.start+c.dur; const v = on?'':'none'; if (c.el.style.display!==v) c.el.style.display=v; } }
function unmountScene(id){ const m = mounted[id]; if (!m) return; m.el.remove(); m.styleEl.remove(); delete mounted[id]; }

function activate(t){
  const s = SCENES.find(x=>t>=x.start && t<x.start+x.duration) || SCENES[SCENES.length-1];
  if (!s) return;
  if (activeId !== s.id){
    if (activeId) unmountScene(activeId);
    mountScene(s).el.classList.add('active');
    activeId = s.id;
  }
  const m = mounted[s.id];
  if (m && m.tl) m.tl.seek(Math.max(0, t-s.start), false);
  if (m) updateClips(m, Math.max(0, t-s.start));
}

function primeAudio(t){
  for (const a of audios){
    a.active=false; a.playPending=false;
    try { a.el.pause(); } catch(e){}
    const local = t-a.start;
    if (local>0 && local<a.duration-0.05 && a.el.readyState>0){ try { a.el.currentTime=local; } catch(e){} }
  }
}
function syncAudio(t){
  if (!playing) return;
  const act = audios.find(a=>t>=a.start-0.05 && t<a.start+a.duration+0.05) || null;
  for (const a of audios){
    if (a===act){
      const want = Math.max(0, t-a.start);
      if (!a.active){
        a.active = true;
        try { a.el.currentTime = want; } catch(e){}
        if (!a.playPending){ a.playPending = true; a.el.play().then(()=>a.playPending=false).catch(()=>a.playPending=false); }
      } else if (!a.el.paused && a.el.readyState>=3 && Math.abs(a.el.currentTime-want)>1.2){ a.el.currentTime = want; }
    } else if (a.active){ a.active=false; a.playPending=false; a.el.pause(); }
  }
}

function paint(){ fill.style.width = (100*currentT/TOTAL)+'%'; timeEl.textContent = fmt(currentT)+' / '+fmt(TOTAL); }

function frame(now){
  if (!playing) return;
  currentT = Math.min(TOTAL, offset + (now-t0)/1000);
  activate(currentT); syncAudio(currentT); paint();
  if (currentT >= TOTAL){ pause(); return; }
  requestAnimationFrame(frame);
}
function play(){
  if (playing) return;
  playing = true; offset = currentT; t0 = performance.now();
  player.classList.add('playing');
  poster.style.display = 'none';
  fit();
  ppicon.querySelector('path').setAttribute('d', ICON_PAUSE);
  activate(currentT); syncAudio(currentT); requestAnimationFrame(frame);
}
function pause(){
  playing = false;
  ppicon.querySelector('path').setAttribute('d', ICON_PLAY);
  for (const a of audios){ a.active=false; a.playPending=false; a.el.pause(); }
}
function seek(t){
  currentT = Math.max(0, Math.min(TOTAL-0.05, t));
  activate(currentT); primeAudio(currentT); paint();
  if (playing){ offset = currentT; t0 = performance.now(); syncAudio(currentT); }
}

function buildChapters(){
  const ol = document.getElementById('chaplist');
  for (const c of CHAPTERS){
    const li = document.createElement('li');
    const b = document.createElement('button');
    b.innerHTML = '<span class="ct">'+fmt(c.t)+'</span><span class="cn">'+c.title+'</span>';
    b.addEventListener('click', ()=>{ seek(c.t); if(!playing) play(); });
    li.appendChild(b); ol.appendChild(li);
  }
}

async function init(){
  const qp = new URLSearchParams(location.search);
  const startAt = qp.get('t') ? parseFloat(qp.get('t')) : 0;

  buildChapters();
  fit(); window.addEventListener('resize', fit);
  await prefetch();
  for (const a of AUDIO){
    const el = document.createElement('audio'); el.src = a.src; el.preload = 'auto';
    el.style.display = 'none'; player.appendChild(el);
    audios.push({el, start:a.start, duration:a.duration});
  }
  activate(startAt); seek(startAt); paint();

  if (qp.get('still') || qp.get('t')){ poster.style.display = 'none'; ctrl.classList.add('show'); player.classList.add('playing'); fit(); }
  if (qp.get('play') === '1'){ play(); }

  poster.addEventListener('click', play);
  pp.addEventListener('click', ()=> playing ? pause() : play());
  document.getElementById('fs').addEventListener('click', ()=>{
    if (!document.fullscreenElement) player.requestFullscreen(); else document.exitFullscreen();
  });
  document.getElementById('scrub').addEventListener('click', (e)=>{
    const r = e.currentTarget.getBoundingClientRect();
    seek(TOTAL * (e.clientX - r.left) / r.width);
  });
  document.addEventListener('keydown', (e)=>{
    if (e.code === 'Space'){ e.preventDefault(); playing ? pause() : play(); }
    if (e.code === 'ArrowRight') seek(currentT + 10);
    if (e.code === 'ArrowLeft') seek(currentT - 10);
    if (e.code === 'KeyF'){ if (!document.fullscreenElement) player.requestFullscreen(); else document.exitFullscreen(); }
  });
  window.__player = {play, pause, seek, get t(){ return currentT; }};
}
init();
</script>
</body>
</html>
"""

dl = ""
mp4 = SITE / "renders" / "coding-agent.mp4"
if mp4.exists():
    ver = int(mp4.stat().st_mtime)
    dl = (f'<a class="btn primary" href="renders/coding-agent.mp4?v={ver}" download>'
          '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2">'
          '<path d="M8 1v9M4 7l4 4 4-4M2 15h12"/></svg>MP4 herunterladen</a>')

html = (PLAYER
        .replace("__SCENES__", json.dumps(scenes))
        .replace("__AUDIOS__", json.dumps(audios))
        .replace("__CHAPTERS__", json.dumps(chapters))
        .replace("__TOTAL__", fmt_total := f"{TOTAL:.2f}")
        .replace("__DL__", dl))
(SITE / "index.html").write_text(html, encoding="utf-8")
(SITE / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
print(f"site built: {SITE} ({TOTAL:.1f}s)")
