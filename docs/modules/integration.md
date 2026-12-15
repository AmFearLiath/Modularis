# Modulinteraktion und Integrationen

## Ziel
Module bleiben für sich sinnvoll nutzbar und entdecken andere Systeme über versionierte Capabilities. Integrationen sind bewusst implementierte Bausteine, keine stillen Abhängigkeiten.

## Grundmodell
```text
Breeding --- exposes: breeding.v1
Research --- exposes: research.v1
Integration: breeding-research
  requires breeding.v1, research.v1
  provides unlock.research-breeding.v1
```

Wenn Research fehlt, kann das Breeding-Modul trotzdem Tiere züchten; lediglich das optionale Forschungsfeature entfällt. Fehler dürfen sich nicht zu Datenverlust oder Abstürzen fortpflanzen.

## Technische Regeln
- Keine Imports aus privaten Verzeichnissen anderer Module.
- Service API mit Version-/Capability-Aushandlung.
- Events sind typisiert; Event-Handler definieren Idempotenz und Fehlerbehandlung.
- Schnittstellen deklarieren Datenzugriff, Schreibrechte und Audit.
- Optionaler Integrationszustand wird in UI klar angezeigt.
- Bei Entfernen eines Moduls Referenzen, Datenkonvertierung und Savegame-Auswirkungen vorab anzeigen.
- Reproduzierbare Tests für Installiert/Fehlt/Falsche Version/Deaktiviert/Fehler.

## Integrationsmuster
- **Service:** Abfrage konkreter Fähigkeiten.
- **Event:** Reaktion auf abgeschlossene Aktionen wie `quest.completed`.
- **Command:** Autorisierte Operation wie `building.unlock`.
- **Schema Contribution:** Zusätzliche validierbare Felder/Typen ohne private Patches.
- **UI Contribution:** Neue Ansicht/Tab/Inspector.
- **Agent Tool:** Registrierte Operation mit gleichem Service-Backend und kontrollierten Rechten.

## Beispiel eines Cross-Module-Workflows
Quest abgeschlossen → Event → Progression Integration validiert Vorgaben → Freischaltungs-Command → Building Registry aktiviert Baukategorie → UI zeigt lokalisierte Benachrichtigung → Savegame speichert neuen Zustand. Jeder Schritt hat Tests und Fehlerfälle. Bei fehlendem Building-Modul muss die Integration entweder deaktiviert bleiben oder die definierte Alternative nutzen.

## Abnahme
Mindestens eine echte Integration, ein Missing-Dependency-Test, ein Schema-Konflikttest und ein Rollback-/Recovery-Test.
