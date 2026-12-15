# Daten, Schemas und API-Verträge

## Datenklassen
- **Platform:** Benutzer, Registries, Module, Systemeinstellungen.
- **Project:** Manifest, ausgewählte Module, Versions-Lockfile, Sprache, Theme.
- **Content:** Assets, Welten, Storys, Items, NPCs, Quests und andere Definitionsdaten.
- **Runtime:** Laufender Zustand und Simulation.
- **Savegame:** Versionierter persistierter Laufzeitzustand; vom Content getrennt.
- **Documentation:** Human-/Agent-/API-Dokumentation, Metadaten.
- **Audit:** Änderungen, Autoren/Agenten, Genehmigungen und Ergebnisse.

## Identität und Referenzen
Stabile, namespacierte, sprachneutrale IDs. Anzeigenamen sind niemals technische Referenzen. Daten tragen Schema-ID/-Version, Entity-ID, Herkunft, Veröffentlichungsstatus und notwendige Abhängigkeitsreferenzen.

## API-Arten
- **Service:** interne registrierte, versionierte Schnittstellen.
- **Command:** kontrollierte und berechtigungsgeprüfte Änderungen.
- **Event:** typisierte Ereignisse.
- **Public API (optional):** HTTP/RPC/WebSocket über Provider/Host-Adapter.
- **AI Tool:** maschinenlesbarer Vertrag, z. B. via JSON Schema/MCP-Adapter.

## Pflichtfelder einer API-Operation
ID, Version, Zweck, Eingaben, Ausgaben, Berechtigungen, Preconditions, Postconditions, Seiteneffekte, Idempotenz, Timeout, Audit-Klassifikation, Fehlercodes, Testfälle und Dokumentationslinks.

## Schreibvorgänge
Dry-Run/Preview wo sinnvoll, Änderungen als nachvollziehbare Operation, Konfliktbehandlung, Transaktions-/Undo-Semantik, konsistenter Fehlerfall. Import-/Savegame- und Update-Operationen benötigen explizite Migrations-/Backupstrategie.

## Veröffentlichung
`draft`, `review`, `approved`, `published`, `archived` sind vorgeschlagene Contentzustände. Wiki-/Webmodule dürfen nur dafür autorisierte veröffentlichte Inhalte ausgeben.

## Versionsbindung
Projektdatei nennt gewünschte Capabilities; ein Lockfile fixiert konkrete Versionen, Quelle und Artefakt-Hash. Änderungen werden per Dependency-Resolver geplant statt unkontrolliert ausgeführt.

## Offene Technikentscheidungen
Transportprotokolle, Schema-Draft, Persistenzbackend, Transaktionsmodell, Concurrency und Offline-Synchronisation werden per ADR fixiert.

## Transaktionsmodell
Der ergänzende [Architekturentwurf](transactions.md) konkretisiert Revisionen, Change Sets, Konflikte, Undo und Recovery.

## DB First
Die autoritative strukturierte Projektdatenhaltung folgt [ADR-0006](decisions/0006-db-first-storage.md). Dateien bleiben ergänzende Speicher- und Austauschressourcen.
