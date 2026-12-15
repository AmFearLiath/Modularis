# Worldweaver – Modulare World Creation Suite

**Status:** Geplante Produktkomponente. **Rolle:** Eine unabhängig nutzbare Sammlung von Editoren und Generatoren für Spielwelten, Karten und interaktive Räume.

## Anspruch
Worldweaver soll kein einzelner allumfassender Weltgenerator sein. Jedes Element der Welterschaffung lässt sich separat nutzen, kombinieren oder ersetzen – inklusive datenbasierter Anwendung außerhalb einer Game-Runtime (z. B. Pen-and-Paper oder Simulation).

## Modulgruppen
### Planet und Geographie
Planet, Continent, Region, Province, Climate, Biome, Heightmap, Terrain, River, Ocean/Coast, Vegetation, Resource und World Map.

### Infrastruktur und Bevölkerung
Road/Path, Transport Network, City, Village, Settlement, District, Infrastructure, Population, World History.

### Architektur und Innenräume
Building Generator, Building Studio, Floor/Interior, Furniture/Decor, Structural Validation, Door/Path Snapping, Walking/Navigation.

### Untergrund und Sonderwelten
Cave, Dungeon Generator, Dungeon Editor, Underworld, Multi-Level, Instance, Space/Star System.

### Orchestrierung und Prüfung
Seed Manager, Rule Editor, Generator Pipeline, Manual Edit Locking, World Validator, Reference Inspector, Navigation Generator, 2D/3D Preview, Import/Export.

## Generator Pipeline
Beispiel: Landmasse → Höhenprofil → Klima/Biome → Flüsse/Vegetation → Ressourcen → Siedlungsstandorte → Verkehrswege → Population → Geschichte → World Validation. Jeder Schritt hat Ein-/Ausgabeschema, Seed, Regelversion, Abhängigkeiten, Preview und Validierung.

## Anforderungen an deterministische Generierung
- Gleiches Input-Manifest + Seed + Modul-/Regelversion → reproduzierbares Ergebnis (soweit plattformübergreifend zugesichert).
- Einzelne Regionen/Objekte können neu generiert werden, ohne manuelle Anpassungen anderswo zu zerstören.
- Locks schützen manuell bearbeitete Straßen, Gebäude, Grundstücke, Texturen, Siedlungen und NPC-Platzierungen.
- Generatoren zeigen vor Übernahme, was gelöscht, verschoben oder verändert würde.
- Undo/Redo, Checkpoints, Diff und Kollisions-/Navigationstests.

## Frei bearbeitbare Straßen und Terrain
Ein Straßenmodul könnte Anfang/Ende, automatische Pfadoptimierung, anfassbare Kontrollpunkte, Snap an Straßen/Gebäude und Durchfahrts-/Steigungsregeln unterstützen. Terrainmodule können im Spiel über Forschung freischaltbare Werkzeuge anbieten, bleiben als Studio-Werkzeuge aber unabhängig von Forschung.

## Integration
Worldweaver exportiert neutrale, versionierte Daten. Runtime, Quest, Story, NPC, Construction oder Web konsumieren diese über Schnittstellen. Azgaar/Watabou können als **optionale** Interoperabilitäts- oder Inspirationsquellen dienen; fremde Software und deren Code werden nicht ohne Lizenz- und Herkunftsprüfung übernommen. **Zero ASHFALL gilt auch hier.**

## Abnahme
Beispielwelt erstellen, Seed reproduzieren, einzelnen Generator tauschen, manuelle Änderung schützen, Daten ohne Runtime exportieren, Referenzen validieren, API- und Human-/Agenten-Handbücher bereitstellen.

## Weltprofile
Projektbezogene, erweiterbare Weltarten und unabhängige Konfigurationsdimensionen gemäß [World Architecture Profiles](world-architecture-profiles.md).
