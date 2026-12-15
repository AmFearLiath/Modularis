# Gemeinsames Daten- und Transaktionsmodell

Status: Architekturentwurf zur Review. Speichertechnologie und Protokolle bleiben offen.

## Eigentum und Identität
Jede Entität besitzt stabile sprachneutrale ID, Projekt-/Namespace-Scope, Schema-ID/-Version, Revision, Provenance und Publikationsstatus. Ein fachlich zuständiges Modul ist autoritative Quelle; andere Module referenzieren IDs oder nutzen Services. Ableitungen und Indizes sind regenerierbar. Content, Runtime, Savegames, Plattformdaten, Audit und Dokumentation sind getrennte Datenklassen.

## Operationen
UI, CLI und Agenten nutzen denselben Command-Pfad: inspect → plan → preview → validate → authorize → commit → verify. Preview verändert keine produktiven Daten. Ein Change Set enthält Operation-ID, Actor, Scope, erwartete Revisionen, Änderungen, Referenzen, Schema-Versionen und Seiteneffekte. Commit prüft Rechte und Revisionen erneut; abgelaufene Vorschauen werden verworfen. Idempotency-Key verhindert doppelte Anwendung; Fehler sind typisiert und lokalisiert.

## Konsistenz und Nebenläufigkeit
Optimistische Revisionen als Standardentwurf; Konflikte explizit anzeigen, niemals still überschreiben. Für lange Generatorläufe isolierte Entwürfe und begrenzte Ressourcenreservierung. Mehrere Agenten dürfen unabhängige Entitäten bearbeiten. Merge nur bei fachlich nachweisbarer Verträglichkeit; ansonsten Review. Transaktionen innerhalb einer konsistenten Storage-Grenze atomar; über externe Systeme hinweg dokumentierte Kompensation, kein vorgetäuschtes globales ACID. Events erst nach dauerhaftem Commit, mit deduplizierbarer ID und definierter Zustellsemantik.

## Undo, Recovery und Referenzen
Undo/Redo sind autorisierte neue Operationen mit Revisionsprüfung; keine Umgehung späterer Änderungen. Irreversible externe Effekte vorab markieren. Löschungen prüfen eingehende Referenzen; Restrict, explizites Cascade oder fachlich erlaubtes Detach. Keine stillen Datenverluste. Checkpoints und Backups sichern zusammengehörige Daten und Paketversionen. Migration auf Kopien validieren, bei Fehler konsistenten Snapshot wiederherstellen.

## Offline und Synchronisation
Lokale Projekte ohne Cloudpflicht. Synchronisation optional; Offline-Änderungen behalten Basisrevision und Herkunft. Konflikte werden fachlich aufgelöst. Secrets nie in synchronisierte Content-Pakete. Publikations- und Spoilerfilter auch für Exporte und Agentenkontext.

## Abnahme
Konkurrierende UI-/Agentenänderung, veralteter Preview, doppelte Operation, Prozessabbruch, fehlende Referenz, Undo nach Fremdänderung, Migration mit Rollback, Offline-Konflikt, Cross-Project-Zugriff und reproduzierbarer Export. Konkrete Schemaformate, Datenbank und Eventtransport folgen per ADR.
