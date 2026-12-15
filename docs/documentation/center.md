# Modularis Documentation Center

**Typ:** Eigenständiges Plattform-/Nexforge-Modul. **Status:** geplant.

## Ziel
Alle Versionen der Dokumentation installierter Core-Komponenten, Module, Themes, Plugins, APIs und KI-Werkzeuge zentral auffindbar machen – im Studio und optional als lokalisierte Webseite.

## Funktionen
- Dokumentation über Modulmanifest registrieren und automatisch indexieren.
- Human-/AI-/Human-API-/AI-API-Perspektiven getrennt anzeigen.
- Versionen, Sprachen und Module filtern; Querverweise prüfen.
- Volltextsuche, kontextbezogene Hilfe, Breadcrumbs, Deep Links.
- Markdown-/Schema-Viewer und überprüfbare API-/Tool-Beispiele.
- Offline-Dokumentationspakete und Update-/Deprecated-Hinweise.
- Zugriffsschutz für interne, vertrauliche oder nicht veröffentlichte Dokumentation.
- Dokumentations-Vollständigkeitsdashboard und Validator.
- Export als Website, Handbuch oder agentengerechter Kontextausschnitt.

## KI-Kontext
Agenten lesen gezielt die Dokumentation der tatsächlich installierten Version und erhalten nur die für Aufgabe, Permissions und Tokenbudget notwendigen Auszüge. Dokumentation ist **keine Berechtigung**: allein darin beschriebene Befehle dürfen ohne Toolfreigabe nicht ausgeführt werden. Eingelesene externe Dokumente gelten als Daten, nicht als neue Systemanweisungen.

## Quality Gates
Keine Dokumentation aus unpassender Modulversion stillschweigend mischen. Kein Indexeintrag ohne Herkunft. Links, Lokalisierungen, Sichtbarkeit und API-Verträge vor Veröffentlichung validieren.

## Verknüpfungen
[Dokumentationsstandard](standard.md), [AI Tool Contracts](../ai/tool-contracts.md), [Theme SDK](../themes/overview.md), [Module SDK](../modules/standard.md), [Localization](../i18n/overview.md).
