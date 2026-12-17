class Spannung:

    def __init__(self, ampere):
        self.ampere = ampere

    def berechnen(self, eingabe):
        ergebnis = self.ampere / eingabe
        return ergebnis

watt = Spannung(6000)
eingabe = 100

ergebnis = watt.berechnen(eingabe)
print(ergebnis)