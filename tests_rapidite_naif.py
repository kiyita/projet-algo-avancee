import numpy as np
import matplotlib.pyplot as plt
from time import time
import pandas

import sys
sys.path.append(r'd:\\travail\\2a_enssat\\algo_avance\\projet-algo-avancee')

from packages.classe import Polygone
from packages.naif import minimale_naive_avec_elagage, minimale_naive_sans_elagage
from packages.glouton import glouton
from packages.dynamique import triangulations_dynamiques 





liste_sommets = []

with open("polygones.txt", "r", encoding="utf-8") as file:
    for line in file:
        x, y = line.split(',')
        liste_sommets.append((int(x), int(y)))

"""
polygone_11 = Polygone("polygone 11", 11, [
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
    (27,96)
])


polygone_12 = Polygone("polygone 12", 12, [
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
    (18,76)
])

polygone_13 = Polygone("polygone 13", 13, [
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
    (17,55)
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
"""
n : int = 1#5 #nombre de sommets du polygone

tab_temps_avec_elagage_naif = np.array([])
tab_temps_sans_elagage_naif = np.array([])
tab_temps_dynamique = np.array([])
tab_temps_glouton = np.array([])
tab_temps_dynamique = np.array([])
tab_nb_sommets=np.array([i for i in range(3,n)])

for i in range(3,n):
    print("\n\n\n")
    print(f"Polygone a {i} sommets")
    print(liste_sommets[:i],"\n\n")
    polygone :Polygone = Polygone(f"polygone {i}", i, liste_sommets[:i])



    ######## Triangulation naive ########
    debut :float = time()
    #liste : tuple[list[list[tuple[str, str]]],list[float]] = triangulations_naives_avec_elagage(polygone)
    mini_naive_avec_elagage : float = minimale_naive_avec_elagage(polygone)
    fin : float = time()

    debut2 :float = time()
    #liste2 : tuple[list[list[tuple[str, str]]],list[float]] = triangulations_naives_sans_elagage(polygone)
    mini_naive_sans_elagage : float = minimale_naive_sans_elagage(polygone)
    fin2 : float = time()

    #print("------------------- Pour trouver la triangulation minimale -------------------\n\n")
    print("\n\n------------------- Pour la triangulation minimale - technique naive -------------------\n\n")
    print(f"Temps mis pour avec elagage : ", fin-debut)
    tab_temps_avec_elagage_naif = np.append(tab_temps_avec_elagage_naif, fin-debut)
    print(f"Temps mis pour sans elagage : ", fin2-debut2)
    tab_temps_sans_elagage_naif = np.append(tab_temps_sans_elagage_naif, fin2-debut2)
    #print("Nombres de triangulations trouvées : ", len(liste), len(liste2),"\n")
    assert(mini_naive_avec_elagage == mini_naive_sans_elagage)
    print("Longueur de triangulation minimale ntrouvée : ", mini_naive_sans_elagage)



    ######## Triangulation minimale dynamique ########
    debut : float = time()
    result_dyn : float = triangulations_dynamiques(polygone)  #: tuple[list[tuple[tuple[int,int], tuple[int,int]]], float] = dynamique(polygone)
    fin : float = time()
    

    print("\n\n------------------- Pour la triangulation minimale - technique dynamique -------------------\n\n")
    print(f"Temps mis pour technique dynamique : ", fin-debut)
    tab_temps_dynamique = np.append(tab_temps_dynamique, fin-debut)
    print("Longueur de triangulation minimale ntrouvée : ", result_dyn)


    ######## Triangulation minimale glouton ########
    debut : float = time()
    result_glouton : tuple[list[tuple[tuple[int,int], tuple[int,int]]], float] = glouton(polygone)
    fin : float = time()
    _,mini_glouton = result_glouton

    print("\n\n------------------- Pour la triangulation minimale - technique gloutonne -------------------\n\n")
    print(f"Temps mis pour technique gloutonne : ", fin-debut)
    tab_temps_glouton = np.append(tab_temps_glouton, fin-debut)
    print("Longueur de triangulation minimale ntrouvée : ", mini_glouton)


    
    
print(tab_temps_avec_elagage_naif)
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

#np.savetxt("tableau.csv", tab_temps_avec_elagage_naif, delimiter=",", fmt="%.2f", header="Col1,Col2,Col3", comments="")
print("Fichier 'comparaison_trouver_triangulation_minimale.csv' créé avec succès.")

    


plt.plot(tab_nb_sommets, tab_temps_avec_elagage_naif, label="Avec elagage", color='blue', linestyle='--', marker='o')
plt.plot(tab_nb_sommets, tab_temps_sans_elagage_naif, label="Sans elagage", color='red', linestyle='-', marker='s')
plt.plot(tab_nb_sommets, tab_temps_dynamique, label="Dynamique", color='green', linestyle='-.', marker='^')
plt.plot(tab_nb_sommets, tab_temps_glouton, label="Glouton", color='orange', linestyle=':', marker='D')
plt.xlabel("Nombre de sommets")
plt.ylabel("Temps (s)")
plt.title("Rapidite des algorithmes de triangulation minimale")
plt.legend()
plt.grid(True)
plt.show()



plt.plot(tab_nb_sommets, tab_temps_dynamique, label="Dynamique", color='green', linestyle='-.', marker='^')
plt.plot(tab_nb_sommets, tab_temps_glouton, label="Glouton", color='orange', linestyle=':', marker='D')
plt.xlabel("Nombre de sommets")
plt.ylabel("Temps (s)")
plt.title("Rapidite des algorithmes de triangulation minimale")
plt.legend()
plt.grid(True)
plt.show()


plt.plot(tab_nb_sommets, tab_temps_glouton, label="Glouton", color='orange', linestyle=':', marker='D')
plt.xlabel("Nombre de sommets")
plt.ylabel("Temps (s)")
plt.title("Rapidite des algorithmes de triangulation minimale")
plt.legend()
plt.grid(True)
plt.show()

plt.plot(tab_nb_sommets, tab_temps_dynamique, label="Dynamique", color='green', linestyle='-.', marker='^')
plt.xlabel("Nombre de sommets")
plt.ylabel("Temps (s)")
plt.title("Rapidite des algorithmes de triangulation minimale")
plt.legend()
plt.grid(True)
plt.show()



