# Reifensuchapp


entwickelt zur Anwendung in KFZ-Werkstätten um Kunden bzw. Fahrzeugdaten zu verwalten.
Im speziellen ist das Programm dafür auslegt die Lagerung der Räder / Reifen zu verwalten, durchsuchen und zu vereinfachen.

Das Programm ermöglicht es mit der Sucheingabe von Kundendaten (Kennzeichen, Name und Lagerplatz) die Datenbank zu durchsuchen und jede übereinstimmung anzuzeigen.

## Anwendung

Das Öffnen des webbasierten Programms führt zur Startseite, auf dieser gibt es 4 Interaktionsmöglichkeiten 

 - Radwechsel
 - Auslagern
 - Neueinlagerung
 - eingabe in die Suchleiste

Diese Interaktionsmöglichkeiten sind auf den Arbeitsablauf der KFZ-Werkstatt angepasst.

### Radwechsel
Wird benutzt wenn ein Radwechsel durchgerführt wird und die Räder in Werkstatt einglagert sind.

Durch klicken des Knopfes öffnet sich ein Formular indem Kundendaten, Fahrzeugdaten und relevante Daten zu Räder und Reifen vom Benutzer eingeben müssen.

Diese Daten werden bei absenden des Formulars in die CSV datei eingefügt und sind dadurch durch die Sucheingabe auf der Startseite suchbar.

Daten die durch dieses Formular gesichert werden bekommen eine Tätigkeitsvariable zugeschrieben die mit in der CSV Datei gespeichert wird und in den Suchergebnissen sichtbar wird.

Nach absenden des Formulars öffnet sich eine neue Website die für den Kunden relevante Daten auflistet und so einen "Beleg" darstellt. Dieser kann per Tastenkombination Windows(STRG + P) oder MacOS(CMD + P) ausgedruckt und dem Kunden überreicht werden.

### Auslagern
Wird benutzt wenn ein Radwechsel durchgerführt wird und die Räder/Reifen in Werkstatt einglagert sind, der Kunde die Räder aber nicht mehr einlagert haben möchte.

### Neueinlagerung
Wird benutzt wenn neu angelieferte Räder/Reifen in das Lager der Werkstatt eingelagert werden sollen. Hierfür muss vorher ein leerer Lagerplatz bekannt sein der dann im Formular mit den restlichen Daten gesichert wird.





## verwendete Technologien, Sprachen
 - Python
 - Flask
 - HTML
 - CSS
 - CSV



 # Noch fehlende Features

 - Lagerplatz reservierung
 - Lagerplatz counter auf Startseite (freie Plätze von Gesamt)
 - Freie Lagerplätze in eigener CSV Datei verwalten
 - 

811pDVCiryRGPjv


## Frei Plätze
Plätze können diese Zustände haben:
- besetzt
- frei
- reserviert


