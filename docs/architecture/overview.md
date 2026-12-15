# Modularis – Technische Gesamtarchitektur

## Schichten
```text
Spielprojekte / Inhalte / Konfiguration / Content Packs
                     |
         +-----------+-----------+
         |                       |
      NEXFORGE                WORLDWEAVER
  Editor-/Manager-Module    Welt-/Generator-Module
         +-----------+-----------+
                     |
    Services · Events · Commands · Schemas
        Capability- und UI-Registries
                     |
                MODULARIS CORE
 Module Lifecycle · Dependencies · Permissions
 Localization Hooks · Provenance · Error Contracts
                     |
             optionale Module
 Runtime · Rendering · Physics · Audio · Storage
 Network · AI Provider · Web · Import/Export
```

## Minimale Core-Aufgaben
1. **Module Registry:** Paket, Version, Installation, Herkunft, Status.
2. **Dependency Resolver:** erforderliche/optionale Capabilities und Versionsbereiche.
3. **Lifecycle:** install → validate → initialize → activate → suspend/deactivate → uninstall; idempotente Übergänge und Fehlerbehandlung.
4. **Service Registry:** versionierte öffentliche Dienstleistungen statt direkter interner Importe.
5. **Event Bus:** typisierte Events, dokumentierte Fehler- und Reihenfolge-Semantik.
6. **Schema Registry:** Datenverträge und Migrationen.
7. **Command/Tool Registry:** einheitliche Zugänge für UI, Automatisierung und Agenten.
8. **Permission Enforcement:** Rechte, Identität, Projekt- und Ressourcen-Scope.
9. **Contribution Registry:** Editoransichten, Inspectors, Menüs, Generatorstufen, Themes.
10. **i18n/Provenance Hooks:** Übersetzungs- und Herkunftsmetadaten.

## Modulkategorien
- Runtime, Gameplay, Editor, Generator, Provider, Platform, Integration.
- Eigenständige Editor-/Generator-Nutzung ohne Game-Runtime muss möglich sein.
- Größere Module dürfen interne Submodule besitzen; jedes öffentlich installierbare Paket hat einen eigenständigen Manifest- und Dokumentationsvertrag.

## Kopplung
Kein Zugriff auf private Dateien fremder Module. Integrationen nur über explizite, versionierte Capabilities, Events, Schemas und Services. Fehlt ein optionales Modul, darf die Kernfunktion anderer Module nicht automatisch ausfallen.

## Datenführung
Eine definierte Quelle je Entität/Schema. Runtime, Editor, Web und AI greifen über berechtigungsgeprüfte Services auf Daten zu. Savegames sind vom Projektcontent getrennt. Veröffentlichungsfilter verhindern Spoiler.

## Hosts
Browser, Desktop, Headless-CLI, Server und Web können später durch Host-Adapter unterstützt werden. Die konkrete Priorisierung, Programmiersprache, Renderingbibliothek und Datenbank sind noch keine abgeschlossenen Architekturentscheidungen.

## Architekturtests
- Ein Worldweaver-Generator funktioniert ohne Spielruntime.
- Module lassen sich ohne direkte Sourcecode-Änderung anderer Module entfernen.
- Ein Agent nutzt dieselbe validierte Operation wie die UI.
- Inkompatible Versionen werden vor Aktivierung gemeldet.
- Ein Projekt einer anderen Genreklasse funktioniert auf demselben Core.

## Vertiefung
Die hybride Hostarchitektur ist gemäß [ADR-0002](decisions/0002-hybrid-hosts.md) beschlossen. Die konkrete Hostpriorisierung bleibt offen. Siehe [Core-Grenzen](core-boundaries.md) und [Transaktionsmodell](transactions.md) für die ergänzenden Entwürfe.

## Engine-Strategie
[ADR-0008](decisions/0008-engine-agnostic-godot-first.md) legt Engine Agnostic · Project Based · Godot First fest. Eigene vollständige Engine ist kein initiales Ziel; optionale Runtime-Komponenten ergänzen bestehende Engines.
