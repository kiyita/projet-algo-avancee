from packages.classe import Polygone
from packages.model import Modele

from packages.naif import triangulations_naives
from packages.dynamique import triangulations_dynamiques

from time import time
import random
import math

"""

def tuple_dans_lordre(liste :list[tuple[str,str]]):
    liste2 : list[tuple[str,str]] =[]
    for tup in liste:
        if tup[0][1]>tup[1][1]:
            liste2.append((tup[1],tup[0]))
        else:
            liste2.append(tup)
    #print("\n----------------",liste2,"\n----------------")
    return liste2

def trier_liste(liste :list[tuple[str,str]]):
    liste2= tuple_dans_lordre(liste)
    liste2_triee = sorted(liste2, key=lambda x: x[0][1])
    #print("\n----------------\n",liste2_triee,"\n---------------\n-")
    return liste2_triee

def supprimer_double(liste :list[list[tuple[str,str]]]):
    liste_triee : list[list[tuple[str,str]]] = []
    for sous_liste in liste:
        sous_liste_triee = trier_liste(sous_liste)
        if sous_liste_triee not in liste_triee:
            liste_triee.append(sous_liste_triee)
    #print("\n----------------\n",liste_triee,"\n---------------\n-")
    return liste_triee

"""

def calculer_angle(p1, p2,p3):
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3

    v1_x = x1 - x2
    v1_y = y1 - y2
    v2_x = x3 - x2
    v2_y = y3 - y2

    dot_product = v1_x * v2_x + v1_y * v2_y
    magnitude_v1 = math.sqrt(v1_x**2 + v1_y**2)
    magnitude_v2 = math.sqrt(v2_x**2 + v2_y**2)

    if magnitude_v1 == 0 or magnitude_v2 == 0:
        return 0

    cos_angle = dot_product / (magnitude_v1 * magnitude_v2)
    cos_angle = max(min(cos_angle, 1), -1)

    angle_rad = math.acos(cos_angle)
    angle_deg = math.degrees(angle_rad)

    return angle_deg


def generer_tuple_aleatoire():
    x = random.randint(0, 100)
    y = random.randint(0, 100)
    return (x, y)

def generer_polygone_aleatoire(n):
    liste_sommets = [generer_tuple_aleatoire() for _ in range(n)]
    for s1,s2, s3 in zip(liste_sommets, liste_sommets[1:] + [liste_sommets[0]], liste_sommets[2:] + liste_sommets[:2]):
        angle = calculer_angle(s1, s2, s3)
        if angle >=180:  
            return generer_polygone_aleatoire(n)
    return Polygone(f"Polygone_{n}", n, liste_sommets)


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
    
    #polygone_aleatoire = generer_polygone_aleatoire(15)

    
    
    polygone_11 = Polygone("polygone 12", 11, [
        (61,11),
        (83, 13),
        (102, 23),
        (116, 40),
        (122, 61),
        (118, 83),
        (106, 101),
        (87,113),
        (65,116),
        (44,110),
        (27,96)#,
        #(18,76)
    ])

    polygone_14 = Polygone("polygone 14", 14, [
        (61,11),
        (83, 13),
        (102, 23),
        (116, 40),
        (122, 61),
        (118, 83),
        (106, 101),
        (87,113),
        (65,116),
        (44,110),
        (27,96),
        (18,76),
        (17,55),
        (25,34)
    ])
    
    polygone_15 = Polygone("polygone 15", 15, [
        (61,11),
        (83, 13),
        (102, 23),
        (116, 40),
        (122, 61),
        (118, 83),
        (106, 101),
        (87,113),
        (65,116),
        (44,110),
        (27,96),
        (18,76),
        (17,55),
        (25,34),
        (40,19)
    ])

    
    
    modele = Modele()
    modele.afficher(polygone_11)
    modele.afficher_cordes(polygone_11)
    modele.demarrer()
    
    

    debut :float = time()
        # liste : list[list[tuple[str, str]]] = triangulations_naives(polygone_14)
        liste : list[tuple[str, str]] = triangulations_dynamiques(polygone)
        fin : float = time()
    
    
    
    print("Temps mis pour trouver toutes les triangulations : ", fin-debut)
    print("Triangulation minimale : ", liste,"\n")
    """
    for sous_liste in liste:
        print(sous_liste,"\n")
    """
    


        

if __name__ == "__main__":
    main()