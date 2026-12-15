# Modularis Data Exchange Framework – Import, Export und Savegames

**Typ:** `platform` mit separat installierbaren Formatadaptern. **Status:** geplant.

## Zweck
Sicherer, nachvollziehbarer Datenaustausch zwischen Projekten, Modulen, Editoren, Spielen und unterstützten Fremdformaten. Der generische Kern kennt keine konkreten Dateiformate.

## Kernmodule
- **Data Exchange Manager:** UI, Auswahl, Auftrags- und Verlaufsverwaltung.
- **Adapter Registry:** Formate mit Version, Les-/Schreibfähigkeiten und Einschränkungen.
- **Schema Mapper:** Fremdfelder auf projektspezifische Schemas abbilden.
- **Validation Engine:** Struktur, Typen, Referenzen, Sicherheit und Rechte prüfen.
- **Conflict Resolver:** IDs, Dubletten, Überschreiben, Merge/Skip/Clone.
- **Transaction Manager:** Dry-Run, Vorschau, Commit, Undo/Rollback.
- **Packaging:** Projekt-/Asset-/Content-Pack-Archive.
- **Savegame Migrator:** Versionswechsel von persistentem Runtime-Zustand.

## Mögliche Formatadapter
JSON, CSV, XML, YAML, glTF/GLB, OBJ, FBX (erst nach technischer und Lizenzentscheidung), PNG/JPEG/WebP, WAV/OGG, MIDI, World-/Heightmap-Formate, Azgaar-Weltkarten, Project Packages, Savegame-Pakete. Jedes Format benötigt einen realen, getesteten Adapter; eine Formatliste ist keine Implementierungszusage.

## Importablauf
Quelle wählen → Format/Adapter erkennen → Untrusted-Input-Sicherheitsprüfung → Vorschau → Schema-Mapping → Referenzauflösung → Konfliktanalyse → Rechte/Provenance → Dry-Run → Backup/Transaktion → Import → Validation → Audit.

## Exportablauf
Projekt/Objekte wählen → Abhängigkeiten ermitteln → Veröffentlichungs-/Datenschutz-Policy anwenden → Zielformat prüfen → Transformation → Validierung → reproduzierbares Paket erzeugen → Prüfsummen/Herkunft festhalten.

## Savegame-Grundsätze
Savegames sind strikt getrennt von unveränderlichen Spieldaten. Zu jedem Save gehören: Spiel-/Projekt-ID, Spiel-/Modulversionen, benötigte Daten-/Schema-Versionen, Kompatibilitätsangaben, optionale Checksums und Datenschutzmetadaten. Migrationen erfolgen versioniert und dürfen nie stillschweigend Daten verlieren. Vor Upgrades Backup, nachfolgend Verifikation und Fehler-Rollback.

## Sonderfälle
Fehlende Mods, unbekannte Item-IDs, veraltete NPC-/Questdaten, beschädigte Dateien, riesige/rekursive Strukturen, Pfad-Traversal in Archiven, gemischte Kodierungen, teilweise fehlende Assets und inkompatible Projekttypen. Externe Savegames funktionieren nur mit explizitem Adapter, niemals automatisch beliebig.

## Agentenfähigkeiten (Ziel)
`data.inspect`, `data.preview_import`, `data.validate`, `data.plan_mapping`, `data.export`, `data.commit_import`, `savegame.plan_migration`. Commit, Löschung und irreversibler Export durch Permissions/Approval geschützt.

## Qualitätsgates
Roundtrip-Tests, Verlustfreiheits-/Diff-Tests, Migrations-/Rollback-Proben, Größenlimits, fehlerhafte Archive, Permissions, Spoiler-/Privacy-Filter, DE/EN und vollständige Dokumentation.
