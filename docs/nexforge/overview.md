# Nexforge – Modular Development Studio

**Status:** Geplante Produktkomponente. **Rolle:** Die gemeinsame visuelle Entwicklungsumgebung des Modularis-Ökosystems.

## Zielbild
Nexforge ist kein monolithisches Editorprogramm. Eine leichte Shell registriert Arbeitsbereiche und UI-Contributions aus unabhängigen Modulen. Ein Nutzer kann nur die tatsächlich benötigten Editoren und Manager installieren. Große Workspaces sind frei konfigurierbar, speicherbar und projektbezogen.

## Shell-Funktionen
- Projekte, Workspaces, Tabs, Panels, Docking, Layout-Presets und Fenster verwalten.
- Daten-/Entity-/Asset-Inspector, Suche, Command Palette, Kontextmenüs und Undo/Redo.
- Modulübersicht, Installation, Rechte, Versionen, Dokumentationen und Updates.
- Zentraler Projektstatus, Referenzprüfung, Validierungsprobleme, Fehlerkonsole und Tasks.
- Projekt- und modulspezifische Themes, UI-Dichte, Accessibility und Lokalisierung.
- Agentenbereich als optionales Panel mit zugewiesenen Tools, Tasks, Diff-Vorschau und Reviews.
- Ein gemeinsamer Dokumentations-Viewer mit kontextspezifischer Hilfe.

## Editor-Module
3D Studio, Scene Editor, Material/Shader/Texture Studio, Animation Studio, Audio Studio, Effect Studio, Building/Interior Studio, Item/Entity/NPC/Creature Manager, Story/Dialogue/Quest Studio, Progression/Research/Economy/Balance Studio, Formula/Logic Studio, Theme Studio, Localization Studio, Asset Manager, Import/Export, Savegame, User Manager, Simulation, Testing, Publishing.

## Gemeinsamer Arbeitsfluss
Ein Benutzer wählt eine Entität aus. Der zentrale Inspector lädt ihre validierten Daten. Zusätzliche Module registrieren passende Panels. Änderungen laufen über versionierte Commands, werden in Änderungshistorie/Undo erfasst und können von Agenten mit gleicher API vorgeschlagen werden. Ein Modul muss nie eine andere Editor-Implementierung patchen.

## API- und UI-Regeln
- Jeder Menüpunkt ist mit einem realen Tool/Command verbunden; keine Schein-Funktionen.
- Workspace-Contributions haben ID, Version, Icon-/Textkeys, erlaubte Kontexte und Rechte.
- Eingabefelder und Validierungsfehler verwenden registrierte Schemas und lokalisierte Beschreibungen.
- Langlaufende Arbeiten unterstützen Fortschritt, Abbruch, Recovery und nachvollziehbare Resultate.
- Für riskante Aktionen: Preview, Diff, Genehmigung oder Undo je Risikoklasse.

## Offline und Web
Die Shell soll browserfähige Szenarien berücksichtigen, aber keine Browserpflicht für sämtliche Module erzwingen. Dateisystem-, GPU- und Netzwerkzugriff nur über dokumentierte Host-Adapter. Konkrete Desktop-/Web-Bundles sind offene Technologieentscheidungen.

## Abnahme
Mindestens zwei separat installierte Editor-Module registrieren Views und Commands, teilen eine Entität, arbeiten in Deutsch/Englisch, überstehen Modul-Deaktivierung und sind durch Humans und Agenten dokumentiert nutzbar.

## UX-Vertiefung
Siehe [UX- und Interaktionsarchitektur](ux-architecture.md) und [hybride Hostarchitektur](../architecture/decisions/0002-hybrid-hosts.md).
