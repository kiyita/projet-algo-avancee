import numpy as np
import matplotlib.pyplot as plt
from time import time
import pandas


from packages.classe import Polygone
from packages.essais_successifs import minimale_naive_avec_elagage, minimale_naive_sans_elagage
from packages.glouton import glouton
from packages.dynamique import triangulations_dynamiques 


def calculer_comparaison():
    """
    Cette fonction applique les différentes méthodes de triangulation minimale sur des polygones de tailles croissantes, mesure le temps d'exécution de chaque méthode, et enregistre les résultats dans un fichier CSV pour une analyse ultérieure.
    Les polygones testés sont tous convexes et générés à partir d'une liste de sommets lue depuis un fichier "polygones.txt"
    Dans le fichier polygones.txt, on peut aller jusqu'à un polygone de 15 sommets
    """

    liste_sommets = []
    #modifier "polygones.txt" par "polygones2.txt" pour tester sur les polygones de 3 à 25 sommets
    with open("polygones.txt", "r", encoding="utf-8") as file:
        for line in file:
            x, y = line.split(',')
            liste_sommets.append((int(x), int(y)))

    n : int = 13 # au maximum n=15 mais on peut réduire n pour éviter des temps d'exécution trop longs pour les méthodes naives

    tab_temps_avec_elagage_naif = np.array([])
    tab_temps_sans_elagage_naif = np.array([])
    tab_temps_dynamique = np.array([])
    tab_temps_glouton = np.array([])
    tab_temps_dynamique = np.array([])
    tab_nb_sommets=np.array([i for i in range(3,n)])

    for i in range(3,n):
        
        polygone :Polygone = Polygone(f"polygone {i}", i, liste_sommets[:i])


        ######## Triangulation naive ########
        debut :float = time()
        mini_naive_avec_elagage : tuple[list[tuple[str, str]], float] = minimale_naive_avec_elagage(polygone)
        fin : float = time()

        debut2 :float = time()
        mini_naive_sans_elagage : tuple[list[tuple[str, str]], float] = minimale_naive_sans_elagage(polygone)
        fin2 : float = time()

        tab_temps_avec_elagage_naif = np.append(tab_temps_avec_elagage_naif, fin-debut)
        tab_temps_sans_elagage_naif = np.append(tab_temps_sans_elagage_naif, fin2-debut2)


        ######## Triangulation minimale dynamique ########
        debut : float = time()
        result_dyn : float = triangulations_dynamiques(polygone) 
        fin : float = time()
        tab_temps_dynamique = np.append(tab_temps_dynamique, fin-debut)


        ######## Triangulation minimale glouton ########
        debut : float = time()
        result_glouton : tuple[list[tuple[tuple[int,int], tuple[int,int]]], float] = glouton(polygone)
        fin : float = time()

        tab_temps_glouton = np.append(tab_temps_glouton, fin-debut)



        

    tableaux = {
        'Naif sans elagage': tab_temps_sans_elagage_naif,
        'Naif avec elagage': tab_temps_avec_elagage_naif,
        'Dynamique': tab_temps_dynamique,
        'Glouton': tab_temps_glouton
    }

    df = pandas.DataFrame(tableaux)

    df.index = tab_nb_sommets
    df.index.name = 'Nombre de sommets'
    df.to_csv("comparaison_trouver_triangulation_minimale.csv")

    print("Fichier 'comparaison_trouver_triangulation_minimale.csv' créé avec succès.")

    
if __name__ == "__main__":
    calculer_comparaison()