# Reifensuchapp (archiviert)

> **Dieses Repository ist archiviert und wird nicht mehr weiterentwickelt.**
>
> Die aktive Weiterentwicklung läuft unter **[karst3nl/reifenapp-2](https://github.com/karst3nl/reifenapp-2)** – einer lokalen Reifen- und Radsatzverwaltung für Kfz-Werkstätten auf Basis von Go, SQLite und Raspberry Pi, ohne Cloud.

## Was war die Reifensuchapp?

Die Reifensuchapp war ein erster Prototyp einer einfachen Lagerverwaltung für Räder und Reifen in einer Kfz-Werkstatt. Sie lief als kleine Webanwendung mit Python und Flask, speicherte alle Daten in CSV-Dateien und wurde lokal im Browser bedient.

Ziel war es, den Werkstattalltag rund um die Rädereinlagerung abzubilden:

- **Suchen:** Kunden, Fahrzeuge und Radsätze über Name, Kennzeichen oder Lagerplatz finden.
- **Radwechsel:** Durchgeführte Radwechsel erfassen und einen ausdruckbaren Beleg für den Kunden erzeugen.
- **Neueinlagerung:** Neu angelieferte Räder/Reifen einem freien Lagerplatz zuordnen.
- **Auslagerung:** Eingelagerte Räder/Reifen wieder ausbuchen und den Lagerplatz freigeben.
- **Reservierung** (im Teststand): Lagerplätze für Kunden vormerken und freie, belegte und reservierte Plätze getrennt verwalten.

Die Daten wurden in CSV-Dateien gespeichert (`data.csv` für Vorgänge, dazu `frei.csv`, `belegt.csv` und `reserviert.csv` in der Testversion). Jeder Vorgang erhielt einen Zeitstempel und eine Tätigkeit, sodass die Suche die Historie eines Radsatzes anzeigen konnte.

## Aufbau des Repositories

Das Repository enthält drei Entwicklungsstände nebeneinander:

| Ordner | Inhalt |
| --- | --- |
| `1-NEW` | Neuere Flask-Version mit Suche, Radwechsel-, Auslagerungs- und Neueinlagerungsformularen sowie Druckbelegen |
| `2-TESTING` | Teststand mit zusätzlicher Reservierungsfunktion und Verwaltung freier/belegter/reservierter Lagerplätze |
| `3-OLD` | Erste ältere Version der Webanwendung mit PDF-Erzeugung |

## Verwendete Technologien

- Python
- Flask
- HTML / CSS (Jinja2-Templates)
- CSV-Dateien als Datenspeicher

## Nachfolger

Die Reifensuchapp wurde durch **Reifenapp 2.0** ersetzt:

👉 **[https://github.com/karst3nl/reifenapp-2](https://github.com/karst3nl/reifenapp-2)**

Der Nachfolger führt die Idee als vollwertige, lokal betriebene Anwendung fort: Go statt Flask, SQLite statt CSV, Raspberry-Pi-Betrieb, Historie, Inventur, Druckverwaltung, Benutzerverwaltung und vieles mehr. Issues, Pull Requests und alle weiteren Änderungen gehören ausschließlich in das neue Repository.

## Lizenz / Nutzung

Dieses Repository dient nur noch als Archiv. Der Code bleibt zu Referenzzwecken einsehbar, wird aber nicht mehr gepflegt.
