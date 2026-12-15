# Platform Core – technische Spezifikation
Status: Detailentwurf zur Review; keine Implementierung. Ergänzt Core-Grenzen und ADR-0001 bis 0006.

## Ziele und Nichtziele
Minimaler Rust-Kernel, hostneutral, unabhängig von Editor, Game Engine, konkreten Datenbanken, Rendering, KI und Netzwerktransport. TypeScript SDK für Oberflächen. Markenfreie technische IDs gemäß ADR-0003. Native Performance First; keine verpflichtende WebView oder synchrone IPC im Framepfad. Infrastruktur bleibt austauschbar, sicherheitskritische Provider nur vertrauenswürdig.

## Komponenten und Eigentümer
Bootstrap: minimaler Host, Trust-Policy, Manifestprüfung und Startreihenfolge.
Module Registry: immutable Metadaten, Paketversion, Instanzgeneration, Status und Owner.
Service Registry: versionierte Serviceverträge, Scope, Provider, Leases; keine privaten Imports.
Dependency Resolver: Pflicht-/optionale Abhängigkeiten, Versionsbereiche, Capability-Anforderungen, Lockfile; deterministische Auswahl, Zyklus- und Konfliktdiagnose.
Capability Registry: verfügbare Host- und Modul-Fähigkeiten; Fähigkeit ist keine Berechtigung.
Lifecycle Manager: Aktivierung, Drain, Deaktivierung und Recovery-Koordination.
Command Dispatcher: autorisierte, validierte Aufrufe; Event Dispatcher: typisierte Benachrichtigungen.
Schema Registry: versionierte Eingabe-/Ausgabe-/Event-/Datenverträge.
Contribution Registry: deklarative UI-, Tool- und weitere Beiträge; keine UI-Implementierung.
Permission Enforcement: nicht umgehbare Prüfung von Principal, Aktion, Ressource, Scope und Policy.
Host Contracts: minimale I/O-, Clock-, Entropy-, Cancellation- und Ressourcenverträge; konkrete Adapter außerhalb des Kernel.
Diagnostics: strukturierte Fehler und Diagnose-Hooks; Log-Speicher, Telemetrie und Supervisor außerhalb.
Configuration: Bootstrap-Konfiguration minimal; fachliche Konfiguration und Secrets über separate Dienste.

## Bootstrap
Host initialisieren → vertrauenswürdige Bootstrap-Konfiguration lesen → Paketmetadaten und Integrität prüfen → Abhängigkeiten/Capabilities/Lockfile auflösen → Sicherheitsprovider und Infrastruktur in topologischer Reihenfolge starten → Module vorbereiten → atomare Registry-Publikation → Readiness. Fehlende Pflichtdienste blockieren betroffene Funktionen; keine Fail-open-Policy. Recovery-Modus nur mit minimalen vertrauenswürdigen Diensten, keine automatische Datenlöschung. Shutdown in umgekehrter Abhängigkeitsreihenfolge mit Drain und Fristen.

## Identität und Verträge
Stabile sprach- und markenneutrale IDs für Pakete, Services, Commands, Events, Schemas; Paketversion, Vertragsversion, Datenrevision und Instanzgeneration getrennt. Scope mindestens Plattform, Projekt, Session bzw. Runtime-Instanz; Principal und delegierte Rechte explizit. Keine globale mutable Registry für untrusted Code. Registrierungen nur durch Owner oder autorisierte Integrationspakete. Duplikate und inkompatible Versionen ablehnen. Serviceauswahl deterministisch und im Lockfile fixierbar; kein stiller Providerwechsel während einer Operation.

## Lifecycle
Discovered, Verified, Installed, Resolved, Initializing, Active, Draining, Disabled, Failed, MigrationRequired, Uninstalling; Download/Suspend gemäß Modulstandard. Zustandsübergänge validieren, parallel konkurrierende Übergänge serialisieren. Vorbereitung ohne sichtbare Teilregistrierung; Publish atomar, Fehler kompensieren. Deaktivierung sperrt neue Aufrufe, drain/cancel laufende Tasks, löst Subscriptions/Leases/Ressourcen, bewahrt Daten. Abhängige Module vor Provider stoppen oder explizit degradieren. Uninstall trennt Paket und Daten. Native Module nicht beliebig entladbar; Host-Neustart bei Bedarf. Supervisor verwaltet externe Worker gemäß Prozessmanagement; alte Generationen dürfen keine neuen Änderungen committen.

