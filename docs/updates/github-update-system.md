# Modularis GitHub Update Center – Architektur- und Sicherheitskonzept

**Status:** Zielsystem; aktuell noch keine Update-Engine implementiert.

## 1. Zweck
Ein detailliertes Update- und Release-Management für Modularis Core, Nexforge, Worldweaver, Module, Themes, Plugins, Content Packs, Sprachpakete, Dokumentation und Spielprojekte. GitHub wird primäre Release-/Metadatenquelle, die Architektur lässt später zusätzliche Provider zu.

## 2. Getrennte Komponenten
- **GitHub Provider:** Authentifizierung und Github-API-/Release-Metadaten.
- **Repository Registry:** vertrauenswürdige Quellen und Projektzuordnung.
- **Release Discovery:** Tags, Releases, Assets, Changelog, Updatekanäle.
- **Package/Integrity Manager:** Download, Hash, Signatur-/Attestation-Prüfung.
- **Dependency/Compatibility Manager:** Versionsbereiche, API- und Schema-Kompatibilität.
- **Update Planner:** nachvollziehbarer Graph der betroffenen Module.
- **Backup Manager:** Konfigurations-/Daten-/Savegame-Sicherung.
- **Migration Manager:** versionierte Schema-/Datenmigrationen.
- **Staging Installer:** Installation in isolierter Testumgebung.
- **Test/Health Gate:** Smoke-, Integrations-, Migrations- und Regressionstests.
- **Activation Manager:** atomare Aktivierung, wo technisch möglich.
- **Rollback Manager:** Code UND Daten auf konsistenten Zustand zurückführen.
- **Scheduler/Notification:** neue Versionen erkennen, benachrichtigen, Richtlinien anwenden.
- **Update History:** Wer, wann, welche Quelle, Version, Prüfungen, Backup, Ergebnis.

Diese Bestandteile können eigene Module sein, haben aber einen gemeinsamen transaktionalen Workflow.

## 3. Pakettypen und Versionen
Jede Komponente hat eigene ID, SemVer-Version, installierten Host, API-Range, Dependencies, Provenance, GitHub-Quelle, Release Asset, Hash/Signatur, Changelog, Migrationsangaben und Dokumentationsverweise. Projekt-Lockfiles legen Versionen und Artefaktherkunft reproduzierbar fest.

## 4. Releasekanäle
`stable`, `beta`, `development`, `experimental`. Kanal pro Modul konfigurierbar, aber nur kompatible Kombinationen dürfen aktiviert werden. Rollback auf eine ältere Version ist nicht garantiert, wenn Datenmigrationen nicht reversibel sind; dafür werden sichere Snapshots benötigt.

## 5. Releasequellen und Vertrauensmodell
- Nur registrierte, vertrauenswürdige Repository-/Release-Quellen verwenden.
- Kein automatisches `git pull main` als normales Produktionsupdate.
- GitHub-API-Daten allein beweisen nicht die Echtheit eines Artefakts; feste Hashes und nach Möglichkeit überprüfbare Signaturen/Build-Attestations verwenden.
- ZIP/TAR/Module vor Entpacken auf Traversal, Symlinks, unzulässige Pfade, Größe und Dateitypen prüfen.
- Private Repositories nur mit minimal nötigen Tokens/Apps und Secret Store; Token niemals ins Exportpaket.
- Repository-Änderungen, Action-Builds und Release-Artefakte sind getrennte Vertrauensebenen.
- Zero-AS H FALL-Herkunftsgate vor Aufnahme fremder/alter Komponenten.

