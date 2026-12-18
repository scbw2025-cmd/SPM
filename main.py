from datetime import datetime


# Was: Berechnet die Spannung. Macht: Teilt Leistung durch Stromstärke. Warum: Volt = Watt / Ampere.
leistung = 6000
strom = float(input("Stromstärke in Ampere: "))

spannung = leistung / strom

# Was: Bewertet das Ergebnis. Macht: Ordnet die Spannung ein. Warum: Der Messwert soll direkt verständlich sein.
if spannung > 50:
    bewertung = "Spannung zu hoch"
elif spannung < 20:
    bewertung = "Spannung zu niedrig"
else:
    bewertung = "Spannung OK"

print(f"Spannung: {spannung:g} V")
print(f"Bewertung: {bewertung}")
print(f"Zeitstempel: {datetime.now():%d.%m.%Y %H:%M:%S}")