## Commands
Vertrag: ID, Version, Eingabe-/Ausgabeschema, Fehlercodes, benötigte Rechte/Capabilities, Scope, Nebenwirkungen, Idempotenz, Timeout, Cancellation, Preview-Fähigkeit. Envelope: request/correlation ID, Principal, Scope, erwartete Revision, optional Idempotency Key. Dispatch: resolve → validate → authorize → execute → validate result → audit. Mutationen über autorisierte Transaktionsdienste, Revision bei Commit erneut prüfen; keine Wiederholung unklarer externer Effekte. Begrenzte Queues und Backpressure; keine Registry-Locks über fremde Handler oder await halten. In-process typisierte Fast Paths nur innerhalb gleicher Trust-Grenze und mit identischen Sicherheitsinvarianten. Keine generische Serialisierung pro Entity/Frame.

## Events
Versionierter Eventtyp, Producer, Scope, Event-ID, Korrelation, Zeit, optional Revision/Sequenz. Fachliche Commit-Events erst nach erfolgreichem Commit, dauerhafte Zustellung über Infrastruktur-Outbox bei Bedarf. Flüchtige Telemetrie separat, begrenzt und verlusttolerant. Keine globale Totalordnung oder Exactly-once-Garantie; Reihenfolge je definierter Partition, idempotente Consumer, Replay nur bei explizitem Vertrag. Subscriptions autorisieren, filtern, bei Deaktivierung entfernen; Events sind keine impliziten Befehle. Keine Geheimnisse im Payload.

## Sicherheit
Default deny; Principal aus vertrauenswürdiger Host-/Identity-Schicht, nicht aus frei gesetztem Payload. Rechte bei Dispatch und Commit, auch CLI/Agent/IPC. Least privilege, scoped handles, widerrufbare Leases, Trust-Level. Native vertrauenswürdige Module teilen Adressraum und sind keine Sandbox. Untrusted Module isolieren; kein direkter Hostzugriff. Secrets nur über scoped Provider, keine Logs. Auditpflichtige Mutationen bei fehlender Auditfähigkeit verweigern. Policies und Trust-Roots nicht durch beliebige Plugins ersetzbar.

## Konfiguration, Fehler und Diagnose
Typisierte versionierte Konfiguration; dokumentierte Priorität Default → Installation → Projekt → Session, nur zulässige Overrides; Secrets getrennt. Änderungen validieren, Hot Reload nur bei deklarierter Unterstützung. Strukturierte Fehler mit stabilem Code, Kategorie, lokalisierbarem Message-Key, sicheren Details, Korrelation und Retry-Hinweis. Keine Stacktraces/Secrets an untrusted Clients. Health/Readiness getrennt; Metriken und Traces über optionale Provider, Sampling und Framebudget. Supervisor und persistente Audit-/Log-Speicher außerhalb des Kernel.

## SDK und Host-Abstraktion
Rust SDK mit typisierten Contracts, Manifest-/Lifecycle-/Service-/Command-/Event-/Schema-/Capability-Schnittstellen. TypeScript SDK aus gemeinsamen versionierten Vertragsartefakten, kein direkter Zugriff auf interne Rust-Strukturen. Native Rust ABI nicht als stabile Plugin-ABI behandeln. WASM/IPC/Prozessadapter separat evaluieren. Host-Capability-Matrix für Desktop, Browser, Server, CLI; fehlende Fähigkeiten explizit melden. Dokumentationen getrennt DE/EN für Menschen und Agenten, öffentliche APIs zusätzlich getrennte API-Dokumentation. Kompatibilitäts- und Deprecation-Policy vor SDK v1 festlegen.

## P0 Umsetzung und Abnahme
1. Host-Minimalvertrag und Bootstrap ohne UI/Engine.
2. Manifest-/Registry-/Resolver-Prototyp mit zwei unabhängigen Testmodulen.
3. Lifecycle, Permission Enforcement und typisierte Commands/Events.
4. Fehler-/Diagnose-Hooks und kontrollierte Deaktivierung.
5. Native/Browser-Contract-Test, Worker-Recovery-Anbindung und SDK-Generierung.
Tests: deterministische Auflösung, Zyklus, Versionskonflikt, fehlende Capability, Duplicate ID, Aktivierungsrollback, stale Generation, Rechtewiderruf, Cross-Scope-Zugriff, Queue-Überlast, Cancellation, Shutdown, fehlender Auditprovider, Commit/Event-Reihenfolge, keine Secrets, kein Editor/Engine im Minimalbuild. Benchmarks für Dispatch, Startup, Speicher und Framepfad; Budgets erst nach reproduzierbaren Messungen festlegen.
Offen: konkrete Crates, Manifest-Schema, ABI, Transport, Async-Runtime, Persistenzprodukte, genaue Versionspolitik. Keine Implementierung oder Performancegarantie.
