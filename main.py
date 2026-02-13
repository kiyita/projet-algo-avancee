from packages.classe import Polygone
from packages.model import Modele

def main():
    # Création d'un polygone avec des points nommés
    polygone = Polygone("Heptagone", 7, [
        (0, 10),
        (0, 20),
        (8, 26),
        (15, 26),
        (27, 21),
        (22, 12),
        (10, 0)
    ])
    
    # Affichage des informations du polygone
    polygone.afficher_info()
    
    # Affichage du polygone à l'aide du modèle
    modele = Modele()
    modele.afficher(polygone)

if __name__ == "__main__":
    main()