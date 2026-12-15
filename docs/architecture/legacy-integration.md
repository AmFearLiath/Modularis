# Legacy Integration & Module Migration

Status: Konzeptionsphase vom Projekteigentümer bestätigt; technische Detailentscheidungen offen.

## Ziel und Grenzen
Bestehende eigenständige Systeme aus Emberwild und anderen Projekten sollen nach überprüfter Herkunft als universelle Module nutzbar werden. Keine Übernahme oder Portierung ursprünglicher ASHFALL-Bestandteile oder ihrer Ableitungen gemäß ADR-0001. Unklare Herkunft blockiert jede Integration einschließlich externer Adapter und Referenztests. Keine automatische Freigabe durch Sprachwechsel. ADR-0003 bis ADR-0006 gelten unverändert.

## Inventarisierung
Pro Kandidat Repository, Commit, Pfade, Eigentümer, Lizenz, Herkunftsnachweise, transitive Abhängigkeiten, Sprache, Laufzeit, Datenmodelle, APIs, UI, Assets, Tests, Spielkopplung, Sicherheitsbedarf, Ressourcenbedarf und bekannte Fehler erfassen. Herkunft je Bestandteil bewerten: freigegeben, ungeklärt, ausgeschlossen. Nur freigegebene Bestandteile weiterverarbeiten. Keine tatsächliche Freigabe ohne Belege.

## Strategien
1. Direkte Wiederverwendung kompatibler freigegebener Komponenten.
2. Externer Adapter für freigegebene Legacy-Laufzeiten mit versionierten IPC/API-Verträgen, minimalen Rechten und Supervisor-Integration.
3. Native Rust-Portierung performancekritischer Logik; TypeScript für geeignete Oberflächen.
4. Neuimplementierung anhand zulässiger unabhängiger fachlicher Anforderungen, wenn vorhandener Code ungeeignet ist.
5. Ausschluss bei fehlender Herkunftsfreigabe, unvertretbaren Abhängigkeiten oder fehlendem Nutzen.

## Migrationsablauf und Gates
Inventar → Herkunftsfreigabe → fachlicher Vertrag → Strategieentscheidung → Referenztests → Implementierung → Datenmigration → Vergleich → Sicherheits-/Performanceprüfung → Freigabe → kontrollierte Aktivierung → Nachkontrolle. Jeder Schritt dokumentiert Eingaben, Ergebnisse, Verantwortlichkeit und offene Risiken. Keine automatische Produktionsaktivierung.

## Universalisierung
Spielbezogene Inhalte, Regeln und Konfigurationen von generischen Mechanismen trennen. Keine Emberwild-spezifischen Annahmen im Core. Stabile markenneutrale IDs, explizite Capabilities, öffentliche Commands/Events, keine privaten Cross-Module-Imports. Optionale Integrationspakete für gekoppelte Systeme. Beispielkandidaten: Quest/Ziele, Forschung, Skills, Genetik/Zucht, Rezepte, Inventar, Wirtschaft, Konstruktion; keine Aussage über tatsächlichen Bestand oder Freigabe.

## Adapter und Betrieb
Legacy-Dienste als optional installierbare, separat überwachte Worker. Manifest deklariert Laufzeit, Version, Abhängigkeiten, Rechte, Ressourcen, Health Checks und Recovery. Keine synchrone IPC im kritischen Framepfad ohne gemessene Eignung. Timeouts, Backpressure, idempotente Operationen, Fehlerübersetzung, Checkpoints und Quarantäne. Adapter dürfen weder Provenance noch Sicherheitsregeln umgehen. Keine Pflicht-Legacy-Laufzeit im exportierten Spiel.

## Datenmigration (DB First)
Quellschema und Zielversion erfassen, stabile ID-Zuordnung, Referenzen, Einheiten, Lokalisierung, Nullwerte und Präzision definieren. Dry Run mit Bericht, Backup, Staging, Validierung, autorisierte transaktionale Aktivierung. Assets per Integritätsmetadaten referenzieren. Unbekannte Felder nicht still verwerfen. Wiederholbarkeit, Konflikte, Abbruch, Restore und Rollback testen; Originaldaten unverändert bewahren. Pro Datenklasse eine autoritative Quelle; keine unkontrollierten Dual Writes.

## Referenz- und Vergleichstests
Nur freigegebene Referenzimplementierungen und Testdaten verwenden. Golden Fixtures, Randfälle, Fehlerfälle, deterministische Seeds, Invarianten, numerische Toleranzen und bekannte Abweichungen dokumentieren. Parallelvergleich ohne doppelte externe Seiteneffekte. CPU/GPU-Framezeiten, Latenzperzentile, RAM, Durchsatz und Skalierung auf reproduzierbarer Hardware messen. Korrektheit vor Performance; Verbesserungen gegenüber Referenz explizit dokumentieren.

## Austausch und Rückfall
Kompatibilitätsmatrix und versionierte Verträge; Shadow-Tests mit isolierten Daten, kontrollierter Wechsel nach Freigabe, Health Checks und Monitoring. Rollback umfasst kompatible Datenstände und Implementierung; irreversible Migrationen gesondert freigeben. Legacy-Adapter erst nach bestätigter Stabilität und dokumentiertem Supportende entfernen.

## Dokumentation und Abnahme
Jedes installierbare Modul erhält vollständige getrennte Menschen- und KI-Dokumentation DE/EN; öffentliche APIs zusätzlich getrennte API-Dokumentationen DE/EN. Herkunft, Migrationsbericht, Kompatibilität, Tests, Betrieb, Fehlerbehandlung und Rückfall dokumentieren. Release-Gates gemäß Modulstandard. Keine Platzhalter als erfüllte Dokumentation.

## Optionales zukünftiges Migrationswerkzeug
Editor-Contribution für Inventar, Herkunftsbelege, Abhängigkeitsgraph, Schema-Mapping, Dry Run, Vergleichsberichte und autorisierte Migration. CLI und Agenten nutzen dieselben Verträge. KI darf Vorschläge erstellen, aber keine Herkunftsfreigabe erfinden oder Schutzregeln umgehen. Werkzeug ist Konzept, keine implementierte Funktion.

## Reihenfolge
Zunächst Core-, Host-, Storage- und SDK-Verträge spezifizieren. Danach repräsentatives freigegebenes Pilotmodul wählen, Migration und Adapter testen, Erkenntnisse in Standards zurückführen und erst dann weitere Module priorisieren. Tatsächliche Emberwild-Inventarisierung und Herkunftsprüfung stehen aus.
