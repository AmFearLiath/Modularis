# Vorlagen und Abnahme für neue Modularis-Module

Diese Checkliste ist bei **jedem Modul** anzuwenden. Sie ersetzt nicht die [ausführliche Dokumentationsnorm](../documentation/standard.md).

## Human Documentation (DE und EN separat)
1. Zweck, Grenzen, Version, Installation, Deinstallation.
2. Voraussetzungen, Abhängigkeiten und benötigte Rechte.
3. UI-Einstieg, Navigation, Konfiguration und wichtige Workflows.
4. Vollständige Funktionsreferenz, Beispiele, Screenshots falls hilfreich.
5. Integration mit anderen Modulen; fehlende optionale Module.
6. Import/Export, Datenhaltung und Migration.
7. Fehlerbehebung, FAQ, bekannte Limitierungen, Changelog.
8. Barrierefreiheit, Datenschutz und Sicherheit.

## AI Documentation (DE und EN separat)
1. Modulidentität, Contract-Version, Capabilities und Grenzen.
2. Welche Tools sind tatsächlich installiert und verfügbar?
3. Inputs/Outputs und Datenstrukturen mit stabilen IDs.
4. Preconditions, Postconditions, Side Effects, Fehlercodes.
5. Permissions, Risiko-/Freigabeklassen, Idempotenz, Limits.
6. Vollständige, sichere Workflows: inspect → plan → preview → validate → commit → verify.
7. Antipatterns, Wiederherstellung und automatische Validierung.
8. Beispiele für Erfolg, Ablehnung, Konflikt und Modul-Abwesenheit.

## Wenn öffentliche API existiert: Human API Docs
Authentifizierung, Basis-URL/Service-ID, Methoden/Events, Versionen, Parameter, Antwortformate, Fehler, Rate Limits, Beispiele, Migration, Deprecation und Security.

## Wenn öffentliche API existiert: AI API Docs
Maschinenlesbarer Operationsindex, JSON Schema/OpenAPI/AsyncAPI oder passender Vertrag, genaue Field-Constraints, notwendige Berechtigungen, Fehler-/Retry-Regeln, Tool-Aufrufsequenzen, Seiteneffekte, Approval, Audit und Verifikation.

## Paket- und Qualitätsnachweise
- Modulmanifest, CHANGELOG, Lizenz/Herkunft.
- DE/EN-Referenzübersetzungen und zusätzliche Locale-Fallbacks.
- Unit-, Integrations-, Security- und Missing-Dependency-Tests.
- Daten-/Schema-Migration und Backup-/Rollback-Plan.
- Release-Check gegen tatsächlichen Code: keine Phantomfunktionen.
- Docs müssen zur installierten Modul-/API-Version passen.

## Zuständigkeit
Module Owner schreibt/überarbeitet die Dokumentation gleichzeitig mit der Funktion. Reviewer prüft beide Zielgruppen und beide Sprachen. CI prüft die formal automatisierbaren Aspekte. Keine Freigabe mit fehlender Pflichtdokumentation.
