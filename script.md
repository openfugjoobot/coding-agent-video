# Was ist ein Coding Agent? — Skript

Sprechertext pro Kapitel. Sätze sind die Caption- und Beat-Einheiten.
Ziel: ~2.100 Wörter, ~15 Minuten. Stand der Tool-Landschaft: Dezember 2026.

## 01 — Hook: Der Satz im Terminal

Stell dir vor, du schreibst einen Satz in ein Terminal.
Der Login-Button reagiert nicht — finde den Fehler und schreib einen Test.
Zehn Minuten später ist der Bug behoben, ein Test ist grün, und ein Pull Request wartet auf dein Review.
Das ist kein Zauber.
Das ist ein Coding Agent.
In den nächsten Minuten bauen wir das Glossar von unten auf: vom Sprachmodell bis zu den Werkzeugen, die heute in Büros laufen.
Wir schauen uns die Begriffe an, die man wirklich braucht — und die Werkzeuge, die es aktuell gibt.
Am Ende verstehst du jeden Begriff, der in einem Meeting dazu fällt.

## 02 — Grundlagen: Vom nächsten Wort

Fangen wir beim Fundament an.
Ein LLM, ein Large Language Model, ist im Kern eine Maschine, die das nächste Wort vorhersagt.
Sie hat Milliarden von Texten gelesen und daraus gelernt, welche Wörter wahrscheinlich aufeinander folgen.
Dieser Lernprozess heißt Training.
Wichtig: Das Wissen hat einen Stichtag.
Was nach dem Training passiert ist, kennt das Modell nicht — dafür braucht es Werkzeuge oder aktuelle Quellen.
Wenn das Modell später deine Frage beantwortet, läuft Inferenz: Es sagt Wort für Wort voraus, was als Nächstes kommt.
Die kleinste Einheit dabei ist ein Token — ein Wort, ein Wortteil oder ein Satzzeichen.
Die Größe eines Modells wird in Parametern gemessen.
Das sind die gelernten Zahlen im Netzwerk, so etwas wie Erfahrung.
Mehr Parameter heißen nicht automatisch besser, aber meistens leistungsfähiger.
Und ein Basismodell lässt sich nachträglich anpassen.
Fine-Tuning heißt: Man trainiert ein fertiges Modell mit eigenen Daten weiter — zum Beispiel mit dem Code einer Firma.
Das macht es spezialisierter, aber auch aufwendiger zu pflegen.
Ein entscheidender Begriff ist das Kontextfenster.
Es ist das Arbeitsgedächtnis des Modells: alles, was es in diesem Moment sehen kann — deine Frage, die Anweisung, der bisherige Chat.
Moderne Modelle schaffen Hunderttausende Token — grob gesagt, mehrere hundert Seiten Text.
Was nicht hineinpasst, existiert für das Modell nicht.
Und selbst was hineinpasst, kann verloren gehen: Wichtiges gehört an den Anfang oder ans Ende.
Verwandt ist das Embedding: ein Text wird zu einem Zahlenvektor, und ähnliche Bedeutungen liegen nah beieinander.
Darauf baut die Vektorsuche in großen Codebasen auf: Stellen mit ähnlicher Bedeutung landen als Treffer im Kontext.
Zwei Regler kommen dazu.
Der Prompt ist die Aufgabe, die du stellst.
Der System-Prompt ist die Rollenanweisung, die vorher gesetzt wird — zum Beispiel: Du bist ein präziser Code-Reviewer.
Und die Temperatur steuert, wie viel Zufall im Spiel ist: niedrig heißt vorhersehbar, hoch heißt kreativ.
Für Code will man fast immer niedrig.
Eine letzte Eigenheit: die Halluzination.
Das Modell erfindet selbstbewusst Dinge, die plausibel klingen — eine Funktion, die es nicht gibt, eine Bibliothek, die nie existierte.
Es lügt nicht, es sagt Wahrscheinliches voraus.
Deshalb prüft man, was ein Modell behauptet.
Und im Agenten übernimmt das Grounding: Antworten werden an echte Quellen gebunden — Dateien, Tests, Dokumentation.

