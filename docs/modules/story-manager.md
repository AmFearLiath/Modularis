# Nexforge Story Manager – Modulspezifikation

**Typ:** `editor` + optionaler `gameplay` Runtime Adapter. **Status:** geplant.

## Zweck
Zentrale narrative Datenbank und visuelles Arbeitswerkzeug für Geschichten, Charaktere, Beziehungen, Lore, Entscheidungen und zeitliche Abläufe. Der Story Manager darf ohne Quest- oder Kampfsystem funktionieren.

## Datenbereiche
- **Universe/Setting:** Weltwissen, Kultur, Geschichte, Fraktionen, Regeln.
- **Story:** Storylines, Akte, Kapitel, Szenen, Erzählperspektiven.
- **Timeline:** historische Ereignisse, Zeitachsen, parallele Handlungen.
- **Characters:** Profile, Motivation, Identität, Beziehungen, Lebenszyklen.
- **Locations:** Verweise auf Orte, unabhängig von Worldweaver.
- **Branches/Choices:** Bedingungen, Entscheidungen, Konsequenzen, Enden.
- **Facts/Flags:** versionierte, konsistente narrative Weltzustände.
- **Knowledge/Spoilers:** Wer weiß wann was? Sichtbarkeits-/Publikationsgrenzen.
- **Localization:** Texte und Varianten als IDs/Sprachressourcen.

## Arbeitsbereiche
Story Graph, Timeline, Kapitel/Scene Editor, Charakter-/Beziehungsnetz, Lore-Datenbank, Fact/Flag Inspector, Narrative Validation, Test-/Preview-Modus, Export.

## Funktionen
- Mehrere parallel verlaufende Handlungsstränge und alternative Enden.
- Dependency Graph für Vorbedingungen und Konsequenzen.
- Narrative Konsistenz: Tote Figuren treten nicht unkommentiert später auf, Fakten widersprechen sich nicht, Zweige werden nicht ungewollt unerreichbar.
- Templates für verschiedene Genres; keine festgelegte Fantasylore.
- Entscheidungs- und Auswirkungsanalyse über optionale Simulatoren.
- Versionsverlauf, Entwürfe, Reviews, Rollback und Asset-/Figurenreferenzen.
- Export in strukturierte Daten, Dokumentation oder freigegebene Wiki-Ansichten.

## Optionale Integrationen
Quest Manager, Dialogue Studio, Worldweaver, NPC Manager, Cinematic Studio, Progression, Player Savegame, AI Workspace, Wiki. Schnittstellen ausschließlich über registrierte Capabilities.

## Agentenwerkzeuge (Ziel)
`story.create`, `story.update`, `story.add_scene`, `story.connect`, `story.validate`, `story.preview_branch`, `story.export`. Schreibwerkzeuge brauchen Scope, Schema-Prüfung, Review und Undo. Konkrete Tool-Schemas werden bei Implementierung getrennt in AI-API-Doku festgelegt.

## Qualität
DE/EN-Oberfläche, keine Hardcoded-Lore, vollständige Human-/AI-Dokumentation, bei externer API beide API-Dokumentationen, Testfälle zu widersprüchlichen Fakten, Zyklen, fehlerhaften References, Branches und Spoilern.
