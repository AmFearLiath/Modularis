# ADR-0007: Engine-Auswahl auf Projektebene

Status: accepted · 2026-12-15 (Projekt-Scope); konkrete Engine-Strategie und Adapterpriorität bleiben separat zu bestätigen.

## Entscheidung
Die Game Engine wird pro Spielprojekt ausgewählt, nicht pro Gameplay-Modul. Ein Spielprojekt besitzt genau einen aktiven Engine-Kontext mit Adapter-ID, kompatibler Engine-Version, Vertragsversion, Zielplattformen und verfügbaren Capabilities. Engine-unabhängige Projekte benötigen keine Engine. Mehrere gleichzeitig geöffnete Projekte dürfen unterschiedliche Engine-Kontexte besitzen; kein globaler Engine-Singleton.

## Modulverträge
Module deklarieren erforderliche und optionale Capabilities sowie gegebenenfalls explizite Engine-/Adapter-Kompatibilitätsgrenzen, aber keine eigene Engine-Auswahl. Universelle Fachlogik bleibt engine-neutral; enginespezifische Bindings werden als Adapter oder optionale Integrationspakete bereitgestellt. Resolver prüft Projektkontext, Versionen, Zielplattformen und Capabilities vor Aktivierung und Export. Fehlende Pflichtfähigkeiten blockieren, optionale Fähigkeiten degradieren transparent. Adapter dürfen keine Berechtigungen umgehen.

## Projektpersistenz und Wechsel
Engine-Konfiguration ist autoritative strukturierte Projektmetadaten gemäß ADR-0006; Lockfile fixiert aufgelöste Adapter und Vertragsversionen. Engine-Wechsel ist explizite Projektmigration mit Kompatibilitätsbericht, Backup, Vorschau, Asset-/Szenenprüfung, Validierung und Rückfallplan; keine Garantie verlustfreier Konvertierung. Engine-spezifische Artefakte getrennt von neutralen Daten halten.

## Abnahme
Zwei Projekte mit unterschiedlichen Engine-Kontexten ohne Zustandsvermischung; engine-neutrales Modul in beiden; fehlende Capability blockiert Aktivierung; inkompatible Adapterversion blockiert Export; Engine-Wechsel mit Dry Run und Restore. Godot First, Unity, Unreal und weitere Adapter bleiben Kandidaten bis zur gesonderten Strategieentscheidung und Machbarkeitsprüfung.
