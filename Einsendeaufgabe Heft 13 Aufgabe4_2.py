"""+++++++++++++++++++++++++++++++++++++++++++++++++++++++
Einsendeaufgabe Heft 13 Aufgabe 4
Erstellung Turing-Maschine
Erkennung Binärzahl gerade - ungerade
+++++++++++++++++++++++++++++++++++++++++++++++++++++++"""
class Turing_Maschine:
    def __init__(self, binaerzahl):     #stellt das Band als Liste dar
        self.band = list(binaerzahl)
        self.kopf = 0

    def rechts(self):                   #Methode um den Kopf nach re. zu bewegen
        self.kopf += 1

    def links(self):                    #Methode um den Kopf nach li. zu bewegen
        self.kopf -= 1

    def lesen(self):                    #gibt ein _ zurück, wenn der Kopf am Ende
                                        # des Bandes kein Zeichen mehr vorfindet
        if self.kopf >= len(self.band):
            return "_"
        return self.band[self.kopf]

    def schreiben(self, trennzeichen):  #setzt das Trennzeichen ans Ende der Binärzahl
                                        #auf dem Band
        if self.kopf >= len(self.band):
            self.band.append(trennzeichen)
        else:
            self.band[self.kopf] = trennzeichen

    def ende(self):                     #Hauptfunktion
        while self.lesen() != "_":      #Schleife, um ans Bandende zu gehen
            self.rechts()

        self.links()                    #setzt den Kopf ein Zeichen nach links
        letztes_bit = self.lesen()

        self.rechts()                   #schriebt das Trennezichen
        self.schreiben("E")

        self.rechts()                   #schreibt 0/1
        if letztes_bit == "0":
            self.schreiben("0")         #0 schreiben, wenn gerade, weil Binärzahl gerade
                                        # wenn die rechte Ziffer eine 0 ist
        else:
            self.schreiben("1")         #1 schrieben, wenn ungerade

    def get_band(self):                 #vereint (join) die Zeichen der Liste zur Ausgabe
                                        #x..Ey
        return "".join(self.band)


binaerzahleingabe = input("Bitte geben Sie eine Binärzahl ein: ")

maschine = Turing_Maschine(binaerzahleingabe)
maschine.ende()

print("Ergebnis auf dem Band:", maschine.get_band())



