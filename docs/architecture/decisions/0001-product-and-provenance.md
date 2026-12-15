# ADR-0001: Produktidentität, Modularität und Zero ASHFALL

**Status:** accepted · **Datum:** 2026-12-15

## Kontext
Eine neue, genreunabhängige Entwicklungsplattform muss sich klar von bestehenden Spielen abgrenzen und die Herkunft ihrer Komponenten gewährleisten.

## Entscheidung
1. Dachmarke `Modularis`; Studio `Nexforge`; Weltenbau-Suite `Worldweaver`.
2. Eigenständiges Repository `AmFearLiath/Modularis`.
3. Ein kleiner, projektunabhängiger Core mit eigenständigen Modulen für Gameplay und Werkzeuge.
4. Keine ASHFALL-Bestandteile; eigenständige Entwicklungen außerhalb des ASHFALL-Pakets nach Prüfung zulässig.
5. Vollständige Modul-Dokumentation für Menschen und KI-Agenten; public APIs mit gesonderten API-Dokumentationen.
6. Vollständige Lokalisierbarkeit als Architekturvorgabe.

## Konsequenzen
Mehr anfängliche Architektur- und Dokumentationsarbeit, dafür testbare Integrationsgrenzen, wiederverwendbare Module und saubere Herkunft.

## Offen
Lizenz, Technologie-Stack, Datenspeicher, Hosting und Markenprüfung.