## 6. Updateablauf
1. GitHub-Releases für registrierte Quellen entdecken.
2. Version, Kanal, Changelog und Sicherheitsklassifikation laden.
3. Lockfile/Dependencies/Capabilities/API-/Schema-Versionen prüfen.
4. Vollständigen Updateplan mit betroffenen Paketen, Daten, Downtime und Risiken erstellen.
5. Menschliche Zustimmung je Policy; Hochrisiko immer gesondert absichern.
6. Konsistente Snapshots von Modulen, Konfiguration, Daten und Savegames erzeugen.
7. Pakete isoliert laden, Integrität und Provenance prüfen.
8. Staging installieren; Datenmigration auf Kopien testen.
9. Smoke-/Integration-/Security-/i18n-/Documentation-Gates ausführen.
10. Änderungen/Changelogs/Fehler in UI anzeigen.
11. Nach Freigabe aktivieren; Health Checks und Audit protokollieren.
12. Bei Fehler kontrollierte Wiederherstellung, einschließlich Daten- und Schema-Snapshot.

## 7. Benutzeroberfläche
Update Center mit Filter pro Paket/Projekt, aktueller und neuer Version, Kanal, Risiko, kritischen Sicherheitsupdates, Downloadgröße, Abhängigkeiten, Changelog, Migrationspflicht, Backupgröße, Tests, Freigaben, Planung, Historie, Downgrade-/Rollbackfähigkeit.

Optionen: `notify-only`, `manual`, `scheduled-check`, `auto-download`, `auto-apply-low-risk`; sicherheitskritische Regeln werden separat definiert. Nutzer können Versionen pinnen und Updates vorübergehend zurückstellen.

## 8. Abhängigkeiten und Downgrades
- Resolver prüft transitive Abhängigkeiten, API-Contract-Ranges, Plattform/Host, Daten-Schemas, Patch-Reihenfolge.
- Breaking Changes und fehlende Migrationspfade klar blockieren.
- Update einer einzelnen Komponente darf nicht stillschweigend ihre abhängigen Module deaktivieren.
- Downgrade nur mit kompatiblem Schema oder Snapshot; keine automatische verlustbehaftete Rückkonvertierung.

## 9. GitHub-Entwicklungsintegration
Optional: Issues, PRs, Branches, Actions, CI-Status, Release Builder, Changelog und Deployment. Schreibzugriff auf GitHub wird von der reinen Updatefunktion getrennt. Veröffentlichungen erfordern eigene Rechte und explizite Freigaben.

## 10. Agenten
Ein Agent darf Updates recherchieren, Pläne erstellen, Tests ausführen und Freigabe anfordern. `update.apply`, `update.rollback`, `release.publish` und GitHub-Schreiboperationen erfordern privilegierte Scopes und Audit. Agenten dürfen Nutzerzustimmung niemals simulieren.

## 11. Eigene Dokumentationspflicht
Vollständiger Human-Betriebsleitfaden, Agentenleitfaden, bei API Human-API- und AI-API-Dokumentation; separate Installations-, Recovery-, Sicherheits-, Debugging- und Troubleshooting-Kapitel in DE und EN.

## 12. Abnahmetests
- Normales Patchupdate; API-kompatibles Modulupdate; Breaking-Major-Version blockiert.
- Fehlende/inkonsistente Signatur oder Hash blockiert Installation.
- Defektes Archiv, Timeout oder GitHub-Rate-Limit wird sicher behandelt.
- Fehlende optionale und erforderliche Abhängigkeit.
- Schemaänderung mit Staging, Test, Backup und Rollback.
- Unterbrochener Download, unterbrochene Installation und gleichzeitiger Updateversuch.
- Private GitHub-Quelle ohne Rechte; keine Token-Leaks.
- Abweichende Dokumentations- oder Übersetzungsversion.
- Herkunftsprüfung schlägt an und verhindert Veröffentlichung.

## 13. Offen
Paketformat, Signaturverfahren, Update-/Build-Attestation-Konvention, konkrete GitHub-App-Berechtigungen, Rollback-Backend und Releaseautomatisierung werden per ADR und Prototyp entschieden. Die hier beschriebene Architektur ist keine derzeit aktive Updatefunktion.
