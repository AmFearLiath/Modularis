# Entscheidungen und Freigaben

## Beschlossen
Modularis/Nexforge/Worldweaver; eigenständige, modulare, projektunabhängige Plattform; Zero ASHFALL; vollständige Mehrsprachigkeit; getrennte Human-/AI-Moduldokumentation sowie zwei API-Dokumentationsvarianten; mehrere providerunabhängige KI-Agenten mit Tools; GitHub-gestütztes Update-/Rollback-Konzept.

## Entwurf oder offen
Konkrete APIs, SDK-Syntax, Host-/Storage-/Renderer-Technik, Lizenz, Domain/Marken, operative Governance, Veröffentlichungstermine.

## Änderungsprozess
Änderungsantrag → Auswirkungen auf Module/Daten/APIs/i18n/Security/Provenance → ADR bei Architekturentscheidung → Prüfung → Umsetzung inklusive Tests/Dokumentation/Migration → Review.

## Release-Gates
Dokumentierte Herkunft und Lizenz; kompatible Abhängigkeiten; erforderliche Human-/AI-/API-Dokumentation; vollständige initiale DE/EN-Referenzlokalisierung; Tests; sichere Updates und Datenmigration; keine bewusst funktionslosen Features.

## Ergänzung 2026-12-15
Hybride Hostarchitektur akzeptiert: [ADR-0002](../architecture/decisions/0002-hybrid-hosts.md). Core-Grenzen, Transaktionsmodell und Nexforge UX sind ergänzende Entwürfe zur Review.

## Technologieentscheidung 2026-12-15
Rust und TypeScript akzeptiert: [ADR-0004](../architecture/decisions/0004-primary-languages.md). Frameworks und Bibliotheken bleiben offen.

## Modulausführung
Hybrid und selektive Prozessüberwachung akzeptiert: [ADR-0005](../architecture/decisions/0005-hybrid-execution.md).

## Engine-Strategie
Akzeptiert: [ADR-0008](../architecture/decisions/0008-engine-agnostic-godot-first.md), Engine Agnostic · Project Based · Godot First. Konkrete Bindings und Versionen offen.
