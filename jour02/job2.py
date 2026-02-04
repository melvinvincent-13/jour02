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

livre = Livre("bite", "cecilia Perana", 5)
print("Mon premier livre est",livre.get_titre())
print("écrit par",livre.get_auteur())
print("Il possède ",livre.get_nb_pages(),"pages")

livre.set_titre("tamere en slip")
livre.set_auteur("cecilia perana")
livre.set_nb_pages(100)

print("Mon deuxième livre est",livre.get_titre())
print("écrit par",livre.get_auteur())
print("Il possède ",livre.get_nb_pages(),"pages")