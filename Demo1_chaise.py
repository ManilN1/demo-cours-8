
class Chaise :
    def __init__(self, p_largeur:int=40, p_profondeur:int=40, p_hauteur:int=40) :
        self.largeur:int = p_largeur
        self.profondeur:int = p_profondeur
        self.hauteur:int = p_hauteur

    def ajuster_hauteur(self, p_hauteur:int):
        pass



if __name__ == "__main__" :
    chaise_1 = Chaise(40, 90)
    chaise_2 = Chaise(40,89)
    chaise_3 = Chaise()

    print(chaise_1.hauteur)
    chaise_1.hauteur = 200
    print(chaise_1.hauteur)

    # Faisons une méthode qui permet d'ajouter des règles par rapport à la hauteur des instances de 'Chaise'
    chaise_1.ajuster_hauteur(175)



    # Ajoutons 2 'constantes de classe' et modifions 'ajuster_hauteur' pour les utiliser.

