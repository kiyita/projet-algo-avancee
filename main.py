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

    # Ajout de cordes au polygone
    if polygone.validecorde("s1", "s4"):
        polygone.ajouter_corde("s1", "s4")
    if polygone.validecorde("s2", "s6"):
        polygone.ajouter_corde("s2", "s6")
    if polygone.validecorde("s3", "s0"):
        polygone.ajouter_corde("s3", "s0")
    if polygone.validecorde("s5", "s1"):
        polygone.ajouter_corde("s5", "s1")
    if polygone.validecorde("s6", "s3"):
        polygone.ajouter_corde("s6", "s3")
    if polygone.validecorde("s0", "s5"):
        polygone.ajouter_corde("s0", "s5")
    if polygone.validecorde("s4", "s2"):
        polygone.ajouter_corde("s4", "s2")

    
    # Affichage des informations du polygone
    polygone.afficher_info()
    
    # Affichage du polygone à l'aide du modèle
    modele = Modele()
    modele.afficher(polygone)
    modele.afficher_cordes(polygone)
    modele.demarrer()

if __name__ == "__main__":
    main()