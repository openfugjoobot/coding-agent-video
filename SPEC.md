# SPEC — Was ist ein Coding Agent?

Ziel: Kolleg:innen (gemischt technisch) verstehen nach 13 Minuten jeden Begriff
aus dem Coding-Agent-Umfeld und können ihn im Meeting benutzen.

Format: 1920×1080, 30 fps, deutsch, ~13:12. Ton: Gemini-TTS (Kore), Musik: keine
(bewusst weggelassen — die Stimme trägt; ein Bett könnte später ergänzt werden).

## Erzählform

- Ein durchgehendes Beispiel: der Login-Bug (Ticket #4711) — taucht im Intro auf
  und wird in Kapitel 6 vollständig durchgespielt.
- Die Glossar-Wand wächst als Textur im Hintergrund; in Kapitel 7 wird sie zum
  Bild und zeigt alle 31 Begriffe.
- Jedes Kapitel: Kapitelkarte (2 s) → 4–9 Beats → Statement als Abschluss.

## Kapitel und Beats

| # | Kapitel | Zeit | Kern | Bilder |
|---|---|---|---|---|
| 1 | Einstieg | 0:00–0:36 | Der Satz im Terminal | Terminal mit getipptem Prompt, drei Ergebnis-Checks, Titel |
| 2 | Grundlagen | 0:36–2:53 | Vom nächsten Wort | Wort-Wahrscheinlichkeiten, Training/Inferenz, Token, Parameter, Kontextfenster, Embedding, Prompt/System-Prompt, Temperatur, Halluzination |
| 3 | Vom Chat zum Agenten | 2:53–5:11 | Werkzeuge | Chatbot-vs-Agent, Tool-Calls, Agentenschleife, MCP-Hub, Structured Output, RAG/Reasoning, Guardrails |
| 4 | Anatomie | 5:11–7:33 | Innenleben | Repo-Baum, Werkzeug-Chips, AGENTS.md, Plan-Liste, Permission-Gate, Diff, Subagents, Hooks/Skills, PR-Review |
| 5 | Landschaft | 7:33–10:30 | Der Markt | Drei Arbeitsplätze, Claude Code, Codex, Open Source, Copilot, Cursor & Co., Cloud-Agenten, Modell-Markt, Firmen-Checkliste, Agent HQ |
| 6 | Praxis | 10:30–12:12 | Der Login-Bug | Ticket, Aufgaben-Anatomie, Terminal-Durchlauf, gut/vorsichtig, drei Regeln |
| 7 | Glossar | 12:12–12:46 | Die Wand | volle Glossar-Wand, drei Takeaways, Endtitel |

## Ton

- Stimme: Gemini 3.8 Flash TTS, `Kore`, Regieanweisung „warm, klar, ruhig,
  dozentenhaft". Nachbearbeitung: `atempo=0.96`, `loudnorm I=-16 TP=-1.5`.
- Untertitel: 3–6 Wörter pro Gruppe, satzweise Umbrüche, 40 px, 72 px vom Rand.
- Kein Musikbett in dieser Fassung; die Stimme ist die Uhr.

## Bewegung

- Beats: 0.2–0.6 s Fades/Slides, gestaffelt; ein Muster pro Beat, keine Dauerbewegung.
- Diagramme bauen sich auf (Knoten, Listen, Diffs), nie alles gleichzeitig.
- Fortschrittsbalken pro Kapitel zeigt die Position im Film.
