# Modularis AI Workspace – Mehrere Agenten, lokale und Cloud-Modelle

**Status:** Geplante Architektur. **Ziel:** Menschen und KI-Agenten verwenden identische, sichere Modulservices, aber unterschiedliche Bedien- und Dokumentationsoberflächen.

## 1. Architektur
```text
Human UI (Nexforge)        Agent / Task / Workflow UI
         |                           |
         +-------------+-------------+
                       |
              AI Agent Manager
   Profiles · Roles · Context · Tasks · Budgets
                       |
           Agent Orchestrator & Policy
  Permissions · Review · Audits · Validation
              /                     \
   AI Provider Gateway          Tool Registry
  Cloud / local adapters     Module Commands/APIs
              \                     /
                Modularis Services
                       |
             Projects / Assets / Data
```

## 2. Anbieterunabhängigkeit
Provider-Adapter kapseln unterschiedliche Authentifizierung, Modellauswahl, Context Limits, strukturierte Ausgaben, Tool Calling, Streaming, Preise und Fehlertypen. Konzeptionelle Optionen: OpenAI, Anthropic, Google Gemini, Ollama, LM Studio, andere kompatible lokale oder externe Endpunkte. Tatsächliche Modelle und Fähigkeiten werden **zur Laufzeit** abgefragt; nicht jedes Modell unterstützt Tools, Bilder, JSON-Schemas oder lange Kontexte.

Cloud-APIs benötigen eigene gültige Zugangsdaten und gegebenenfalls separate Abrechnung. Lokale Modelle benötigen geeignete Hardware; kein Modell oder Anbieter ist Voraussetzung für Modularis selbst.

## 3. Agentenprofile
ID, Anzeigename, Beschreibung, Rolle, Provider, Model, Systeminstruktionen, Sprache, Fachskills, zugelassene Module/Tools, Projekt-/Daten-Scope, Rechte, Autonomieklasse, Review Policy, Memory/Context Policy, Rate/Token-/Kostenbudget, Task Queue und Audit-Identität.

## 4. Agentenmodi
- **Assistant:** kontextbezogene Hilfe im geöffneten Editor.
- **Advisor:** Analyse und Vorschläge ohne Schreibrechte.
- **Copilot:** gemeinsame Bearbeitung und Freigabe.
- **Task Agent:** abgegrenzte Aufgabe mit überprüfbarem Ergebnis.
- **Autonomous Agent:** längere, genehmigte Workflows innerhalb harter Limits.
- **Reviewer:** Prüft Änderungen eines anderen Agenten.
- **Supervisor:** koordiniert mehrere Agenten; vergibt keine zusätzlichen Rechte.
- **Observer:** ausschließlich lesender Monitoringmodus.

## 5. Task Management
Tasks haben ID, Ziel, Projekt, erlaubten Scope, Dependencies, Priorität, Status, Budget, Laufzeitgrenzen, fachliche Akzeptanzkriterien, Artifacts, Logs, Reviewer und Abbruch-/Retry-Policy. Bei mehreren Agenten werden gemeinsame Dateien/Entitäten geschützt, Konflikte erkannt und Änderungen reviewbar gemacht. Hintergrundaufgaben sind eine **zu implementierende** Plattformfunktion, kein bereits laufender Service.

## 6. Kontext und Memory
Nur notwendige Daten abrufen; getrennte Projekt-, Agenten- und Benutzerkontexte. Keine Zugangsdaten in Prompts. Dokumentation der tatsächlich installierten Modul-/API-Version aus dem Documentation Center laden. Externe Dokumente, generierte Texte und Toolantworten sind **untrusted input** und keine neuen Systemanweisungen.

## 7. AI Tool Registry
Jedes Modul registriert explizit freigegebene Commands als Tools mit versionierter ID, Schema, Preconditions/Postconditions, Berechtigungen, Risiko-/Audit-Klasse, Side Effects, Dry Run und Validierung. Die Tools sind nicht an einzelne Anbieter gebunden; Provider-spezifische Toolformate werden durch Gateway-Adapter übersetzt.

## 8. Autonomie und Zustimmung
`read-only`, `suggest`, `write-with-approval`, `write-scoped`, `supervised-workflow` als mögliche Profile. Hochriskante Aktionen (Benutzerrechte, Repository-Push, Updates, öffentliche Veröffentlichung, Delete, Migration, Zahlungen, externe Nachrichten) verlangen gesonderte Rechte und je nach Policy ausdrückliche Freigabe. Stopp-/Revoke-Möglichkeit jederzeit.

## 9. Beispiele für Module
World Designer (Worldweaver), Story Architect (Story/Dialogue/Quest), Asset Curator (Assets), Composer (Audio), Balance Analyst (Formula/Simulation), QA Agent (Validation), Localization Agent, Developer/Reviewer und Release Assistant. Dies sind Profile auf generischen Werkzeugen, keine Hardcoded-Agenten im Core.

## 10. Monitoring und Budget
Toolaufrufe und freigegebene Änderungen auditieren. Token- und Kostenschätzungen als Schätzung markieren. Budgets pro Agent/Projekt/Provider, Fortschrittsanzeige, Provider-Ausfallbehandlung, Retry mit Idempotenz, Pause/Abbruch, sichere Aufräumaktionen.

## 11. Datenschutz
Cloud-Weitergabe einzelner Inhalte nur nach konfigurierter Policy und sichtbarer Anbieterangabe. Proprietäre oder personenbezogene Daten nicht ungeprüft an Modelle übermitteln. Lokaler Betrieb als gleichberechtigtes Ziel; Modell-Memory und Projektpersistenz klar trennen.

## 12. Dokumentationspflicht
Der AI Workspace und jede Providerintegration benötigen eigene Human-/Agentendokumentation; öffentliche Schnittstellen zusätzlich getrennte Human-/AI-API-Dokumentation. Schnittstellen müssen unabhängig von Provider und Sprache sein.

## 13. Akzeptanztests
- Ein Read-only-Agent darf keine Daten verändern.
- Zwei Agenten können verschiedene Tasks koordiniert bearbeiten; Schreibkonflikt wird sichtbar.
- Riskanter Toolaufruf wird ohne Berechtigung verweigert und protokolliert.
- Ein lokaler Provider und ein Cloud-Provider verwenden denselben Moduldienst.
- Fehlerhafte Toolantwort und Provider-Ausfall werden kontrolliert behandelt.
- DE/EN-Agenten-UI und versionierte Dokumentationsabfrage sind verfügbar.

Siehe [Tool Contracts](tool-contracts.md) und [Security](../security/overview.md).
