# Core-Grenzen und Modulverantwortung

Status: Architekturentwurf zur Review; keine Implementierung.

## Bootstrap und Verträge
Der unverzichtbare Kernel enthält nur Bootstrap, minimale Manifestprüfung, Lifecycle-Zustandsmaschine, Dependency-/Capability-Auflösung, Service-/Command-/Event-/Schema-/Contribution-Registries und nicht umgehbare Permission-Enforcement-Hooks. Er kennt weder konkrete Datenbanken noch Rendering, Gameplay, UI oder Provider. Ein minimaler lokaler Host stellt die für den Bootstrap notwendigen I/O-Primitiven bereit; keine zyklische Abhängigkeit von installierbaren Diensten.

## Verantwortungsmatrix
| Bereich | Eigentümer |
|---|---|
| Registry, Lifecycle, Vertragsprüfung | Core |
| Dateisystem, Prozesse, GPU, Netzwerk | Host-Adapter |
| Persistenz, Backup, Migration, Audit-Speicher | Infrastrukturmodule |
| Identitäten, Rollenverwaltung | User Manager; Core erzwingt Policies |
| UI, Docking, Undo-Oberfläche | Nexforge Shell |
| Weltmodelle und Generatoren | Worldweaver-Module |
| Spielregeln und Runtime | Gameplay-/Runtime-Module |
| Provider und Orchestrierung | AI Workspace |
| Paketdownload und Updates | Update Center |

Sicherheitskritische Dienste dürfen nicht durch untrusted Module ersetzt werden. Fehlt ein erforderlicher Dienst, verweigert der Core betroffene Operationen; optionale Dienste degradieren sichtbar. Kein Fail-open.

## Paketgrenzen
Ein Paket besitzt einen Owner, einen klaren Zweck, eigene Daten-Namespaces, Manifest, Version, öffentliche Verträge und Tests. Editor und Runtime dürfen getrennt installiert werden; gemeinsame Schemas als versionierte Vertragsartefakte, nicht als private Imports. Integrationen besitzen eigene Abhängigkeiten und Lifecycle. Keine zyklischen Pflichtabhängigkeiten. Themes und Content Packs bleiben deklarativ; ausführbare Plugins benötigen explizite Trust-Policy.

## Lifecycle
Vor Aktivierung Herkunft, Integrität, Hostfähigkeiten, Rechte, Versionen, Datenmigration und Abhängigkeiten prüfen. Aktivierung registriert Contributions atomar oder kompensiert Teilfehler. Deaktivierung stoppt Tasks, löst Subscriptions und Ressourcen, bewahrt Daten und zeigt abhängige Pakete. Deinstallation unterscheidet Paketentfernung und explizite Datenlöschung. Fehlerzustände bleiben diagnostizierbar.

## Abnahme
Bootstrap ohne Gameplay/UI; zwei unabhängige Module; fehlende optionale Capability; zyklische Abhängigkeit abweisen; Aktivierungsfehler ohne Registry-Leak; Deaktivierung während Task; Rechteprüfung auch headless; kein Zugriff auf private Daten anderer Module. Konkrete Manifest- und Isolationstechnik bleibt offen.

## Ergänzung: Prozessmanagement
Der Supervisor ist ein privilegierter Infrastrukturservice außerhalb des minimalen Core. Siehe [ADR-0005](decisions/0005-hybrid-execution.md) und [Detailentwurf](process-supervision.md).

## Technische Vertiefung
Siehe [Core-Spezifikation](core-specification.md) für den Detailentwurf.
