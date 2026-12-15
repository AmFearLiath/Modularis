# Nexforge – UX- und Interaktionsarchitektur

Status: Konzeptentwurf zur Review, keine fertige Oberfläche.

## Leitbild
Ein menschzentriertes Studio mit progressiver Offenlegung statt Modulflut. Einsteiger erhalten geführte Projektvorlagen, erfahrene Nutzer frei konfigurierbare Workspaces. Keine verpflichtende KI-Nutzung. Konsistente Begriffe, Interaktionen und visuelle Hierarchie über alle Module.

## Shell und Navigation
Projektstart mit zuletzt geöffneten Projekten, Vorlagen und Wiederherstellung. Projektbezogene Workspace-Navigation, zentrale Arbeitsfläche mit Tabs/Docking, kontextabhängiger Inspector, optionaler Asset-/Entity-Browser, Task-/Statusbereich und Command Palette. Panels frei verschiebbar, ausblendbar und wiederherstellbar; Layout-Presets pro Nutzer und Projekt. Suche über berechtigte Entitäten, Commands und Dokumentation. Module registrieren Views, Aktionen und Kontextbedingungen; keine privaten Shell-Patches.

## Interaktionsvertrag
Jede Aktion bindet einen realen Command. Einheitliche Zustände für Laden, leer, Fehler, fehlende Rechte, fehlende Capability, Offline und Konflikt. Fehlende Funktionen nicht als aktive Attrappen darstellen. Änderungen mit klarer Dirty-State-Anzeige, Autosave für Entwürfe, Undo/Redo und expliziter Veröffentlichung. Destruktive Aktionen zeigen Auswirkungen und Referenzen. Lange Aufgaben bieten Fortschritt, Abbruch, Recovery und Ergebnisnavigation. Tastaturkürzel konfigurierbar, Konflikte sichtbar.

## Arbeitsbereiche
Projekt/Module, Assets, Worldbuilding, Story, Gameplay/Balance, Audio/Animation, UI/Theme, Testing/Publishing und Administration als installierbare Contributions. Workspace-Presets zeigen nur benötigte Werkzeuge. Kontextwechsel bewahrt Auswahl und Entwürfe. Inspector nutzt Schemas und registrierte Widgets; Modul-Widgets müssen Fallbacks liefern.

## KI-Zusammenarbeit
Optionales Agentenpanel mit Rolle, Scope, Provider, Task, Budget, Fortschritt, Diff, Freigabe und Audit. Vorschläge von gespeicherten Änderungen klar trennen. Nutzer kann Tasks stoppen und Rechte widerrufen. Gemeinsame Entitäten zeigen Konflikte und Änderungen nachvollziehbar; kein ungefragter Cloudtransfer.

## Themes, Sprache und Accessibility
Semantische Tokens, öffentliche Component-Slots, helle/dunkle Varianten, skalierbare Typografie, reduzierte Bewegung, Tastaturnavigation, Fokusindikatoren, Screenreader-Namen, Kontrast, RTL und DE/EN-Reflow. Themes verändern keine Permissions oder Command-Semantik. Desktop und Browser teilen Interaktionsverträge, nicht zwingend identische Layouts. Hostbeschränkungen sichtbar erklären.

## Abnahme
Neuer Nutzer erstellt Projekt und erste Entität ohne KI; erfahrener Nutzer speichert Workspace; zwei Module teilen Inspector ohne private Kopplung; fehlendes Modul und Offlinezustand bleiben verständlich; Agenten-Diff reviewbar; Tastatur- und DE/EN-Tests; Themewechsel ohne Datenverlust. Visuelle Mockups und konkrete UI-Technik folgen separat.
