
class Calc:

    def __init__(self,multiplikator):
        self.multiplikator = multiplikator


    def berechnen(self, eingabe):

        ergebnis = eingabe * self.multiplikator

        return ergebnis


app = Calc(10)

eingabe = 6

ergebnis = app.berechnen(eingabe)
print(eingabe)

