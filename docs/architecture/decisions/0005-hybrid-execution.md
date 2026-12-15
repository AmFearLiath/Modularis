# ADR-0005: Hybride Modulausführung und Prozessüberwachung

Status: accepted · 2026-12-15

## Entscheidung
Der Projekteigentümer bestätigt hybride Modulausführung mit auslagerbaren, separat überwachten Prozessen und intelligenter individueller Neustart- und Reset-Steuerung. Vertrauenswürdige performancekritische Module dürfen im nativen Prozess laufen; andere Aufgaben können in Worker-Prozessen oder Sandboxen ausgeführt werden. Gemeinsame versionierte Verträge und Permission Enforcement gelten für alle Modelle.

## Konsequenzen
Ein privilegierter Supervisor-Dienst verwaltet Prozesszustände, Health Checks, Ressourcen, Abhängigkeiten und Recovery. Core enthält nur notwendige Lifecycle-/Capability-Verträge. In-Process-Module sind keine Crash-Isolationsgrenze; ein nativer Prozessabsturz kann den gesamten Host betreffen. Browser nutzen verfügbare Worker-/Sandbox-Fähigkeiten statt vorgetäuschter OS-Prozesskontrolle. Native Runtime darf keine Editorpflicht erhalten.

## Alternativen
Reiner modularer Monolith und vollständige Prozessisolation wurden zugunsten der hybriden Architektur verworfen.

## Validierung und offene Punkte
Crash-Isolation, selektiver Neustart, Hänger, Ressourcenlimits, Supervisor-Ausfall, Transaktions-Recovery und Host-Kompatibilität testen. Konkrete IPC-, Sandbox-, Scheduler- und Watchdog-Technologien bleiben offen. Siehe [Prozessmanagement](../process-supervision.md) für den vorgeschlagenen Detailentwurf.
