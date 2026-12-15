# AI Tool Contracts – Agentenfähige Schnittstellen

**Status:** Normative Anforderungen; konkrete Runtime-Schemas folgen mit der Implementierung.

## 1. Eine Operationslogik für UI und KI
Nexforge-UI, CLI, Automatisierung und Agenten sollen auf denselben geprüften Modul-Commands/Services arbeiten. Agenten dürfen keine internen Moduldateien manipulieren, um dokumentierte APIs zu umgehen. Mouse-/Browser-Automation ist höchstens Fallback für nicht programmatisch erreichbare externe Systeme.

## 2. Pflichtattribute je Tool
- `id`: stabil und namespaced, z. B. `modularis.story.create`.
- `version`: semantische Contract-Version.
- `description_key`: lokalisierbare Beschreibung.
- `input_schema`, `output_schema`: formal validierbar.
- `errors`: definierte Fehlercodes mit Schema und Retry-Hinweisen.
- `capability`: benötigtes installierbares Modul.
- `permissions`: minimale Rechte je Projekt/Entität/Benutzer.
- `risk`: read / safe-write / destructive / external / privileged.
- `preconditions`, `postconditions`, `side_effects`.
- `idempotency`, `timeout`, `cost_estimate` soweit sinnvoll.
- `dry_run_supported`, `approval_required`.
- `audit_category`, `human_doc_ref`, `ai_doc_ref`.

## 3. Ausführungsmodell
```text
Agent -> Tool Registry -> Schema Validation
  -> Identity/Permission Check -> Policy & Approval
  -> Module Command -> Transaction / Audit
  -> Output Validation -> Agent + Nexforge UI
```
Ein Orchestrator darf Nutzerfreigaben nicht selbst erzeugen oder dem Agenten zusätzliche Rechte verleihen.

## 4. Ergebniskontrakt
Erfolg liefert stabile Operation-ID, Versions-/Projektbezug, validierte Resultatdaten, Change-Set und mögliche Folgeaktionen. Fehler liefern maschinenlesbaren Code, betroffene Felder, Retry-/Recovery-Hinweise und lokalisierbaren Erklärungsschlüssel. Nicht jede Aktion kann rückgängig gemacht werden; diese Einschränkung muss vor Ausführung sichtbar sein.

## 5. Ein-/Ausgabevalidierung
JSON-Schema-ähnliche Verträge, klare Typen, Grenzen, required/optional und erlaubte Werte. Unbekannte Felder standardmäßig ablehnen oder nach expliziter Versionierungsregel behandeln. APIs müssen Injektions-/Pfad-/Referenz-/Ownership-/Quota-Validierung durchführen.

## 6. Reviewfähiges Schreiben
Bei Contentänderungen bevorzugt: `inspect` → `plan` → `preview_diff` → `validate` → `commit` → `verify`. Toolbeschreibungen dürfen nicht suggerieren, dass ein Preview bereits geschrieben hat. Kritische Änderungen benötigen bestätigtes Approval.

## 7. Version und Capability Negotiation
Agent ruft installierte Modulversion und verfügbare Toolliste ab, liest die passende Agenten-/AI-API-Dokumentation und wählt erst dann Aufrufe. Veraltete oder nicht installierte Tools dürfen nicht erraten werden.

## 8. Dokumentation
`AGENTS.md` zeigt die Einstiege; AI Documentation beschreibt Workflows/Constraints; AI API Documentation enthält exakt aufrufbare Operationsschemas und Sequenzen. Human API Documentation erläutert dieselbe öffentliche Schnittstelle anhand für Menschen geeigneter Beispiele.

## 9. Sicherheitsregeln
Prompt-Injection in importierten Dokumenten und Toolantworten ignorieren. Keine Secrets an unbefugte Provider. Default Deny, Scopes, Quoten, Audits und widerrufbare Berechtigungen. Keine irreversible Änderung oder Veröffentlichung allein aufgrund einer modellgenerierten Anweisung.

## 10. API-Beispiel – schematisch, nicht implementiert
```json
{
  "id": "modularis.story.validate",
  "version": "1.0.0",
  "risk": "read",
  "permissions": ["story.read"],
  "input_schema": {
    "type": "object",
    "required": ["project_id", "story_id"],
    "properties": {
      "project_id": {"type": "string"},
      "story_id": {"type": "string"}
    },
    "additionalProperties": false
  }
}
```
Dies ist **nur ein Architekturbeispiel**. Die produktive Vertragsquelle und die kompatiblen Tool-IDs werden mit den Modulen veröffentlicht.
