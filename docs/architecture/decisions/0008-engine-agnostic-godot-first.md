# ADR-0008: Engine Agnostic · Project Based · Godot First

Status: accepted · 2026-12-15

## Entscheidung
Der Projekteigentümer bestätigt Engine Agnostic · Project Based · Godot First. Bestehende Engines übernehmen technische Engine-Funktionen; eine eigene vollständige Game Engine ist kein initiales Entwicklungsziel. Godot ist die erste Referenzintegration. Unity, Unreal, Bevy und eigene Runtime bleiben optionale spätere Adapter, ohne zugesagte Unterstützung. Engine-Auswahl ausschließlich pro Projekt gemäß ADR-0007.

## Architektur
Rust für universelle Fachlogik und native Runtime-Komponenten, TypeScript für Entwicklungsoberflächen gemäß ADR-0004. Engine-neutrale versionierte Verträge für Fähigkeiten, Szenenreferenzen, Zeit, Eingabe, Physik, Navigation, Rendering und Asset-/Build-Integration; keine Godot-Typen in neutralen Fachverträgen. Enginespezifische Funktionen über explizite Erweiterungsverträge statt kleinsten gemeinsamen Nenner. Godot-GDExtension und Rust-Bindings sind zu evaluierende Integrationskandidaten. Engine besitzt Game Loop, Rendering und Physik; Fachmodule werden über definierte Tick-/Thread-/Ownership-Verträge angebunden. Keine verpflichtende Editor-, Datenbankserver- oder KI-Laufzeit im exportierten Spiel. DB First gilt für strukturierte Projektdaten, nicht für jede Frame-Operation.

## Konsequenzen und Alternativen
Godot-only, parallele Multi-Engine-Entwicklung und eigene vollständige Engine werden initial nicht verfolgt. Adapter sind separat versionierte installierbare Integrationspakete. Engine-Wechsel ist Migration, keine garantierte verlustfreie Konvertierung. Plattform-Core und Worldweaver bleiben ohne Engine nutzbar. Frühere Vorschläge einer eigenen Engine sind dieser Entscheidung untergeordnet.

## Validierung
Godot-Pilot mit zwei neutralen Modulen, Projektgenerierung, Szenenbindung, Tick-/Thread-Sicherheit, native Builds, Export ohne Editor, Profiling der FFI-Grenze, Capability- und Versionsprüfung. Zweiter Testadapter oder Mock zur Prüfung neutraler Verträge; kein Nachweis echter Multi-Engine-Kompatibilität allein durch Mock. Lizenz-, Plattform- und Versionsmatrix vor Freigabe. Konkrete Godot-Version, Bindings, ABI, Exportziele und Performancebudgets bleiben offen.
