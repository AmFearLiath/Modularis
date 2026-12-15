# ADR-0006: Hybride Datenhaltung – DB First

Status: accepted · 2026-12-15

## Entscheidung
Der Projekteigentümer bestätigt Hybrid / DB First. Strukturierte fachliche Projektdaten werden primär in einer Datenbank verwaltet. Dateien bleiben für Assets, Manifeste, Konfiguration, Austauschformate und versionierbare Ressourcen vorgesehen. Pro Datenklasse und Projekt gibt es eine eindeutig autoritative Quelle; Exporte und Indizes sind keine konkurrierenden Primärquellen. Lokale Nutzung ohne verpflichtenden Server oder Cloud bleibt möglich.

## Konsequenzen
Versionierte Storage-Verträge, Transaktionen, Revisionen, Migrationen, referenzielle Integrität, Backup und Recovery gelten gemäß bestehendem Transaktionsentwurf. Binärressourcen werden über stabile IDs und Integritätsmetadaten referenziert; Datenbank und Asset-Bestand müssen konsistent gesichert werden. Gemeinsame Serverprojekte und Offline-Synchronisation benötigen explizite Konfliktregeln. SQLite und PostgreSQL bleiben Kandidaten, nicht verbindlich ausgewählt. Keine Pflicht, Datenbankdateien direkt in Git zu versionieren; deterministische Exporte können Review und Versionsvergleich unterstützen.

## Alternativen und Validierung
Reine Datei- und reine Datenbankarchitektur wurden zugunsten Hybrid / DB First nicht gewählt. Tests für lokale Projekte, konkurrierende Änderungen, Asset-Referenzen, Backup/Restore, Migration, deterministischen Export und Host-Kompatibilität. Konkrete Datenbankprodukte, Schema- und Synchronisationsprotokolle folgen separat.
