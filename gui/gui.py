"""Einfache Oberfläche für die SPM-Berechnung."""

import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from main import Calc


# Was: Erstellt Eingabe und Ausgabe. Macht: Zeigt Berechnung und Bewertung an. Warum: Bedienung ohne Konsoleneingabe.
def start_gui():
    fenster = tk.Tk()
    fenster.title("S.M.P")
    fenster.geometry("400x250")
    fenster.columnconfigure(0, weight=1)

    tk.Label(fenster, text="Spannungstest", font=("Arial", 16, "bold")).pack(pady=12)
    tk.Label(fenster, text="Stromstärke (A):").pack()
    eingabe = tk.Entry(fenster)
    eingabe.pack(pady=8)
    ausgabe = tk.Label(fenster, text="Ergebnis erscheint hier")
    ausgabe.pack(pady=12)

    # Was: Verarbeitet den Buttonklick. Macht: Berechnet Volt, Bewertung und Zeit. Warum: Zeigt das vollständige Messergebnis.
    def berechnen():
        try:
            wert = float(eingabe.get())
        except ValueError:
            messagebox.showerror("Ungültige Eingabe", "Bitte eine Stromstärke in Ampere eingeben.")
            return
        if wert <= 0:
            messagebox.showerror("Ungültige Eingabe", "Die Stromstärke muss größer als 0 sein.")
            return
        spannung, bewertung = Calc(6000).berechnen(wert)
        ausgabe.config(text=f"Spannung: {spannung:g} V\n{bewertung}\nZeit: {datetime.now():%d.%m.%Y %H:%M:%S}")

    tk.Button(fenster, text="Berechnen", command=berechnen).pack(pady=8)
    fenster.mainloop()
