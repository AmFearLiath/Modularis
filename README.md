<div align="center">

# MODULARIS
### Modular Game Development Ecosystem

**One foundation. Infinite worlds.**

**Nexforge** · Development Studio &nbsp; | &nbsp; **Worldweaver** · World Creation Suite

[Konzept](docs/README.md) · [Architektur](docs/architecture/overview.md) · [Module](docs/modules/catalog.md) · [KI-Agenten](docs/ai/overview.md) · [Roadmap](docs/roadmap.md) · [English](docs/en/overview.md)

</div>

---

## Eine Plattform. Unbegrenzte Möglichkeiten.

**Modularis** ist eine modular konzipierte Entwicklungsplattform für Spiele, interaktive Welten, Simulationen und digitale Erlebnisräume. Anstatt jedem Projekt eine starre Engine mit festgelegten Spielmechaniken aufzuzwingen, kombiniert Modularis einen schlanken technischen Kern mit unabhängigen, versionierten Modulen.

Die Produktfamilie vereint:

| Produkt | Funktion |
| --- | --- |
| **Modularis Core & Runtime** | Modulverwaltung, technische Dienste und optionale Laufzeitkomponenten |
| **Nexforge** | Einheitliche Entwicklungsumgebung mit installierbaren Editoren, Managern und Werkzeugen |
| **Worldweaver** | Modulare Suite für Welten, Landschaften, Städte, Gebäude, Dungeons und Generator-Pipelines |
| **Modularis AI Workspace** | Anbieterunabhängige Zusammenarbeit von Menschen und KI-Agenten |
| **Documentation Center** | Getrennte, versionsgebundene Dokumentation für Menschen, KI-Agenten und APIs |
| **Update Center** | GitHub-basiertes Release-, Update-, Migrations- und Rollback-Management |
| **Modularis Web** | Optionale datengetriebene Web-, CMS-, Wiki- und Community-Werkzeuge |

> **Projektstatus – Konzept- und Aufbauphase:** Dieses Repository enthält die verbindliche Produktvision, Architekturvorgaben, Modulplanung, Arbeitsregeln und Entwicklungsdokumentation. Die oben beschriebenen Produkte sind die **geplante Zielarchitektur**, keine Behauptung über bereits implementierte oder veröffentlichte Funktionen. Es gibt derzeit noch keine ausführbare Modularis-Version.

## Was Modularis besonders macht

### Wirklich modular
Rendering, Physik, Audio, Spielmechaniken, KI, Import/Export, Story, Benutzerverwaltung, Webfunktionen, Editoren und Generatoren werden als getrennte, kombinierbare Module entworfen. Ein Worldweaver-Karteneditor muss ohne Game-Runtime nutzbar sein.

### Nexforge: Alles an einem Ort
Eine anpassbare Entwicklungsumgebung mit Workspaces, Asset- und Animationsverwaltung, Story Manager, Item Manager, Audio Studio, Logic Studio, Theme Studio, Administration und Debug-Werkzeugen. Jeder Editor wird durch ein Modul bereitgestellt.

### Worldweaver: Vom Kontinent bis zum Keller
Modulare Generatoren und manuelle Editoren für Kontinente, Regionen, Biome, Terrain, Straßen, Flüsse, Siedlungen, Architektur, Innenräume, Höhlen und Dungeons. Deterministische Seeds, schrittweise Generierung, partielle Neuberechnung und geschützte manuelle Änderungen gehören zu den zentralen Entwurfszielen.

### Für Menschen **und** KI-Agenten
Jedes Modul muss eine eigene vollständige **Human Documentation** und **AI Documentation** besitzen. Module mit öffentlicher API benötigen zusätzlich eine getrennte **Human API Documentation** und **AI API Documentation**. Agenten sollen über geprüfte Werkzeuge und strukturierte Schnittstellen arbeiten – nicht über fragile Klick-Automation.

### Providerunabhängiger AI Workspace
Geplante Adapter für Cloud-Anbieter sowie lokale Modelle über beispielsweise Ollama oder kompatible lokale Endpunkte. Mehrere Agenten können verschiedene Rollen, Werkzeuge, Rechte, Aufgaben und Budgets erhalten. Änderungsvorschau, Freigaben, Protokollierung und Validierung sind Teil der Sicherheitsarchitektur.

### Multilingual First
Sämtliche Benutzeroberflächen, Systemmeldungen, Spielinhalte, Dokumentationen, Hilfen, Webmodule und Agenten-Interaktionen sind lokalisierbar. Maschinenlesbare IDs und Schnittstellen bleiben sprachneutral. Deutsch und Englisch bilden die geplanten initialen Referenzsprachen.

### Theme- und Erweiterungsökosystem
Themes, Mods, Plugins, Content Packs, Vorlagen und Spielmodule haben getrennte Pakettypen, eigene Manifest- und Kompatibilitätsregeln sowie klar definierte Berechtigungen. Design-Änderungen dürfen nicht ungeprüft Spielcode verändern.

### GitHub-native Updates
Versionierte Releases, Updatekanäle, Abhängigkeitsprüfung, signierte bzw. anderweitig verifizierbare Artefakte, Staging, Backups, Migrationen, Integritätsprüfungen und Rollbacks sind Teil des geplanten Update Centers.

## Beispiel eines modularen Spiels

