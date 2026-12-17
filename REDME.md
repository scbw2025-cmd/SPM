
--- bekommen:(lastenheft):
- eine gui indem man eine json datei auswählen kann um es mit dem Mock datei zu testen lassen 
- und der ergebnis mit der zeit angabe in der ausgabe sehen 
- und als verlauf dokumentation zu haben um es später kontrollieren kann.

--- Technische vorhandelung:
- programmierungssprache: python 3.14
- drezeitige system: Linux ubunto
- Mock datei als simulierte echt Gräte

--- pflichtenheft:

- 
- 
- 
- 
- 


--- furture:
-auswahl der test dauer und der test runde
-manuel und automatische stop taste um den prozess zu beenden
-sollwert und mess wert auswahlbar oder eintragbar
-den ergebnissliste live anzeigen in der GUI 
-filter anwenden zum den bestimmte arrangement zu sehen
-den ganze datei auswahl liste ode dropdown
-farbige ergebniss result um den resultat schnell erkenntbar machen
-mehr ifi in gui: aktuelle test über welche ausgewählte datei und laufzeit bzw wiederholzeit läuft


--- ordner:
SPM :
|
|__ mein.py
|__ README.md
|
|__gui/gui.py
|
|__mock/mock1.py
|
|__json/sp1_12v.json
|
|__wb/wb.py
|
|__results/test.txt


--- Datenfluss:
--> main.py: started der program --> GUI: JSON Auswahl zum test Start --> Test Button: startet den MOCK datei als MESS wert mit JASON datei als SOLL wert vergleichen -->WB: vergleicht soll und der mess werte und schieckt den ergebnissan an der GUI ausgabe --> und speichert es in der Result mit der zeit angaben 




mit funktion:
import tkinter as tk
from datetime import datetime


# FUNKTION 1 – Berechnung
def berechnen(eingabe):
    ergebnis = eingabe * 2
    return ergebnis


# FUNKTION 2 – Timestamp
def timestamp_erfassen():
    timestamp = datetime.now()
    return timestamp


# FUNKTION 3 – GUI-Aktion
def starten():
    eingabe = float(eingabefeld.get())

    ergebnis = berechnen(eingabe)
    timestamp = timestamp_erfassen()

    ausgabe.config(
        text=f"Ergebnis: {ergebnis}\nTimestamp: {timestamp}"
    )


# GUI
fenster = tk.Tk()
fenster.title("Ereigniserfassung")
fenster.geometry("400x250")

eingabefeld = tk.Entry(fenster)
eingabefeld.pack(pady=10)

button = tk.Button(
    fenster,
    text="Berechnen",
    command=starten
)
button.pack(pady=10)

ausgabe = tk.Label(fenster, text="Ergebnis erscheint hier")
ausgabe.pack(pady=10)

fenster.mainloop()









mit klasse für mehrere werte:
import tkinter as tk
from datetime import datetime


class Ereigniserfassung:

    # Konstruktor
    def __init__(self, fenster):
        self.fenster = fenster

        self.fenster.title("Ereigniserfassung")
        self.fenster.geometry("400x250")

        # GUI-Elemente
        self.eingabefeld = tk.Entry(self.fenster)
        self.eingabefeld.pack(pady=10)

        self.button = tk.Button(
            self.fenster,
            text="Berechnen",
            command=self.starten
        )
        self.button.pack(pady=10)

        self.ausgabe = tk.Label(
            self.fenster,
            text="Ergebnis erscheint hier"
        )
        self.ausgabe.pack(pady=10)

    # Methode 1 – Berechnung
    def berechnen(self, eingabe):
        ergebnis = eingabe * 2
        return ergebnis

    # Methode 2 – Timestamp
    def timestamp_erfassen(self):
        timestamp = datetime.now()
        return timestamp

    # Methode 3 – GUI-Aktion
    def starten(self):
        eingabe = float(self.eingabefeld.get())

        ergebnis = self.berechnen(eingabe)
        timestamp = self.timestamp_erfassen()

        self.ausgabe.config(
            text=f"Ergebnis: {ergebnis}\nTimestamp: {timestamp}"
        )


# GUI starten
fenster = tk.Tk()

