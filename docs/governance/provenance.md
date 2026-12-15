# Zero ASHFALL – Herkunft und Rechte

## Verbindlicher Ausschluss
Keine originalen ASHFALL-Quelldateien, Implementierungen, Modelle, Animationen, Texturen, Sounds, Storys, Weltbezeichnungen, Quests, Gegenstandsdaten oder anderweitigen Bestandteile in Modularis übernehmen. Das gilt auch für umbenannte oder verschobene Dateien und abgeleitete Codebestandteile.

## Erlaubte Wiederverwendung
Alle vom Projekteigentümer selbst entwickelten Komponenten **außerhalb** des ursprünglichen ASHFALL-Pakets sind grundsätzlich für Modularis verfügbar. Vor einer Übernahme muss geprüft werden, ob die Komponente noch auf ASHFALL-Code, -Assets oder -Daten angewiesen ist. Solche Abhängigkeiten durch neue eigenständige Implementierungen ersetzen.

## Drittanbieter
Externe Bibliotheken, Assets oder Formate separat hinsichtlich Lizenz, Besitzrechten, Redistribution, Sicherheit und Kompatibilität prüfen. Allgemeine technische Konzepte dürfen eigenständig implementiert werden.

## Aufnahmeprozess
1. Quelle, Revision, Eigentümer, Lizenz, Original- und Zielpfad erfassen.
2. Originales ASHFALL-Paket anhand Pfad/Hash/Inhalt und des Dependency-Graphen ausschließen.
3. Auch transitive Abhängigkeiten und eingebettete Datensätze prüfen.
4. Eigenständige Implementierung oder lizenzgeprüfte Drittkomponente bereitstellen.
5. Test, Nachweis, Prüfdatum und verantwortlichen Prüfer dokumentieren.
6. Status vor Veröffentlichung durch Release-Gate erzwingen.

## Statuswerte
`original`, `verified-owned`, `third-party-cleared`, `pending-review`, `rejected`. Die letzten zwei dürfen nicht in Distributionen landen.

## Wichtig
Ein statischer Vergleich allein beweist keine vollständige Herkunft; manuelle Prüfung ist Teil der Abnahme. Keine Git-Historie von ASHFALL oder eine Kopie des Emberwild-Repositories importieren. Die Bereinigung von Emberwild bleibt ein separates Projekt.
