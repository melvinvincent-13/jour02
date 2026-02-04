class Voiture:
    def __init__(self, marque, modele, annee, km):
        self.__marque = marque
        self.__modele = modele
        self.__annee = annee
        self.__kilometrage = km
        self.__en_marche = False
        self.__reservoir = 50

    def get_en_marche(self):
        return self.__en_marche

    def demarrer(self):
        if self.__verifier_plein() > 5:
            self.__en_marche = True
        else:
            print("Réservoir trop vide")

    def arreter(self):
        self.__en_marche = False

    def __verifier_plein(self):
        return self.__reservoir
voiture = Voiture("magnolia", "françois", 2000, 30000)
voiture.demarrer()
print(voiture.get_en_marche())
