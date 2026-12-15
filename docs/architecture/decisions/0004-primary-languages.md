# ADR-0004: Rust und TypeScript als primäre Programmiersprachen

Status: accepted · 2026-12-15

## Kontext und Entscheidung
Der Projekteigentümer bestätigt Rust und TypeScript als primäre Programmiersprachen. In Verbindung mit ADR-0002 gilt die Ausrichtung Hybrid – Native Performance First. Rust ist die Grundlage für Core, native Runtime, systemnahe Dienste, rechenintensive Module, Server und CLI. TypeScript ist die Grundlage für interaktive Editor- und Weboberflächen sowie geeignete UI-Erweiterungen.

## Architekturfolgen
Die native Game Runtime darf keine verpflichtende Abhängigkeit von Editor, WebView oder JavaScript-UI besitzen. Hostneutrale fachliche Verträge ermöglichen native und browserbasierte Implementierungen. WebAssembly ist ein Kandidat für portable Ausführung und isolierte Erweiterungen; konkrete ABI, Sandbox und Host-Kompatibilität sind zu prüfen. Weitere Sprachen dürfen über versionierte Schnittstellen integriert werden, ohne Pflichtabhängigkeit des Core. ADR-0003 gilt für alle Sprachen und generierten Code.

## Alternativen
C++, C# und TypeScript-only wurden als primäre Grundlage betrachtet; Rust und TypeScript werden wegen der Kombination aus nativer Leistung, Speichersicherheit und UI-Portabilität bevorzugt. Dies ist keine gemessene Performance-Rangfolge.

## Offene Entscheidungen
Tauri, React, Axum, Clap, wgpu, Bevy ECS, Rapier, Datenbanken, Scripting, WASI, Runtime-Profile und Exportadapter bleiben Kandidaten. Keine Bibliothek oder vollständige eigene Game Engine wird durch diesen ADR verbindlich ausgewählt.

## Validierung
Prototypen prüfen native und Browser-Command-Verträge, Host-Capabilities, Paketisolation, Datenrevisionen, UI-IPC, Release-Build ohne Editor, Framezeiten (CPU/GPU, Perzentile), Speicherbedarf und Streaming unter repräsentativen Lasten. Messumgebung und Reproduktionsschritte dokumentieren. Sicherheits-, Lizenz-, Provenance-, Dokumentations- und i18n-Vorgaben bleiben verbindlich.
