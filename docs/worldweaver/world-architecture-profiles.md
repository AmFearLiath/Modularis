# World Architecture Profiles

Status: Konzeptentwurf; Auswahl der Weltart pro Projekt vom Eigentümer gefordert. Detailprofile sind Vorschläge.

## Grundsatz
Worldweaver unterstützt unterschiedliche Weltarten statt einer festen Open-World-Architektur. Ein Projekt besitzt eine versionierte Weltkonfiguration, die mehrere Welten und verschachtelte Bereiche mit unterschiedlichen Profilen erlauben kann. Engine-Auswahl bleibt separat auf Projektebene gemäß ADR-0007/0008. Profile sind deklarative, erweiterbare Vorlagen, keine Genre-Zwangsvorgaben.

## Unabhängige Dimensionen
Topologie: kontinuierlich, begrenzte Fläche, Grid/Hex, Graph, Level, Inseln, Planet/Sphäre, Sternensystem, abstrakt oder benutzerdefiniert. Dimension: 2D, 2.5D, 3D. Darstellung/Kamera: orthografisch, isometrisch, perspektivisch, frei; unabhängig von Topologie. Umfang: endlich, erweiterbar, gestreamt oder prozedural fortgesetzt. Generierung: manuell, prozedural, hybrid, deterministisch mit Seed und Generatorversion. Simulation: lokal, regional, global, optional abstrahierte Fernsimulation. Übergänge: nahtlos, Portal, Ladebereich, Graphkante. Koordinaten, Einheiten, Chunking und Präzision explizit deklarieren.

## Beispielprofile
Open World (Emberwild-artig): Regionen, Biome, Siedlungen, Terrain, Innenräume. Area Based (Scrapstead-artig): begrenzte erweiterbare Grundstücke, Produktionsflächen, Wege. God Game: Inseln/Regionen, Landschaftsformung, Zivilisationssimulation als möglicher Godish-Profilentwurf, nicht bestätigte Spielmechanik. Dungeon: Raumgraph und Ebenen. Level Based: getrennte Szenen. Universe: Galaxien, Systeme, Planeten. Weitere Vorlagen: City/Grid, Strategy/Hex, Abstract, Empty/Custom. Projektnamen nur in Dokumentation, nicht technischen IDs.

## Module und Editor
Profile deklarieren benötigte/optionale Generatoren, Datenmodelle, Capabilities und Editor-Contributions. Worldweaver zeigt passende Werkzeuge und erlaubt zusätzliche kompatible Module. Kein automatischer Installationszwang; fehlende Pflichtfähigkeiten melden. Profile besitzen Version, Schema, Abhängigkeiten, Lizenz/Herkunft, Dokumentation und Migrationsregeln. Eigene Profile erstellen, duplizieren, importieren/exportieren. Neutrale Weltmodelle und Assets bleiben unabhängig vom Engine-Adapter. Adapter prüfen konkrete Exportfähigkeit und melden Verluste; kein garantierter universeller Export.

## Daten und Generierung
DB First für strukturierte Weltmetadaten und Objekte; große binäre Terrain-/Mesh-/Texturressourcen als referenzierte Assets. Hierarchische Welt-/Region-/Bereichs-IDs, stabile Referenzen und lokale Koordinatenräume. Generatorpipeline mit Seed, Version, Eingaben, manuellen Locks, Vorschau, Diff, Validierung und Transaktion. Profilwechsel ist kontrollierte Migration mit Backup, Kompatibilitätsbericht und Rückfallplan; keine stille Datenvernichtung.

## Abnahme
Mindestens begrenzte Fläche und kontinuierliche Welt als unterschiedliche Pilotprofile; gleicher neutraler Exportvertrag, reproduzierbare Generierung, manuelle Änderungen erhalten, verschachtelter Innenraum, fehlende Capability, Profilimport, Migration und Restore testen. Konkrete Schemas, Generatoren, Topologien und Godish-Anforderungen bleiben offen.