## 03 — Vom Chat zum Agenten

Ein Chatbot ist ein Berater am Telefon.
Er kann dir erklären, wie du den Bug findest — aber er kann ihn nicht selbst beheben.
Der Unterschied zum Agenten ist der Zugriff auf Werkzeuge.
Tool Use, auch Function Calling genannt: Das Modell bekommt eine Liste von Werkzeugen — Datei lesen, Befehl ausführen, im Web suchen — und darf sie aufrufen.
Es sagt nicht: Hier ist der Code.
Es sagt: Führe diesen Befehl aus.
Das Programm führt ihn aus und gibt das Ergebnis zurück.
Manche Agenten steuern sogar den Bildschirm — Maus, Tastatur, Browser.
Das nennt man Computer Use.
Damit entsteht die Agentenschleife: planen, Werkzeug wählen, ausführen, Ergebnis beobachten, neu planen.
So lange, bis die Aufgabe erledigt ist oder das Modell aufgibt.
Jeder Schritt landet in einem Trace — Tracing macht den Agenten nachvollziehbar.
Ein Agent ist also ein LLM plus Werkzeuge plus eine Schleife plus ein Ziel.
Der Unterschied zum Workflow: Ein Workflow folgt festen Schritten, ein Agent entscheidet selbst, welchen Schritt er als Nächstes geht.
Deshalb ist ein Agent flexibler — und schwerer vorherzusagen.
Für die Werkzeuge gibt es inzwischen einen Standard: MCP, das Model Context Protocol.
Statt jede Anbindung einzeln zu bauen, beschreibt ein MCP-Server seine Fähigkeiten — zum Beispiel Fahrplandaten, Kennzahlen oder Tickets — und jeder Agent, der MCP spricht, kann sie nutzen.
Es ist so etwas wie USB für KI-Werkzeuge.
Und damit Agenten zusammenarbeiten, gibt es Agent-to-Agent, kurz A2A — sie geben sich gegenseitig Aufgaben weiter.
Aus vielen Spezialisten wird so ein Team.
Und noch ein Begriff: Structured Output.
Statt freiem Text kann das Modell ein festes Format liefern — zum Beispiel JSON mit den Feldern Datei, Zeile und Änderung.
Das macht Agenten zuverlässig: Das Programm weiß genau, was es bekommt.
Verwandt dazu ist RAG, Retrieval Augmented Generation.
Bevor das Modell antwortet, sucht es passende Stellen in einer Wissensquelle — bei Code ist das Repository selbst.
Es rät also weniger aus dem Gedächtnis und arbeitet mit dem, was wirklich im Projekt steht.
Und Reasoning: das Modell denkt erst nach, bevor es handelt.
Damit ein Agent in einer Firma laufen darf, braucht es außerdem Guardrails: feste Grenzen, die nicht überschritten werden — und oft einen Menschen, der freigibt.
Human in the loop nennt man das.
Die Kehrseite: Prompt Injection.
Versteckte Anweisungen in einer Datei oder Webseite können den Agenten Dinge tun lassen, die niemand wollte.
Genau dafür gibt es Guardrails und Review.
Kurz gesagt: Der Chatbot redet.
Der Agent handelt.

## 04 — Anatomie: Innenleben eines Coding Agent

