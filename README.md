# Reifensuchapp


entwickelt zur Anwendung in KFZ-Werkstätten um Kunden bzw. Fahrzeugdaten zu verwalten.
Im speziellen ist das Programm dafür auslegt die Lagerung der Räder / Reifen zu verwalten und zu durchsuchen.

Das Programm ermöglicht es mit der Sucheingabe von Kundendaten (Kennzeichen und Name) die Datenbank zu durchsuchen und jede übereinstimmung anzuzeigen.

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

### Auslagern
Wird benutzt wenn ein Radwechsel durchgerführt wird und die Räder in Werkstatt einglagert sind, der Kunde die Räder aber nicht mehr einlagert haben möchte.






## verwendete Technologien, Sprachen
 - Python
 - Flask
 - HTML
 - CSS
 - CSV