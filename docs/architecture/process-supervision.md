# Intelligentes Prozessmanagement

Status: Detailentwurf zur Review; Grundentscheidung gemäß ADR-0005 akzeptiert.

## Rollen und Verträge
Core verwaltet Modulidentität, Lifecycle, Capabilities und Berechtigungen. Supervisor ist ein privilegierter Infrastrukturservice; Host-Adapter liefern Prozess-, Worker- und Ressourcenfunktionen. Module deklarieren Ausführungsmodell, Trust-Level, benötigte Capabilities, Abhängigkeiten, Health-Probes, Ressourcenbudget, Shutdown-Frist, Recovery-Policy und Checkpoint-Fähigkeit. Keine beliebigen Prozessrechte für Plugins. Prozessinstanz-ID, Modul-ID, Generation, Task-ID und Projekt-Scope getrennt führen.

## Ausführungsmodelle
Native In-Process-Module für vertrauenswürdige zeitkritische Funktionen; separate Worker für lange, fehleranfällige oder ressourcenintensive Aufgaben; Sandboxen für eingeschränkte Erweiterungen. Native Module können nur bei explizit unterstütztem Lifecycle sicher reinitialisiert werden, nicht generell nach Speicherfehlern. Browser-Worker haben andere Kontrollmöglichkeiten als OS-Prozesse. IPC und Shared Memory nur über autorisierte, versionierte Verträge; keine unkontrollierten gemeinsamen Schreibbereiche.

## Zustände und Überwachung
Created → Starting → Ready → Running → Draining → Stopped; zusätzlich Degraded, Unresponsive, Failed, Recovering, Quarantined. Readiness und Liveness unterscheiden. Heartbeats, Task-Fortschritt und Ressourcenmetriken kombinieren; lange legitime Berechnungen nicht allein wegen fehlendem Fortschritt töten. CPU/RAM/GPU-Metriken nur soweit Host unterstützt. Regelbasierte Policies mit optionaler KI-Diagnose, keine KI-Pflicht.

## Recovery
Fehler klassifizieren, betroffene Tasks und Abhängigkeiten ermitteln, neue Aufträge sperren, laufende Arbeit kontrolliert stoppen, soweit möglich konsistenten Checkpoint sichern. Neustart mit neuer Instanzgeneration; alte Nachrichten und Leases verwerfen. Reset unterscheidet flüchtigen Zustand, Cache und persistenten Projektzustand; letzterer nur als explizit autorisierte Transaktion mit Vorschau und Backup. Wiederaufnahme nur bei kompatiblen Checkpoints und idempotenten Tasks. Unklaren Commit anhand dauerhaftem Operationsjournal prüfen; keine blinde Wiederholung externer Effekte. Exponentieller Backoff, Jitter, Retry-Budget und Circuit Breaker verhindern Restart-Schleifen. Nach Budgeterschöpfung Quarantäne und Benachrichtigung. Abhängige Dienste gezielt pausieren oder degradieren; keine pauschalen Kaskadenneustarts.

## Scheduling und Ressourcen
Prioritäten für interaktive Arbeit, Runtime-Framebudget, Hintergrundaufgaben und Batch-Jobs. Begrenzte Queues, Backpressure, faire Zuteilung und Abbruch. Harte Limits nur bei Host-Unterstützung; sonst kooperative Budgets und transparente Degradation. Echtzeitpfade nicht durch synchrone IPC oder Monitoring blockieren. Telemetrie abtasten und aggregieren; sensible Daten redigieren.

## Supervisor-Ausfall
Externer Host-Watchdog bzw. Betriebssystem-Service-Manager überwacht Supervisor, soweit verfügbar. Supervisor rekonstruiert Zustand aus Journal und verifizierten Prozessidentitäten; keine fremden Prozesse anhand wiederverwendeter PID beenden. Split-Brain durch Instanz-Leases/Fencing verhindern. Kein Versprechen unterbrechungsfreier Wiederherstellung bei Host-Ausfall.

## Bedienung und Sicherheit
Prozessmonitor als optionale Editor-Contribution und CLI/Agent-Commands mit denselben Berechtigungen. Status, Ressourcen, Abhängigkeiten, Logs, letzte Fehler und Recovery-Historie anzeigen. Start, Pause (wenn unterstützt), Drain, Stop, Restart, Reset und Quarantäne-Aufhebung mit Scope und Auswirkungen. Destruktive Aktionen benötigen Freigabe. Audit und Secret-Redaktion verpflichtend. Keine globalen OS-Prozessrechte für Agenten.

## Abnahme
Worker-Crash ohne Editorabsturz; Hänger und legitimer Langläufer; Neustart eines Workers ohne unbeteiligte Prozesse; Retry-Sturm begrenzen; Checkpoint-Wiederaufnahme; Crash vor/nach Commit; stale IPC abweisen; Supervisor-Neustart; PID-Reuse; Ressourcenerschöpfung; fehlende Host-Capability; unautorisierter Reset; native Crash-Grenze dokumentieren; Runtime-Framezeiten mit/ohne Monitoring messen. Konkrete Technologien und Grenzwerte folgen nach Prototypen.
