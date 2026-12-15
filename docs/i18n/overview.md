# Multilingual First – Internationalisierung und Localization Studio

## Grundsatz
**Alles** in Modularis muss von Anfang an lokalisierbar sein: Core-Fehler, Nexforge, Worldweaver, Module, Themes, Installations- und Update-Dialoge, Story/Quests/Items, Dokumentation, API-Beschreibungen, Agentenaufgaben und Webinhalte. Ausgangs- und initiale Referenzsprachen: **Deutsch und Englisch**.

## Trennung von Technik und Sprache
- Stabile Maschinen-IDs, API-Methoden, Schemafelder und Eventnamen sind sprachunabhängig.
- Sichtbare Bezeichnungen verwenden namespacierte Lokalisierungsschlüssel.
- Texte nicht innerhalb von Services fest verdrahten und nicht als Fremdschlüssel benutzen.
- Jede Moduldokumentation besitzt separate lokalisierte Human-/Agenten-Varianten; bei öffentlichen APIs beide API-Varianten ebenfalls.

## Technologieanforderungen
- ICU-artige Message-Formatierung mit Plural-/Gender-/Selektorunterstützung.
- Locale-Fallbacks, Missing-Key-Meldungen und Übersetzungscoverage.
- Datum/Zeit, Zahlen, Währungen, Maßeinheiten, Sortierung und regionale Formate.
- RTL-, Unicode-, Schrifttyp-/Font-Fallback- und Eingabeunterstützung.
- Live-Sprachwechsel ohne Datenverlust; UI-Reflow bei längeren Strings.
- Kontextbezogene Texte, Platzhaltertypen, Übersetzungsrevisionen, Pseudolokalisierung.
- Getrennte Projekt-, Benutzer- und Dokumentationssprache; Agentenausgabesprache unabhängig von technischen IDs.

## Namespaces und Fallback
`modularis.core.*`, `nexforge.*`, `worldweaver.*`, `module.<id>.*`, `theme.<id>.*`. Sprachfallbacks müssen konfigurierbar und vorhersehbar sein. Fehlende Übersetzungen fallen sichtbar auf, statt unbeachtet zu verschwinden.

## Localization Studio
- Schlüssel, Quellen, Übersetzungen und Review-Status.
- Filter nach Modul/Locale/Version, Änderungsnachverfolgung.
- Import/Export für geeignete Austauschformate.
- Translation Memory, QA-Regeln, Variablen-/Markup-Validierung.
- Aufgaben für Übersetzer oder KI-Agenten; KI-Übersetzungen kennzeichnen und bei sensiblen Inhalten überprüfen.
- Vollständigkeitsdashboard, Pseudolocale-Tests, Screenshot-/Layoutprüfungen.

## Veröffentlichungsanforderungen
Neue sichtbare Funktionen benötigen vollständige DE/EN-Referenztexte. Weitere Sprachen können separat ausgeliefert werden, mit transparenten Coverage-Werten. Ein multilingual-fähiges System bedeutet nicht, dass ab Tag eins jede Sprache vollständig übersetzt ist.

## Dokumentationsübersetzung
Der aktuelle Gesamtentwurf ist primär deutsch. Für veröffentlichten Produktbetrieb werden beide Referenzsprachen gepflegt; englische Projektübersicht unter `docs/en/overview.md`. Die vollständige Übersetzung sämtlicher Konzeptdokumente ist noch nicht erfolgt und wird nicht als erledigt dargestellt.
