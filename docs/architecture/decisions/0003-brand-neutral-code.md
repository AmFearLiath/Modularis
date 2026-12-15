# ADR-0003: Markenunabhängiger Quellcode

Status: accepted · 2026-12-15

## Entscheidung
Auf ausdrückliche Vorgabe des Projekteigentümers dürfen Modularis, Nexforge und Worldweaver nicht im Quellcode vorkommen, insbesondere nicht in Klassen, Interfaces, Funktionen, Variablen oder Objektnamen. Die Regel gilt unabhängig von Groß-/Kleinschreibung und auch für zusammengesetzte Namen. Dokumentationen und Beschreibungen dürfen die Produktnamen verwenden.

## Konkretisierung
Technische Namespaces, Packages, Dateien, Verzeichnisse, Datenbankschemata, API-Routen, Events, Modul-/Service-IDs und Umgebungsvariablen werden ebenfalls fachlich und markenneutral benannt. Keine absichtlich markenbezogenen Abkürzungen. Sichtbare Produktbezeichnungen werden ausschließlich aus deklarativen Branding-/Lokalisierungsressourcen außerhalb des Quellcodes geladen. Technische IDs bleiben bei Rebranding unverändert. Dokumentationspfade und Repository-Namen sind keine technischen Laufzeitidentitäten.

## Beispiele
PlatformCore statt ModularisCore; EditorShell statt NexforgeEditor; WorldGenerator statt WorldweaverGenerator; world.generate statt worldweaver.generate.

## Durchsetzung
Vor erster Implementierung CI-Prüfung für Quellcode einschließlich Kommentare, Tests und generierten eigenen Code sowie technische Identifikatoren einrichten. Markenbegriffe für die Prüfung aus separater Policy-Ressource laden. Dokumentation, deklarative Branding-Ressourcen und unveränderte Drittanbieterartefakte getrennt behandeln; keine pauschalen Ausnahmen für eigenen Code. Verstöße blockieren Releases. Testfälle für Schreibvarianten, zusammengesetzte Namen, zulässige Dokumentation und Branding-Wechsel vorsehen.

## Konsequenzen
Keine technische Umbenennung bei Produkt-Rebranding. Die konkrete Linter-Implementierung folgt mit dem Technologie-Stack; derzeit existiert kein Laufzeitcode.
