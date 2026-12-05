# Was ist ein Coding Agent? — Projektnotizen

Ein 13-minütiges Erklärvideo (16:9, 1920×1080, deutsch) mit 31 Begriffen, einem
durchgehenden Praxisbeispiel (Login-Bug) und einer wachsenden Glossar-Wand.

## Struktur

| Datei | Zweck |
|---|---|
| `script.md` | Sprechertext, satzweise. Quelle für TTS und Captions. |
| `assets/audio/chNN.wav` | Vertonung pro Kapitel (Gemini 3.8 Flash TTS, Stimme Kore; 0.96× Tempo, −16 LUFS) |
| `assets/audio/chNN.json` | Whisper-Transkript, wortgenaue Timings |
| `compositions/chNN.html` | eine Szene pro Kapitel (Template, eigene Timeline) |
| `compositions/captions.html` | alle Untertitelgruppen, eine Spur |
| `index.html` | Root: mountet Kapitel + Audio + Captions |
| `site/` | statischer Web-Player (das ist die veröffentlichte Seite) |
| `tools/build.py` | baut Szenen aus den Kapiteldefinitionen + Transkript-Timings |
| `tools/captions.py` | baut die Untertitel aus den Wort-Timings |
| `tools/build_site.py` | kopiert Szenen/Audio und erzeugt den Player nach `site/` |
| `tools/tts.py` | erzeugt die Vertonung (OpenRouter TTS) |
| `tools/render.sh` | finaler MP4-Render + Kopie nach `site/renders/` |

## Neu bauen

```bash
python3 tools/build.py       # Szenen (nutzt Transkript-Timings, sonst Schätzung)
python3 tools/captions.py    # Untertitel
python3 tools/build_site.py  # Web-Player nach site/
./tools/hf.sh check          # Struktur, Layout, Motion, Kontrast, Audio
./tools/hf.sh render -o renders/final.mp4
```

`tools/hf.sh` setzt den pinned CLI-Stand (0.9.15) und den Headless-Chromium-Pfad
dieses Hosts.

## Veröffentlichung

- `coding-agent-site.service` (systemd --user) liefert `site/` auf `127.0.0.1:3010`.
- Nginx Proxy Manager: Host 109, `coding-agent-guide.fugjoo.com` → `172.18.0.1:3010`.
- Statisch, schreibgeschützt, `noindex`.
- Untertitel: im Player standardmäßig aus, Knopf „Untertitel" schaltet sie ein
  (`?caps=1` erzwingt sie). Im MP4 sind sie nicht eingebrannt.

## Was ist versioniert

Im Repo liegen Quellen und Build-Skripte. Generiertes bleibt draußen:

| generiert | erzeugen mit |
|---|---|
| `site/` (Web-Player) | `npm run build` |
| `assets/audio/chNN.wav` | `python3 tools/tts.py` |
| `assets/audio/*.wav` (Vertonung, 70 MB) | `python3 tools/tts.py` (braucht `OPENROUTER_API_KEY`) |
| `assets/audio/transcript.json` | `npx hyperframes transcribe …` |
| `renders/` (MP4) | `./tools/render.sh` |

Die fertige MP4 hängt als Release-Asset am Repo, damit sie nicht im Git liegt.
`assets/audio/chNN.json` (Wort-Timings) sind versioniert — ohne sie kein
Untertitel-Build.

Ein Kommando für alles: `npm run build` (Szenen → Untertitel → Website).

## Bilder

`assets/img/` enthält die Fotos (Wikimedia Commons, CC0/CC BY-SA/gemeinfrei).
Herkunft, Autor und Lizenz stehen in `assets/img/credits.json`; die Nachweise
erscheinen auch im Web-Player. Beim Austauschen eines Motivs den Nachweis
mitpflegen.

## Bearbeiten

Szenen sind normales HTML/CSS/GSAP. Jede Szene hat eine eigene Timeline, die auf
`window.__timelines["chNN"]` registriert und per `data-start`/`data-duration`
getaktet wird. Texte stehen direkt im HTML; die Glossar-Wand kommt aus `TERMS`
in `tools/build.py`.

Achtung: `python3 tools/build.py` überschreibt `compositions/*.html`. Wer im
HTML editiert, sollte das Build-Skript danach nicht mehr laufen lassen (oder die
Änderung vorher in `build.py` nachziehen).
