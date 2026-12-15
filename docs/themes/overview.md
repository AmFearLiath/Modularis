# Modularis Theme System & Theme SDK

**Status:** Architekturentwurf.

## Ziel
Eine unabhängig installierbare und versionierte Gestaltungsebene für Spieloberflächen, Nexforge, Webportale und Dokumentationsansichten. Ein Theme verändert ausschließlich deklarierte Präsentationsaspekte, nicht unkontrolliert Daten oder Spielmechaniken.

## Theme-Typen
`game-ui`, `nexforge-ui`, `web`, `documentation`, `shared-design-system`. Ein Theme kann mehrere kompatible Typen bedienen, aber nicht pauschal jede Oberfläche verändern.

## Design Tokens
Semantische Farben, Typografie, Größen, Abstände, Radien, Linien, Schatten, Animation/Transitions, Icons, Feedback-Zustände, Layoutvarianten und Responsivität. Keine festen Fantasy-/Sci-Fi-Begriffe im Core. Kontrast, reduzierte Animation und High-DPI gehören zu Accessibility.

## Komponentensystem
UI-Kit und Editor-Komponenten registrieren öffentliche, stabile Slots und Styles. Theme-Versionen erklären, welche Component-Contracts unterstützt werden. Erweitert ein Modul eigene Widgets, dokumentiert es passende Tokens/Fallbacks, statt ein bestimmtes Theme zwingend vorauszusetzen.

## Theme Studio
- Editor mit Echtzeitvorschau, Design Token Inspector und Varianten.
- Helle/dunkle Varianten, Accessibility-/Kontrastkontrolle, Layout-Presets.
- Per-Projekt-Vorschau, Module-Kompatibilitätsprüfung und kontrollierter Export.
- Theme Versioning, Diff, Undo und Übersetzungs-Namensräume.

## Security und Isolation
Themes dürfen ohne ausdrückliche zusätzliche Plugin-Berechtigung keinen ausführbaren Code, keine Netzwerkanfragen, Dateisystemzugriffe oder vertrauliche Datenmanipulation auslösen. Asset-Lizenzen, CSS-/SVG-Sicherheit und Content-Security-Policy sind zu prüfen. Theme und Plugin bleiben getrennte Paketklassen.

## Dokumentationspflicht
- **Human Theme User Guide:** Installieren, Wechseln, Konfigurieren, Barrierefreiheit.
- **Human Theme Developer Guide:** Tokens, Komponenten, Variablen, Erweiterungspunkte und Verpackung.
- **AI Theme Guide:** Erzeugen/Modifizieren über geprüfte Werkzeuge, Constraints, Versionsabfragen, Lokalisierung und Validierung.
- **Human/AI Theme API Docs:** getrennt, falls öffentliche Theme-API vorhanden.
- DE/EN-Referenzübersetzungen und optionale weitere Sprachpakete.

## KI-Beispielworkflow
Agent liest Capability-/Token-Registry → schlägt neue Farb-/Layoutvarianten vor → erzeugt Theme in isoliertem Entwurf → zeigt Diff und Screenshots/Tests → Kontrast-/Compatibility-Validator → menschliche Freigabe → Veröffentlichung. Ein Agent darf keine unbekannten CSS/JS-Injektionen ungeprüft aktivieren.

## Release-Gates
Dokumentierte Tokens, keine Änderung der Spiellogik, Live-Vorschau, Modul-Fallbacks, DE/EN, Kontrasttest, Integrity/Provenance und rollbackfähige Paketversionen.
