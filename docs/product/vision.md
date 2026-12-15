# Modularis – Produktvision und verbindliche Grundsätze

## Identität
**Modularis** = technologische Plattform und Dachmarke. **Nexforge** = integrierte Entwicklungsumgebung. **Worldweaver** = modulares Worldbuilding-System. Claim: *One foundation. Infinite worlds.* Marken- und Domainverfügbarkeit sind noch nicht geprüft.

## Ziel
Eine genreunabhängige Plattform für Spiele, Simulationen, interaktive Umgebungen und Worldbuilding. Entwickler stellen benötigte Systeme aus separaten Modulen zusammen; Projekte bleiben unabhängig von der Engine und können eigene Inhalte, Regeln und Themes definieren. Menschen und autorisierte KI-Agenten arbeiten mit denselben Daten und Werkzeugen.

## Verbindliche Prinzipien
- **Modular First:** Gameplay, Runtime, Editoren, Manager, Importformate, Generatoren, Provider und Webintegration als Module.
- **Small Core:** Lifecycle, Registries, Interfaces, Events, Permission Hooks, Schema-/Capability-Aushandlung.
- **Game Independent:** Kein Vaelith- oder sonstiger projektspezifischer Code in generischen Teilen.
- **Data Driven First:** Spielmechaniken, Regeln, Balance, Freischaltungen, Inhalte und UIs konfigurierbar.
- **Editor First:** Vollwertige Tools mit einheitlichen Arbeitsbereichen und kontrollierten Schnittstellen.
- **Documentation First:** Je Modul Human-/AI-Doku und, bei öffentlicher API, getrennte Human-/AI-API-Doku.
- **AI Native:** Mehrere lokale oder Cloud-Agenten, Provider-Adapter, Tools, Tasks, Audits und Freigaben.
- **Multilingual First:** UI, Spielinhalte, Web, Dokumentation, API-Beschreibungen, Fehlermeldungen, Agenten.
- **Theme Independent:** Darstellung getrennt von Logik.
- **Versioned & Update Ready:** GitHub-Releases, Dependency Resolver, Staging, Backups und Rollback.
- **Security & Provenance First:** Default Deny, minimale Rechte, vollständige Herkunftsprüfung.
- **Zero ASHFALL:** Keine Übernahme ursprünglicher ASHFALL-Bestandteile.
- **No Fake Functionality:** Geplante und implementierte Funktionen auseinanderhalten.

## Zielgruppen
Solo-Entwickler, Teams, Designer, Autoren, Komponisten, Mod-/Plugin-/Theme-Entwickler, Worldbuilder, Übersetzer und unterstützende KI-Agenten.

## Geplante Produktfähigkeiten
Projektverwaltung, Modulmanager, optionaler 2D-/3D-Runtime-Stack, Weltenbau, 3D-/Gebäude-/Audio-/Animation-/Item-/Story-/Quest-/Research-Studios, User Manager, Import/Export, Savegame-Migration, Web-/CMS-/Wiki-Funktionen, AI Workspace, Update- und Publishing Center.

## Nichtziele der ersten Version
Keine eigene Low-Level-GPU- oder Physik-Engine als Selbstzweck. Keine garantierte universelle Kompatibilität mit Fremdformaten. Keine unbeaufsichtigten Agenten mit unbegrenzten Rechten. Keine unüberprüfte Codeübernahme von anderen Projekten. Kein Marketplace-/Multiplayer-Releaseversprechen ohne nachgewiesene Implementation.

## Nachweisbares erstes Erfolgskriterium
Zwei voneinander unabhängige Module mit vollständigen Docs, Versions-/Permission- und DE/EN-Verträgen werden in einem realen Projekt installiert, verwendet, deaktiviert und getestet. Ein zweites Spielgenre benötigt keine Änderung des Core.

## Status
Dies ist eine beschlossene Vision. Technologieentscheidungen, genaue APIs und Realisierung folgen in nachvollziehbaren ADRs und Testprototypen.
