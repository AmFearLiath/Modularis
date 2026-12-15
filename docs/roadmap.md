# Modularis – Entwicklungsroadmap

**Stand:** Planungsphase. Keine Meilensteine als technisch abgeschlossen ansehen; Termine werden anhand eines funktionierenden Prototyps festgelegt.

## Phase 0: Verträge und Architektur
- Kernverantwortung und Modul-Lifecycle spezifizieren.
- Modulmanifest, Daten-/API-/Event-/Tool-Schemas, Dependency Resolver festlegen.
- Dokumentationsstandard für Human/AI und beide API-Zielgruppen etablieren.
- i18n, Theme-Tokens, Permissions, Herkunft und Sicherheitsgrenzen definieren.
- ADRs für Stack, Speicher und Hostarchitektur erstellen.
**Abnahme:** Spezifikation und validierbare Referenzverträge.

## Phase 1: Minimaler Modularis Core
- Modul-/Capability-/Service-/Schema-/Command-/Event-Registries.
- Aktivieren/Deaktivieren, Versionsauflösung, Fehlerisolierung, Permissions.
- Projektmanifest, Lockfile und minimale Persistenz.
**Abnahme:** Zwei unabhängige Testmodule funktionieren ohne projektgebundene Sonderlogik.

## Phase 2: Nexforge Foundation
- Editor-Shell, Arbeitsbereiche, Inspector und Module UI Contributions.
- Project, Module, Asset und Data Manager.
- Documentation Center, Localization-Basis, Theme-System, erster Import/Export.
**Abnahme:** Reale Content-Erstellung über dokumentierte UI-/Command-Schnittstellen.

## Phase 3: AI Workspace
- Cloud-/lokale Provider-Adapter, Agentenprofile und Task Queue.
- Tool Registry, Rechte, Audit, Vorschau, Freigabe und Kostenlimits.
**Abnahme:** Agent führt erlaubte Aktion aus; verbotene wird begründet abgewiesen.

## Phase 4: Worldweaver und Kreativmodule
- Terrain/Region/Settlement/Building, deterministische Generatoren, Pipelines.
- Story-/Quest-/Audio-/Item-/Research-Studios nach Bedarf.
- Nur nach Herkunftsprüfung freigegebene Eigenentwicklungen integrieren.
**Abnahme:** Weltgenerierung unabhängig von einer Game-Runtime.

## Phase 5: Betrieb und Veröffentlichung
- GitHub Update Center, Releases, Staging, Backups, Migration, Rollback.
- User Manager, Web/Publishing-Adapter, Doku- und i18n-Qualitätsgates.
**Abnahme:** Schemaänderndes Modulupdate mit funktionierendem Rollback.

## Phase 6: Ökosystem
Umfangreiche Spielmechaniken, Visual Logic, weitere Editoren, Multiplayer, Communities, Templates, Mods und optional Marketplace.

## Alle Phasen
Kein Aufschieben von Sicherheit, Herkunft, Lokalisierung, Dokumentation und Tests.

## Ergänzende Konzeptionsphase: Legacy Integration
Migrationsstandard parallel zur Vertragsplanung ausarbeiten; Pilotmigration erst nach geeigneten Core-/Host-/Storage-/SDK-Verträgen und Herkunftsfreigabe. Siehe [Legacy Integration](architecture/legacy-integration.md).

## Core-Detailplanung
Siehe [Core-Spezifikation](architecture/core-specification.md). Anschließend Game-Engine-Konzeption; Runtime bleibt optional und vom Editor getrennt.

## Engine-Integration
Godot als erste Referenzintegration gemäß [ADR-0008](architecture/decisions/0008-engine-agnostic-godot-first.md). Weitere Adapter erst nach Pilotvalidierung; keine eigene vollständige Engine im initialen Umfang.
