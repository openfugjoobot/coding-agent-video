# SPEC — Was ist ein Coding Agent?

Ziel: Kolleg:innen (gemischt technisch) verstehen nach gut 15 Minuten jeden Begriff
aus dem Coding-Agent-Umfeld und können ihn im Meeting benutzen.

Format: 1920×1080, 30 fps, deutsch, ~15:02. Ton: Gemini-TTS (Kore), Musik: keine
(bewusst weggelassen — die Stimme trägt; ein Bett könnte später ergänzt werden).

## Erzählform

- Ein durchgehendes Beispiel: der Login-Bug (Ticket #4711) — taucht im Intro auf
  und wird in Kapitel 6 vollständig durchgespielt.
- Die Glossar-Wand wächst als Textur im Hintergrund; in Kapitel 7 wird sie zum
  Bild und zeigt alle 50 Begriffe.
- Jedes Kapitel: Kapitelkarte (2 s) → 4–9 Beats → Statement als Abschluss.

## Kapitel und Beats

| # | Kapitel | Zeit | Kern | Bilder |
|---|---|---|---|---|
| 1 | Einstieg | 0:00–0:36 | Der Satz im Terminal | Terminal mit getipptem Prompt, drei Ergebnis-Checks, Titel |
| 2 | Grundlagen | 0:36–3:23 | Vom nächsten Wort | Wort-Wahrscheinlichkeiten, Training/Inferenz, Token, Parameter, Fine-Tuning, Kontextfenster, Embedding/Vektorsuche, Prompt/System-Prompt, Temperatur, Halluzination/Grounding |
| 3 | Vom Chat zum Agenten | 3:23–6:35 | Werkzeuge | Chatbot-vs-Agent, Tool-Calls, Computer Use, Agentenschleife/Tracing, MCP, A2A, Structured Output, RAG/Reasoning, Guardrails, Prompt Injection |
| 4 | Anatomie | 6:35–9:38 | Innenleben | Repo-Baum/Code-Index, Werkzeug-Chips, AGENTS.md, Plan-Liste, Slash-Commands/Checkpoint, Permission-Gate, Diff, Subagents, Hooks/Skills/Kontextkompression, Evals, PR-Review |
| 5 | Landschaft | 9:38–12:35 | Der Markt | Drei Arbeitsplätze, Claude Code, Codex, Open Source, Copilot, Cursor & Co., Cloud-Agenten, Modell-Markt, Firmen-Checkliste, Agent HQ |
| 6 | Praxis | 12:35–14:28 | Der Login-Bug | Ticket, Aufgaben-Anatomie, Terminal-Durchlauf, gut/vorsichtig, Regressionstests, drei Regeln |
| 7 | Glossar | 14:28–15:02 | Die Wand | volle Glossar-Wand (50), drei Takeaways, Endtitel |

## Ton

- Stimme: Gemini 3.8 Flash TTS, `Kore`, Regieanweisung „warm, klar, ruhig,
  dozentenhaft". Nachbearbeitung: `atempo=0.96`, `loudnorm I=-16 TP=-1.5`.
- Untertitel: 3–6 Wörter pro Gruppe, satzweise Umbrüche, 40 px, 72 px vom Rand.
- Kein Musikbett in dieser Fassung; die Stimme ist die Uhr.

## Bewegung

- Beats: 0.2–0.6 s Fades/Slides, gestaffelt; ein Muster pro Beat, keine Dauerbewegung.
- Diagramme bauen sich auf (Knoten, Listen, Diffs), nie alles gleichzeitig.
- Fortschrittsbalken pro Kapitel zeigt die Position im Film.