Jetzt wird es konkret: Was braucht ein Agent, um wirklich Code zu ändern?
Zuerst Kontext.
Ein Coding Agent muss verstehen, wie dein Repository aufgebaut ist.
Er liest Dateien, durchsucht den Code — oft über einen Code-Index, der das Projekt vorab erschließt.
Guter Kontext ist die halbe Miete.
Die meisten schlechten Ergebnisse kommen von falschem oder fehlendem Kontext.
Dann die Werkzeuge: Dateien lesen und schreiben, die Shell benutzen, Tests starten, Git bedienen.
Der Agent arbeitet wie ein Kollege am selben Rechner — nur schneller und ohne Kaffeepause.
Damit er weiß, wie bei euch gearbeitet wird, liest er Projektanweisungen: eine AGENTS-Datei oder eine CLAUDE-Datei.
Dort steht: Welche Befehle starten die Tests?
Welcher Stil gilt?
Was darf er nicht anfassen?
Bevor er schreibt, plant er oft.
Der Plan-Modus ist ein eigener Schritt: erst analysieren, dann Änderungen vorschlagen, dann umsetzen.
Im Plan-Modus ändert er nichts, bevor du den Plan freigibst.
Das ist der Moment, in dem du eingreifen kannst, bevor Code entsteht.
Für wiederkehrende Abläufe gibt es Slash-Commands: /fix, /review, /test — ein Wort, ein Ablauf.
Und bevor er schreibt, setzt er einen Checkpoint: einen Stand, zu dem man jederzeit zurück kann.
Sicherheit ist ein eigenes Kapitel: Sandbox und Permissions.
Der Agent darf nicht einfach alles.
Man legt fest, welche Befehle ohne Nachfrage laufen, welche bestätigt werden müssen und was gar nicht geht.
Standardmäßig kein Netz, keine Secrets, und Schreiben nur nach Freigabe.
Gerade in Firmen ist das der wichtigste Hebel.
Wenn der Agent ändert, sieht er nicht deine Datei, sondern einen Diff: Zeile für Zeile, was hinzukommt und was verschwindet.
Ein Diff ist die Sprache, in der man Agentenarbeit prüft.
Und weil eine Aufgabe groß werden kann, gibt es Subagents: kleine Helfer mit eigenem Kontext, die Teilaufgaben übernehmen.
Der Hauptagent behält den Überblick.
Dazu kommen Hooks und Skills: feste Regeln und wiederverwendbare Fähigkeiten, die ein Team dem Agenten mitgibt.
Ein Skill sagt dem Agenten zum Beispiel, wie euer Lint-Stil aussieht — einmal beschrieben, immer angewendet.
Und wenn der Kontext voll wird, komprimiert der Agent ältere Schritte — Kontextkompression.
Ob der Agent wirklich besser wird, misst man mit Evals: einer Sammlung von Testaufgaben, die er regelmäßig bestehen muss.
Nur so merkt man, ob ein neues Modell oder ein neuer Prompt wirklich hilft.
Am Ende steht der Pull Request: das Review-Gate.
Nichts landet im Hauptzweig, ohne dass ein Mensch den Diff gesehen hat.
Das ist die Anatomie: Kontext, Werkzeuge, Anweisungen, Plan, Berechtigungen, Diff, Tests, Subagents.

## 05 — Landschaft: Der Markt

Und jetzt der Markt.
Stand Dezember 2026 — die Landschaft ändert sich schnell, also nimm das als Momentaufnahme.
Man kann Coding Agents nach ihrem Arbeitsplatz sortieren.
Da sind zuerst die Terminal-Agenten.
Claude Code von Anthropic ist der bekannteste: Er läuft im Terminal, in der IDE, im Browser und auf dem Handy, liest die CLAUDE-Datei und bringt Subagents, Hooks und MCP mit.
OpenAI Codex ist der direkte Konkurrent: CLI, IDE-Erweiterung und Cloud, mit AGENTS-Datei und einer Sandbox, die standardmäßig kein Netz hat.
OpenCode ist die Open-Source-Alternative: MIT-Lizenz, über siebzig Modellanbieter, Terminal, Desktop und Web.
Aider ist der Klassiker für schlanke, git-zentrierte Arbeit.
Und Gemini CLI bringt Googles Modelle ins Terminal.
Dann die IDE-Agenten.
GitHub Copilot sitzt in fast jeder IDE — VS Code, JetBrains, Visual Studio, Xcode — und kann heute mehr als Autocomplete: Chat, Agent Mode, ein Coding Agent auf GitHub, der aus einem Issue einen Pull Request macht.
Cursor ist ein eigener Editor, um die KI herum gebaut: Er indiziert das ganze Repository und lässt dich viele Modelle wählen.
Windsurf und Cline gehen in eine ähnliche Richtung; Cline ist dabei Open Source.
Und dann die Cloud- oder Background-Agenten.
Sie laufen nicht auf deinem Rechner, sondern in einer virtuellen Maschine.
Du gibst eine Aufgabe ab, machst Feierabend, und am nächsten Morgen liegt ein Pull Request da.
Devin war der Pionier, GitHub Copilot und Codex Cloud sind die großen Anbieter, Jules ist Googles Variante.
Dazu kommen neue Namen wie Amp und Kiro — die Szene bleibt in Bewegung.
Und die Modelle dahinter sind selbst ein Markt: Claude, GPT, Gemini, Grok, offene Modelle.
Der Agent ist die Hülle, das Modell ist der Motor — und man kann oft beides unabhängig wählen.
Für Firmen zählen drei Dinge: Wo laufen die Daten?
Welche Modelle sind erlaubt?
Und was kostet es?
Die meisten Anbieter haben Firmenpläne mit Zero Data Retention — prüft das, bevor ihr Code durch einen Agenten schickt.
Abo oder API ist auch eine Frage: Abos sind planbar, bei der API zahlt man pro Token.
Und GitHub hat mit Agent HQ angefangen, fremde Agenten in Copilot zu integrieren — Claude und Codex direkt in GitHub.
Was heißt das für dich?
Es gibt nicht den besten Agenten.
Es gibt den, der zu deinem Arbeitsplatz passt: Terminal, Editor oder Cloud.
Und oft sind es zwei: einer fürs schnelle Tippen, einer für die großen Aufgaben.

