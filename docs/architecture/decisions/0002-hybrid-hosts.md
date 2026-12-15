# ADR-0002: Hybride Hostarchitektur

Status: accepted · Datum: 2026-12-15

## Kontext und Entscheidung
Der Projekteigentümer entscheidet sich ausdrücklich für Hybrid von Anfang an. Modularis erhält gemeinsame hostneutrale Verträge für Desktop, Browser, Server und Headless-CLI. Nexforge und Worldweaver dürfen native Hostfähigkeiten nutzen, ohne generische Module an einen Host zu binden. Keine Pflicht, alle Hosts gleichzeitig vollständig auszuliefern.

## Konsequenzen
Host-Adapter deklarieren Capabilities (Dateisystem, GPU, Prozesse, Netzwerk, Secret Store, Storage). Module deklarieren erforderliche/optionale Hostfähigkeiten. Fehlende Fähigkeiten werden vor Aktivierung erkannt; keine unsicheren Browser-Workarounds. Gemeinsame Commands, Schemas, Rechte und Dokumentation; UI und Runtime können hostspezifische Implementierungen besitzen. Lokale Nutzung ohne Cloudpflicht bleibt möglich.

## Alternativen
Desktop First und Web First als alleinige Architekturgrundlage wurden zugunsten Hybrid nicht gewählt. Konkrete Auslieferungsreihenfolge bleibt offen.

## Sicherheit und Tests
Hostzugriff ausschließlich über autorisierte Adapter. Cross-host-Vertragstests, fehlende Capability, Offlinebetrieb, Secret-Isolation, Headless-Commands und nachvollziehbare Host-Kompatibilität. Programmiersprache, Framework, Rendering, IPC und Speicher bleiben Gegenstand weiterer ADRs.
