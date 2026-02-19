import random

class Employe:
    liste_employe = [] # variable de classe
    next_ID = 1000
    
    def __init__(self,nom,prenom) -> None:
        self.nom = nom # variable d'instance
        self.prenom = prenom

        # Ajoutons une variable d'instance, qui découle de la variable de classe 'next_ID'
        


if __name__ == '__main__' : 
    employe1 = Employe("Anna","Tremblay")
    employe2 = Employe("Bartholemy","Duchamp")

    print(employe1.__dict__)
    print(employe1.nom)
    print(employe2.nom)


    # for emp in Employe.liste_employe: 
    #     print(f'{emp.prenom} {emp.nom} {emp.ID}')

    # for emp in employe1.liste_employe: 
    #     print(f'{emp.prenom} {emp.nom} {emp.ID}')


    