app = Ereigniserfassung(fenster)

fenster.mainloop()







mit JSON berechnungen möglichkeit:

Ereigniserfassung/
│
├── main.py
└── berechnung.json


__berechnung.json
{
    "multiplikator": 2
}

__main.py
import tkinter as tk
import json
from datetime import datetime


class Ereigniserfassung:

    # Konstruktor
    def __init__(self, fenster):
        self.fenster = fenster

        self.fenster.title("Ereigniserfassung")
        self.fenster.geometry("400x250")

        # GUI-Elemente
        self.eingabefeld = tk.Entry(self.fenster)
        self.eingabefeld.pack(pady=10)

        self.button = tk.Button(
            self.fenster,
            text="Berechnen",
            command=self.starten
        )
        self.button.pack(pady=10)

        self.ausgabe = tk.Label(
            self.fenster,
            text="Ergebnis erscheint hier"
        )
        self.ausgabe.pack(pady=10)

    # Methode 1 – Berechnung mit JSON
    def berechnen(self, eingabe):

        with open("berechnung.json", "r") as datei:
            daten = json.load(datei)

        ergebnis = eingabe * daten["multiplikator"]

        return ergebnis

    # Methode 2 – Timestamp
    def timestamp_erfassen(self):
        timestamp = datetime.now()
        return timestamp

    # Methode 3 – GUI-Aktion
    def starten(self):
        eingabe = float(self.eingabefeld.get())

        ergebnis = self.berechnen(eingabe)
        timestamp = self.timestamp_erfassen()

        self.ausgabe.config(
            text=f"Ergebnis: {ergebnis}\nTimestamp: {timestamp}"
        )


# GUI starten
fenster = tk.Tk()

app = Ereigniserfassung(fenster)

fenster.mainloop()






| Komponente | Aufgabe |
|---|---|
| Klasse `Ereigniserfassung` | Verwaltet die Anwendung |
| `berechnung.json` | Speichert Berechnungsparameter |
| `berechnen()` | Liest JSON und berechnet |
| `timestamp_erfassen()` | Erfasst den Zeitpunkt |
| `starten()` | Verbindet Eingabe, Berechnung und Ausgabe |
| `tkinter` | Stellt die GUI bereit |





mit json und mock:

Ereigniserfassung/
│
├── main.py
├── berechnung.json
└── mock.py


__{
    "multiplikator": 2
}

__mock:
from datetime import datetime


def timestamp_senden(ergebnis):

    timestamp = datetime.now()

    daten = {
        "ergebnis": ergebnis,
        "timestamp": str(timestamp)
    }

    return daten





__.py

import tkinter as tk
import json

from mock import timestamp_senden


class Ereigniserfassung:

    # Konstruktor
    def __init__(self, fenster):

        self.fenster = fenster

        self.fenster.title("Ereigniserfassung")
        self.fenster.geometry("400x250")

        # GUI-Elemente
        self.eingabefeld = tk.Entry(self.fenster)
        self.eingabefeld.pack(pady=10)

        self.button = tk.Button(
            self.fenster,
            text="Berechnen",
            command=self.starten
        )
        self.button.pack(pady=10)

        self.ausgabe = tk.Label(
            self.fenster,
            text="Ergebnis erscheint hier"
        )
        self.ausgabe.pack(pady=10)

    # Methode 1 – Berechnung mit JSON
    def berechnen(self, eingabe):

        with open("berechnung.json", "r") as datei:
            daten = json.load(datei)

        ergebnis = eingabe * daten["multiplikator"]

        return ergebnis

    # Methode 2 – GUI-Aktion und Mock-Kommunikation
    def starten(self):

        eingabe = float(self.eingabefeld.get())

        ergebnis = self.berechnen(eingabe)

        # Ergebnis an Mock senden
        rueckgabe = timestamp_senden(ergebnis)

        # Rückgabe anzeigen
        self.ausgabe.config(
            text=f"Ergebnis: {rueckgabe['ergebnis']}\n"
                 f"Timestamp: {rueckgabe['timestamp']}"
        )


# GUI starten
fenster = tk.Tk()

app = Ereigniserfassung(fenster)

fenster.mainloop()

