# Empfohlene GitHub-Repository-Einstellungen

**Repository:** [AmFearLiath/Modularis](https://github.com/AmFearLiath/Modularis) · **Stand:** 2026-12-15

## Direkt im Repository umgesetzt
- Eigenständige README, AGENTS.md, CONTRIBUTING.md und SECURITY.md.
- Dokumentationsstruktur unter `docs/` samt ADRs.
- `.editorconfig`, `.gitignore`, `.gitattributes`.
- CODEOWNERS, Issue Templates, Pull Request Template.
- GitHub Actions Workflow: Dokumentationsdateien und interne Markdown-Links prüfen; Read-only Workflow-Permissions.

## Empfohlenes Repository-„About“
**Description:** `Modularis is a modular game development ecosystem featuring Nexforge Studio, Worldweaver and AI-native tooling.`

**Homepage:** vorerst leer lassen, bis eine offizielle Website existiert.

**Topics (Vorschlag):** `game-development`, `game-engine`, `modular-architecture`, `worldbuilding`, `procedural-generation`, `game-tools`, `ai-agents`, `developer-tools`.

## Branches / Pull Requests
- Default Branch: `main`.
- Sobald das Repository für reguläre Beiträge genutzt wird: Branch Ruleset mit Pull-Request-Review, Pflichtprüfung `Documentation checks` und Schutz gegen versehentliche Force-Pushes/Deletes.
- Squash Merge kann für klar nachvollziehbare Hauptentwicklung sinnvoll sein; Einstellung abhängig vom gewünschten Commit-/Auditmodell.
- Noch keine Build-/Runtime-Checks erzwingen, solange kein Build existiert.

## Security / Access
- Secret Scanning und Push Protection aktivieren, sofern im Konto/Repository verfügbar.
- Private Vulnerability Reporting aktivieren, sofern verfügbar.
- GitHub Actions mit minimalen Standardtokenrechten betreiben; Workflow-Skripte aus PRs prüfen.
- Dependabot erst anlegen, wenn tatsächlich unterstützte Abhängigkeitsmanifestdateien existieren.
- Integrations-Apps und Tokens nur mit den benötigten Rechten autorisieren.
- Keine API-Schlüssel, Testdaten mit personenbezogenen Daten oder Drittanbieter-Assets ohne dokumentierte Lizenz.

## Features
Issues und Pull Requests aktiviert lassen. Discussions und GitHub Projects können später aktiviert werden, wenn Community/Backlog dies rechtfertigen. Wiki nur bei tatsächlichem Bedarf; `docs/` bleibt verbindliche technische Quelle im Git.

## Lizenz
Noch **keine LICENSE-Datei anlegen**, bevor eine ausdrückliche Entscheidung über Open-Source/Source-Available/proprietäre Lizenz getroffen wurde. Die öffentliche Sichtbarkeit eines Repositories ersetzt keine Lizenz.

## Verfügbarkeit und Kontrolle
Diese Datei dokumentiert die gewünschten Einstellungen und ist **keine Bestätigung**, dass sämtliche GitHub-Repository-Optionen serverseitig gesetzt wurden. Die verwendete GitHub-Anbindung kann Dateien/Commits/Workflows verwalten, bietet aber hier keine Schreibaktion für „About“, Topics, Branch Rulesets oder Security-Toggles. Der Eigentümer muss diese Optionen in GitHub Settings prüfen und gegebenenfalls setzen.

## Nächster Schritt
Nach der ersten ausführbaren Implementierung: Code-Tests, Dependency Scans, Build-/Release-Workflows und Schutz des Hauptbranches passend zu nachgewiesenen Statuschecks ergänzen.
