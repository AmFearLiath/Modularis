# Documentation First – Standard für Menschen, KI-Agenten und APIs

## Verbindlicher Standard
**Jedes installierbare Modul** erhält zwei vollständige, separat gepflegte Dokumentationsarten:
1. **Human Documentation:** verständlich, mit UI-Abläufen, Installation, Konfiguration, Tutorials, Beispielen, Fehlerbehebung, Accessibility und Integrationen.
2. **AI Documentation:** maschinen- und agentenorientiert mit Capabilities, Tool-IDs, Datenmodellen, Constraints, Preconditions, Postconditions, Workflow-Schritten, Validierung, Fehlercodes, Permissions, Seiteneffekten, Risiken und Anti-Patterns.

**Hat das Modul eine eigene öffentliche API**, kommen zwei zusätzliche, getrennte Dokumentationsarten verpflichtend hinzu:
3. **Human API Documentation:** Integrationsleitfaden, Operationen, Parameter, Ausgaben, Auth, Events, Codebeispiele, Versionsmigration.
4. **AI API Documentation:** formal strukturierte Contracts, Schema-IDs/-Versionen, JSON Schema/OpenAPI/AsyncAPI oder gleichwertige Artefakte, Tool-Use-Policies, Typ-/Wertebereiche, Ausführungsfolgen und Rückgabevalidierung.

Es sind eigenständige Perspektiven; keine bloßen Kopien derselben Texte.

## Human-Dokumentation – Mindestkapitel
Overview, Installation/Activation, Requirements, Getting Started, Interface Tour, Configuration, Daily Workflows, Advanced Features, Integration, Customization, Troubleshooting, FAQ, Migration, Version Changes, Limitations, Examples, Accessibility, Security/Herkunft.

## AI-Dokumentation – Mindestkapitel
Module Identity/Scope, Capabilities, Required Context, Read Operations, Write Operations, Tool Catalog, Input/Output Schemas, Error Codes, Preconditions, Postconditions, Permissions, Dry-Run/Approval, Idempotency, Constraints, Workflow Recipes, Anti-Patterns, Validation, Recovery, Version Compatibility, Provenance, Examples.

## API-Dokumentation für Menschen
Architekturüberblick, Setup, Auth und Rollen, versionierte Endpoints/Methods, Rate Limits, Parameter, Payload-Beispiele, Status- und Fehlercodes, Pagination, Events/Webhooks, Idempotenz, Deprecation und Migration, Tests, SDK-Referenz.

## API-Dokumentation für Agenten
Maschinenlesbarer Index, Tool-Definitionen, exakte Field-Schemas, mandatory/optional, bounded values, Rights, Resource Scope, Dry-Run, Approval Criteria, Response Contracts, Side Effects, Retry Behavior, Audit, Error Recovery, Validation Rules und vollständige Ablaufsequenzen.

## Sprachen und Versionen
Initial vollständige DE/EN-Dokumentation pro freigegebenem Modul; zusätzliche Locale-Pakete möglich. Dokumentationsversion muss zu installierter Modul-/API-Version passen. Alte Versionen bleiben bei Bedarf abrufbar. Technische IDs werden nie übersetzt.

## Struktur je Modul
```text
documentation/
  human/de/README.md
  human/en/README.md
  agent/de/README.md
  agent/en/README.md
  api/human/de/README.md    # nur wenn API
  api/human/en/README.md
  api/agent/de/README.md
  api/agent/en/README.md
```
Zusätzlich `AGENTS.md` als schlanker Agenten-Einstieg mit Links auf die authoritative, zur Version passenden Texte und Tool-Schemas. `README.md` als menschlicher Einstieg. Generierte API-Schema-Artefakte sollen aus einer versionierten Vertragsquelle stammen, um Drift zu minimieren.

## Editor- und Plattformdokumentation
Auch **Module SDK, Theme SDK, Update Center, AI Workspace, Core APIs, Import/Export und Localization** benötigen Menschen-/Agenten- und bei externer API beide API-Dokumentationsvarianten. Dokumentationen beschreiben sowohl Bedienung als auch die gezielte Erstellung neuer Inhalte, Themes und Module.

## CI Quality Gates
- Vorhandensein aller relevanten Dokumenttypen und Sprachvarianten.
- Links, Codeblöcke, Beispiele, IDs, Versionen und Sprachschlüssel prüfen.
- Dokumentierte Tools stimmen mit realem Tool Registry Contract überein.
- API-Contracts werden auf Schema-/Beispielkonsistenz getestet.
- Keine veralteten Operationen oder falschen Permissions.
- Screenshots und UI-Dokumente müssen zum aktuellen Release passen.
- Fallback/Translation-Coverage darf nicht unbemerkt sinken.
- Alle wesentlichen Release-Änderungen in Docs und Changelog enthalten.

## Qualitätskriterium
Ein neuer menschlicher Entwickler kann die Funktion ohne interne Kenntnisse bedienen; ein Agent kann dieselbe Funktion über freigegebene Tools reproduzierbar ausführen und korrekt verifizieren. Dokumentationsvollständigkeit ist Releaseblocker, nicht unverbindlicher Wunsch.