## 06 — Praxis: Der Login-Bug

Kommen wir zurück zum Login-Button.
So sieht die Arbeit in der Praxis aus.
Du öffnest das Ticket und formulierst die Aufgabe: Der Login-Button reagiert nicht.
Reproduziere mit dem Login-Test, finde die Ursache, behebe sie und lass alle Tests laufen.
Wichtig: Kontext mitgeben — Datei, Fehlermeldung, Erwartung.
Am besten wie ein Ticket: Ausgangslage, gewünschtes Ergebnis, Definition of Done.
Wie formuliert man das gut?
Drei Zutaten: ein klarer Ist-Zustand, ein prüfbares Soll, und die Grenzen — was nicht geändert werden darf.
Je präziser die Aufgabe, desto weniger muss der Agent raten.
Der Agent liest den Test, führt ihn aus, sieht ihn rot.
Er durchsucht den Code und findet den Event-Handler, der am falschen Element hängt.
Er ändert eine Zeile.
Test grün.
Er zeigt den Diff.
Du liest ihn, nickst, und der Pull Request geht raus.
Wo das gut funktioniert: Boilerplate, Tests schreiben, Refactorings, klar reproduzierbare Bugs, Migrationen.
Gerade deshalb sind Regressionstests das Sicherheitsnetz: Sie decken ab, was schon funktioniert hat — und was der Agent nicht kaputt machen darf.
Wo du vorsichtig sein musst: Architekturentscheidungen, Sicherheitscode, unklare Anforderungen.
Ein Agent optimiert auf Tests grün, nicht auf richtiges Produkt.
Drei Regeln, die den Unterschied machen.
Kleine Aufgaben statt: bau mir die App.
Tests als Sicherheitsnetz.
Und immer den Diff lesen.
Der Agent ist ein Kollege, kein Orakel.
Am Anfang nimmt man kleine, gut testbare Aufgaben — mit der Zeit wächst das Vertrauen, und die Aufgaben dürfen größer werden.

## 07 — Glossar: Die Wand

Und damit schließt sich der Kreis.
Die Glossar-Wand ist voll: vom Token bis zum Pull Request.
Drei Dinge nimmst du mit.
Erstens: Ein Agent ist ein Sprachmodell mit Werkzeugen und einer Schleife — nicht mehr, nicht weniger.
Zweitens: Kontext und Review entscheiden über die Qualität, nicht das Modell allein.
Drittens: Fang klein an.
Eine Aufgabe, ein Test, ein Pull Request.
Dann ist der Coding Agent kein Mysterium mehr, sondern ein Werkzeug — und ein ziemlich gutes.
