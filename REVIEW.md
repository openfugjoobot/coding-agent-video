# REVIEW — Was ist ein Coding Agent?

## Designwechsel (STA)

Zweite Fassung nach Feedback „wirkt wie AI-Slop": helles STA-Design, Kapitelkarten
als markenblaue Blöcke, DWH-Kennzahlen als echte Datenzeilen mit Tabellenziffern,
kein Punktraster, keine Mono-Labels über jedem Titel. Als echtes Bildmaterial
dient ein Bildschirmfoto des eigenen Repos (Kapitel 5) — keine Stockmotive,
weil sie nichts mit dem Thema zu tun haben.

## Entscheidungen

- **Erzählform:** Glossar-Wand als roter Faden + ein durchgehendes Beispiel
  (Login-Bug, Ticket #4711). Verworfen: „Ein Tag mit einem Agenten" (näher am
  Alltag, aber schwächer für ein Glossar) und „Von der Maschine zum Kollegen"
  (historischer Bogen, zu wenig Werkzeug-Praxis).
- **Landschaft:** neutral, aber Claude Code, Codex, Copilot und Cursor bekommen
  je einen eigenen Beat; OpenCode/Aider/Gemini CLI und die Cloud-Agenten als
  Kategorie. Stand Dezember 2026, im Bild als Momentaufnahme markiert.
- **Ton:** nur Stimme, kein Musikbett. Die Stimme trägt ein 13-Minuten-Lehrstück;
  ein Bett hätte die Aufmerksamkeit eher ermüdet. Lässt sich später ergänzen.
- **Untertitel:** als eigene, abschaltbare Ebene im Web-Player (Standard: aus,
  Knopf „Untertitel"). Im MP4 sind sie **nicht** eingebrannt — das Bild bleibt
  sauber, Untertitel lassen sich im Player zuschalten.

## Gemessen vs. angeschaut

- `check`: 0 Fehler. Layout, Motion, Kontrast (57/57), Audio: sauber.
- Wortgenaue Timings aus Whisper-Transkripten; Captions sitzen satzweise.
- Finaler Render gemessen: 791,9 s, 1920×1080, 30 fps, h264 + AAC,
  −13,8 LUFS integriert, True Peak −1,1 dBTP, kein Clipping.
- Web-Player: Ton als AAC (m4a), Audio-Start einmalig pro Kapitel, Drift-
  Korrektur erst ab 1,2 s Abweichung (behebt Mehrfachstarts/Stocken).
- **Nicht gehört:** Die Stimme wurde nicht abgehört (kein Audiopfad auf dem
  Host). Pegel auf −16 LUFS normalisiert, Transkripte bestätigen den Text.
- Der MP4-Render enthält bewusst keine Untertitel; die Web-Fassung bietet sie
  optional.

## Schwachstellen

- **Agent-HQ-Beat** (Kap. 5) ist nur eine Zeile — inhaltlich ein Nachtrag,
  visuell dünn. Mit mehr Zeit: eigener kleiner Beat mit GitHub-Issue-Fluss.
- **Dichte Diagramme** (Repo-Baum, Sandbox, Cloud-Reihe) sind am Handy klein;
  am Präsentationsbildschirm gut lesbar. Für Social wäre eine zweite, größere
  Schnittfassung nötig.
- **Kapitel 2** ist mit 2:17 das längste; bei Kürzung würde ich dort ansetzen.
- **RAG** (Kap. 3) ist ein eigener Beat mit Suchtreffern; **Plan-Modus**, **Sandbox**
  und **Skills** (Kap. 4) haben jetzt eigene Erklärsätze und Visuals.
- Der Glossar-Counter zählt pro Begriff hoch (01→31), nicht mehr pro Kapitel;
  jede Grafik erscheint erst mit dem Satz, der sie nennt.

## Bewusst behalten

- Kleine Labels (15–18 px: Karten-Header, Terminal-Zeile, Wall) — Textur, keine
  Lesetexte; die `text_below_floor`-Warnung ist erwartet.
- Eine Captions-Datei mit 458 Gruppen (`timeline_track_too_dense`) — so bleibt
  alles auf einer Untertitelspur.
- Kapitelkarten 2 s: geben Atemraum zwischen den Themen.

## Erweiterung auf 50 Begriffe (Dezember 2026)

- 19 neue Begriffe: Fine-Tuning, Vektorsuche, Grounding (Kap. 2), Computer Use,
  Tracing, Agent-to-Agent (A2A), Prompt Injection (Kap. 3), Code-Index,
  Slash-Commands, Checkpoint, Evals (Kap. 4), Offene Modelle, Zero Data Retention,
  Abo/API-Abrechnung, Agent HQ (Kap. 5), Definition of Done, Boilerplate,
  Regressionstests (Kap. 6).
- Vier eigene Beats neu (Fine-Tuning, Computer Use, A2A, Prompt Injection, Evals
  als Erweiterungsbeats), Rest in bestehende Beats eingebettet; Zähler jetzt
  01–50, Wand mit 9 Spalten × 6 Reihen.
- Neu vertont (Kore, gleiche Stimme): Kap. 2, 3, 4, 6. Neu transkribiert
  (whisper `small`, `-l de`), Beats gegen die gesprochenen Sätze geprüft
  (`tools/audit.py`).
- Finale Länge: 902,3 s (15:02), 1920×1080, 30 fps.
- `check`: 0 Fehler; Kontrast 46/46; Layout/Motion/Audio sauber; 7 erwartete
  `text_below_floor`-Warnungen (Wand, Karten-Header, Mikro-Labels = Textur).
