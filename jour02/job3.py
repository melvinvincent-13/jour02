class Livre:
    def __init__(self, titre, auteur, nb_pages):
        self.__titre = titre
        self.__auteur = auteur
        self.__nb_pages = nb_pages
        self.__disponible = True


    def get_titre(self):
        return self.__titre

    def get_auteur(self):
        return self.__auteur

    def get_nb_pages(self):
        return self.__nb_pages


    def set_titre(self, titre):
        self.__titre = titre

    def set_auteur(self, auteur):
        self.__auteur = auteur

    def set_nb_pages(self, nb_pages):
        if isinstance(nb_pages, int) and nb_pages > 0:
            self.__nb_pages = nb_pages
        else:
            print("Erreur : le nombre de pages doit être un entier positif")


    def verification(self):
        return self.__disponible is True

    def emprunter(self):
        if self.verification():
            self.__disponible = False
        else:
            print("Livre déjà pris")

    def rendre(self):
        if not self.verification():
            self.__disponible = True
        else:
            print("Le livre est déja rendu ")

livre = Livre("kjubvcrfy", "bugvyv", 5)
livre.verification()
livre.emprunter()
livre.rendre()

