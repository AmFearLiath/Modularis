# Modularis Module SDK – Normativer Modulstandard (Entwurf v0)

## 1. Leitidee
Ein Modul ist eine unabhängig versionierte, installierbare und deaktivierbare Einheit mit klarer Verantwortung. Module dürfen Spielmechaniken, Editorfunktionen, Generatoren, Provider, APIs, Integrationen oder Plattformwerkzeuge bereitstellen. Der Core darf keine konkreten Spielmechaniken kennen.

## 2. Modultypen
`runtime`, `gameplay`, `editor`, `generator`, `platform`, `provider`, `integration`. Zusätzlich separate Pakettypen `theme`, `mod`, `content-pack`, `project-template`. Die Typen unterscheiden Berechtigungen, Lifecycle und zulässige Erweiterungspunkte.

## 3. Identität und Metadaten
Das Modulmanifest muss mindestens enthalten:
- eindeutige ID (z. B. `modularis.gameplay.research`), stabilen technischen Namen und SemVer-Version;
- Modulklasse, Titel-/Beschreibungsschlüssel und Autor/Eigentümer;
- unterstützte Core-/Host-/API-Versionen;
- erforderliche und optionale Abhängigkeiten samt Versionsbereich;
- bereitgestellte Capabilities mit Contract-Version;
- deklarierten Umfang an Berechtigungen und Zugriffen;
- Entrypoints für verfügbare Hosts;
- Daten-Schemas, Migrationen und Ressourcen;
- lokalisierte Dokumentations-Entrypoints und (falls vorhanden) API-Dokumentationen;
- Herkunfts-/Lizenznachweis, Integritätsinformationen und Teststatus.

**Hinweis:** Manifestdetails sind konzeptionelle Anforderungen; der maschinenlesbare endgültige JSON-Schema-Vertrag wird per ADR und Prototyp fixiert. Beispiele gelten bis dahin nicht als installierbare Pakete.

## 4. Modul-Lifecycle
`discovered → downloaded → verified → installed → resolved → initialized → active`. Weitere Zustände: `suspended`, `disabled`, `failed`, `migration-required`, `uninstalling`. Der Übergang muss nachvollziehbar sein; Reentrancy und idempotente Operationen müssen definiert werden.

Vor Aktivierung: Herkunft, Hash/Signatur, Rechte, Abhängigkeiten, Versionskonflikte, Schema-/Migrationsbedarf und Dokumentationsvollständigkeit prüfen. Fehler müssen isoliert bleiben und dürfen nicht stillschweigend Projektdateien beschädigen.

## 5. Öffentliche Erweiterungspunkte
- Versionierte Services, Commands, Events und Datenschemas.
- Editor-Views, Inspektoren, Menüs, Aktionen und Panels.
- Generator-Stufen, Import-/Exportformate, Asset-Verarbeiter.
- Theme-Tokens und UI-Komponenten, i18n-Namespaces.
- Agent-Tools mit dokumentierten Berechtigungen, Audits und Validierung.
- Optionale HTTP/RPC/Event-APIs; niemals als implizite Voraussetzung jedes Moduls.

## 6. Modulintegration
Module sprechen nicht direkt mit privaten Implementierungen. Sie fragen Capabilities ab, verwenden registrierte Dienste und abonnieren dokumentierte Events. Integrationen von z. B. Zucht+Forschung oder Quest+NPC liegen in separaten Adapter-/Integrationsmodulen, soweit die Kopplung sonst unvertretbar wäre.

## 7. Sicherheit
Default Deny. Keine ungeprüfte Codeausführung aus Content Packs/Themes. Plugins und Runtime-Code benötigen eine eigene Trust Policy; Sandboxing und Host-Zugriff werden technisch geprüft. Rechte sind nutzer-, projekt-, agenten- und ressourcenspezifisch.

## 8. Persistenz und Migration
Modul speichert nur in deklarierten Namespaces und über zugelassene Storage-Dienste. Schemaänderungen benötigen Migrationsplan, Validierung und Backup-/Rollback-Strategie. Keine stillen Löschungen. Projekt-Lockfile hält installierte Versionen und Artefaktherkunft fest.

## 9. Dokumentationspflicht
1. Vollständiges Bedienhandbuch für Menschen.
2. Eigenständiges Agentenhandbuch mit Werkzeugen, Preconditions, Constraints, Workflows und Validation.
3. Bei eigener öffentlicher API separate Human-API-Dokumentation.
4. Bei eigener öffentlicher API separate AI-API-Dokumentation mit formalen Schemas und Aufrufsemantik.
5. DE und EN als erste vollständig gepflegte Referenzsprachen; Sprachpakete und lokalisiertes Changelog.
6. Beispiele und Tests müssen mit tatsächlich implementierter Funktionalität übereinstimmen.

Siehe [Dokumentationsstandard](../documentation/standard.md).

## 10. Standardverzeichnis (optional nicht benötigte Ordner entfallen)
```text
modules/example/
  module.json
  README.md
  AGENTS.md
  CHANGELOG.md
  LICENSE
  runtime/
  services/
  schemas/
  data/
  editor/
  ui/
  api/{contracts,endpoints,events,schemas}/
  ai/{tools,capabilities,workflows}/
  locales/{de,en}/
  documentation/
    human/{de,en}/
    agent/{de,en}/
    api/human/{de,en}/
    api/agent/{de,en}/
  integrations/
  migrations/
  tests/
  validation/
```

## 11. Qualitäts- und Release-Gates
- Kernfunktion real und getestet; Installation/Deaktivierung funktioniert.
- Keine ASHFALL-Bestandteile oder versteckten projektspezifischen Abhängigkeiten.
- Manifest, Herkunft, Version, Schema, Dependencies und Permissions validiert.
- Vollständige Human-/AI-Dokumentation; API-Dokumentationen wo nötig.
- DE/EN-Schlüssel und korrekte Fallbacks.
- Integration, Security, Update und Rollback getestet.
- Keine irreführenden Platzhalter.

## 12. Beispiel: Forschung
Das generische Research-Modul definiert Knoten, Voraussetzungen, Kosten, Dauer, Fortschritt, Effekte, Unlocks, Events, UI und Editierfunktionen. Ein Spielprojekt definiert konkrete Forschungsgebiete. Eine optionale Integration kann Zuchtlinien durch Forschungsfortschritt freischalten; ohne Zuchtmodul funktioniert Forschung weiter.

## 13. Offene technische Festlegungen
Manifest-Schema, Runtime-Plugin-Loader, Isolationsmodell, Storage-Provider, binäre Artefakte und API-Transport sind als ADRs zu entscheiden. Die dokumentierte Zielstruktur ist kein funktionsfähiges SDK.

## Migrierte Module
Auch migrierte Module erfüllen sämtliche Modul-, API-, Dokumentations- und Herkunftsvorgaben. Siehe [Migrationskonzept](../architecture/legacy-integration.md).

## Engine-Kontext
Engine-Auswahl ausschließlich auf Projektebene gemäß [ADR-0007](../architecture/decisions/0007-project-engine-selection.md). Module deklarieren Capabilities und Kompatibilitätsgrenzen, keine eigene Engine-Auswahl.
