# Modularis User Manager – Modulspezifikation

**Typ:** `platform` mit optionalen Authentication-Provider-Modulen. **Status:** geplant.

## Ziel
Benutzer, Teams, Rollen, Berechtigungen, Projektzugriffe und Audit verwalten, ohne Offline-Einzelspielerprojekte zu einer Online-Registrierung zu zwingen.

## Identitätstypen
Plattformbenutzer, Entwickler, Designer, Tester, Administrator, Spieler, Community-Mitglied, KI-Agent, Service Account. Identitäten und Rollen sind getrennt: eine Person kann in mehreren Projekten verschiedene Rechte besitzen.

## Kernfunktionen
- Accounts/Profile und organisations-/projektbezogene Mitgliedschaften.
- Rollen- und fein granulierte Berechtigungsmatrix (RBAC mit ressourcenbezogenen Regeln).
- Sessions und Gerätezugänge, Sperren, Widerruf und MFA/Passkeys je Auth-Provider.
- Optionale Login-Provider (z. B. GitHub/Discord/Google/OIDC, nach Anbieter- und Lizenzprüfung).
- Einwilligungen, Datenexport/-löschung, Audit und Datenretention.
- Zugriffsprüfungen für Editoraktionen, APIs, Agent-Tools, Releases und Updates.
- Teamverwaltung und gezielte Freigaben für Projekte/Module/Inhalte.

## Sicherheit
Keine Secrets im Content. Passwörter niemals selbst in Spiel-/Contentdateien speichern; sichere bestehende Auth-Lösungen nutzen. Default Deny, minimale Rechte, sichere Sessions, Rate Limits, Audit, Berechtigungsprüfung am Dienst statt ausschließlich in der UI.

## Offline-Unterstützung
Lokale Projekte erhalten einen eigenen, sicheren Modus ohne erzwungenen Cloud-Account. Synchronisation ist optional und muss Konflikte/Datenschutz definieren.

## Optionale Integrationen
Player Portal, Community, Moderation, AI Agent Manager, GitHub Provider, Web CMS, Server Manager, Collaboration.

## Agentenwerkzeuge (Ziel)
`users.list`, `users.get`, `teams.list`, `permissions.inspect`. Schreiboperationen wie `users.invite`, `roles.assign`, `users.disable` sind hochriskant, benötigen spezielle Rechte, Audit und je nach Projekt eine explizite menschliche Genehmigung.

## Qualitätskriterien
Tests für Rechteeskalation, fremde Projekte, Session-Widerruf, Provider-Ausfall, Löschung und Export. Vollständige Human-/AI-Doku und getrennte API-Doku bei öffentlicher API; DE/EN-Meldungen.
