# Security Policy

Sicherheitsprobleme nicht öffentlich mit Exploit-Details oder Zugangsdaten melden. Falls GitHub Private Vulnerability Reporting für dieses Repository aktiviert ist, diese Funktion benutzen; andernfalls einen bereits vertrauenswürdigen privaten Kontaktweg zum Inhaber wählen. Keine zugesicherte Reaktionsfrist.

## Architekturvorgaben
- Default Deny, minimale Rechte und Trennung von Benutzer-/Agenten-/Serviceidentitäten.
- Keine Tokens oder API-Schlüssel in Code, Logs, Prompts, Savegames oder Exporten.
- Importierte Mods, Themes, Content Packs, Dokumente und Update-Artefakte validieren.
- Agenten-Werkzeuge mit Scope, Rate-/Budgetlimits, Audit und Approval.
- Verifizierbare Update-Artefakte, Staging, Backups, Migration und Rollback.
- Datenminimierung, selektive Providerübertragung und Lösch-/Exportmöglichkeiten.

Siehe [Sicherheitsarchitektur](docs/security/overview.md). Die Maßnahmen sind gegenwärtig Spezifikationen, keine behaupteten implementierten Schutzsysteme.