Ein Spielprojekt könnte `Rendering 3D`, `Inventory`, `Story`, `Quests`, `Research`, `Breeding`, `Worldweaver Terrain` und `Audio` aktivieren. Ein anderes Projekt nutzt nur `Rendering 2D`, `Economy`, `Production` und `Automation`. Ein reines Worldbuilding-Projekt verwendet ausschließlich Worldweaver-Module.

Optional integrierte Module können zusätzliche Fähigkeiten freischalten; ihre Zusammenarbeit muss über versionierte Schnittstellen explizit implementiert und getestet werden.

## Architekturprinzip

```text
Spielprojekte / Inhalte / Vorlagen
                 |
       +---------+---------+
       |                   |
    NEXFORGE           WORLDWEAVER
  Editor-Module      Generator-Module
       +---------+---------+
                 |
    Modul- und Service-Schnittstellen
                 |
         MODULARIS CORE
 Registries · Lifecycle · Events · Schemas
 Permissions · Localization · Provenance
                 |
         Optionale Runtime
     Rendering · Physics · Audio ...
```

Der Kern kennt keine Vaelith-Welt, keine Fantasyklassen, keine fest eingebauten Questketten und keine projektspezifischen Spielregeln.

## Eigenständige Herkunft: Zero ASHFALL

Modularis wird als eigenständige Codebasis entwickelt. **Keine ASHFALL-spezifischen Quelltexte, Modelle, Animationen, Texturen, Sounds, Daten, Storyelemente oder umbenannten Ableitungen werden übernommen.**

Eigenständige, vom Projektinhaber entwickelte Systeme, die **nicht** Bestandteil des ursprünglichen ASHFALL-Pakets waren, dürfen nach Prüfung indirekter Abhängigkeiten generalisiert und als Module eingebracht werden. Externe Bibliotheken erfordern eine eigene Lizenz- und Herkunftsprüfung. Details: [Herkunftsrichtlinie](docs/governance/provenance.md).

## Dokumentation

| Einstieg | Inhalt |
| --- | --- |
| [Dokumentationsindex](docs/README.md) | Gesamtübersicht |
| [Vision und Anforderungen](docs/product/vision.md) | Ziele, Nichtziele und verbindliche Grundsätze |
| [Systemarchitektur](docs/architecture/overview.md) | Kern, Module, Editoren, Datenfluss |
| [Modulstandard](docs/modules/standard.md) | Manifest, Lifecycle, Erweiterungspunkte, Tests |
| [Modulkatalog](docs/modules/catalog.md) | Geplante Runtime-, Gameplay-, Editor- und Service-Module |
| [Dokumentationsstandard](docs/documentation/standard.md) | Human/AI/API-Dokumentation |
| [Nexforge](docs/nexforge/overview.md) | Studio, Arbeitsbereiche und Manager |
| [Worldweaver](docs/worldweaver/overview.md) | Generatoren, Editoren und Pipeline |
| [AI Workspace](docs/ai/overview.md) | Provider, Agenten, Tool Registry, Berechtigungen |
| [Story Manager](docs/modules/story-manager.md) | Narrative Daten und Integrationen |
| [User Manager](docs/modules/user-manager.md) | Identitäten, Rollen und Zugriff |
| [Data Exchange](docs/modules/data-exchange.md) | Import, Export, Savegames und Migration |
| [Theme System](docs/themes/overview.md) | Theme-SDK, Tokens und Kompatibilität |
| [Update Center](docs/updates/github-update-system.md) | GitHub-Releases, Prüfung, Rollback |
| [Mehrsprachigkeit](docs/i18n/overview.md) | Lokalisierung aller Plattformschichten |
| [Sicherheit](docs/security/overview.md) | Trust Boundaries, Secrets, Rechte |
| [Roadmap](docs/roadmap.md) | Schritte und Abnahmekriterien |
| [Agentenanweisungen](AGENTS.md) | Regeln für Entwicklungsagenten |
| [GitHub-Einstellungen](docs/repository/github-settings.md) | Repository-Konfiguration und noch offene Einstellungen |

## Entwicklungsstand und Einstieg

Das Projekt beginnt bewusst **documentation-first**. Im aktuellen Repository werden zunächst Verträge, Standards, Konzepte und Qualitätstore festgelegt. Installation, Startbefehle und Screenshots werden erst veröffentlicht, wenn eine tatsächliche Implementierung dafür existiert. Die ersten technischen Meilensteine sind ein minimaler Modul-Lifecycle, ein validierbares Modulmanifest, ein Projektformat und das erste vollständig dokumentierte Referenzmodul.

Konzeptionelle Beiträge erfolgen anhand von [CONTRIBUTING.md](CONTRIBUTING.md), [Governance](docs/governance/decisions.md) und der [Roadmap](docs/roadmap.md). Sicherheitshinweise: [SECURITY.md](SECURITY.md).

## Lizenz und Marken

**Lizenzentscheidung offen.** Solange keine explizite LICENSE-Datei mit einer gewählten Lizenz veröffentlicht wurde, wird keine allgemeine Open-Source-Nutzungserlaubnis zugesichert. Eigene Inhalte, Drittanbieterressourcen und spätere Community-Module benötigen jeweils nachvollziehbare Rechte. Namen, Claims und Markenverfügbarkeit werden gesondert geprüft.

---

<div align="center">

**Modularis** · **Nexforge** · **Worldweaver**

*Built for humans. Designed for AI. Created for everyone.*

</div>
