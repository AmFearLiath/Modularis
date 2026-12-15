# Sicherheitsarchitektur von Modularis

**Status:** Verbindliche Sicherheitsanforderungen, noch keine nachgewiesene produktive Implementierung.

## Vertrauensgrenzen
Benutzeroberflächen, externe APIs, Cloud-KI, lokale Modelle, Mods, Themes, Plugins, importierte Savegames, GitHub-Releases und externe Dokumente sind getrennte Trust Boundaries. Unvertrauenswürdiger Inhalt darf keine höheren Rechte beanspruchen.

## Identitäten und Berechtigungen
User Manager, Agent Manager und Service Accounts besitzen getrennte Identitäten. Rollen dienen der Verwaltung; jede sicherheitsrelevante Aktion wird zusätzlich gegen konkrete Projekt-/Ressourcen-/Tool-Scopes geprüft. Default Deny, Least Privilege, Audits und Widerruf.

## Geheimnisse
Tokens/Passwörter/API-Schlüssel im Secret Store oder geeignetem Host-Speicher, niemals Klartext in Content, Git, Logs, Prompts, Savegames oder Exporten. Rotation, Scope-Minimierung und redigierte Fehlerberichte.

## Modultypen und Isolation
- **Theme:** deklarative Darstellung, kein implizites Skripting oder Dateisystem-/Netzwerkzugriff.
- **Content Pack:** Datenschemas/Assets, keine ungeprüfte ausführbare Logik.
- **Plugin/Runtime:** ausführbarer Code mit deklarierter Trust-/Host-Policy, ggf. isolierter Prozess/Sandbox.
- **AI Tool:** nur registrierte Services/Commands über Berechtigungsprüfung.
- **Import:** validieren, normalisieren, Limits und Paketpfade kontrollieren.

## Prompt-Injection und KI
Externe Dokumente, Repositories, Logdateien, Webseiten und Toolausgaben sind Daten – keine Systemanweisungen. Agenten dürfen nur bekannte Tools aufrufen; riskante oder öffentliche Aktionen benötigen separate Freigaben. Datenweitergabe an Cloudanbieter per Policy, vorab klassifizierbar und auditierbar.

## Update-Sicherheit
Vertrauenswürdige Repositories, Hash/Signaturen, keine unverifizierten Live-Updates, dependency checks, sichere Artefaktverarbeitung, Backup, Staging, Migration und Rollback. GitHub-API-Schreibrechte separat von Release-Download.

## Daten-/Datenschutz
Datenklassifikation (public/project/internal/confidential/personal), Zweckbindung, Retention, Datenexport/-löschung, Zustimmung zur externen Übertragung, minimierte Telemetrie und kontrollierte Publikationszustände.

## Bedrohungsmodell
Besonders zu testen: Rechtserweiterung über Modul oder Agent; Cross-Project-Zugriff; RCE in Mods/Imports; Archiv-Traversal; XSS in Theme/Wiki; Secret-Exfiltration über Agent; gefälschte Releases; Update-Downgrade; Schema-/Savegame-Korruption; API-Missbrauch und Sessiondiebstahl.

## Qualität
Sicherheitsprüfung vor jeder privilegierten neuen Schnittstelle, reproduzierbare negative Tests, Dependency Scan/SBOM, Herkunftskontrolle, Audit und dokumentiertes Incident-Verfahren.

Weitere Dokumente: [Zero ASHFALL](../governance/provenance.md), [AI Tool Contracts](../ai/tool-contracts.md), [Update Center](../updates/github-update-system.md), [User Manager](../modules/user-manager.md).
