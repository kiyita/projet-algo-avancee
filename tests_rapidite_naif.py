from packages.classe import Polygone
import numpy as np
import matplotlib.pyplot as plt
from time import time

from packages.naif import triangulations_naives_avec_elagage, triangulations_naives_sans_elagage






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
n : int = 14 #nombre de sommets du polygone

tab_temps_avec_elagage = np.array([])
tab_temps_sans_elagage = np.array([])
tab_nb_sommets=np.array([i for i in range(n)])

for i in range(n):
    print(f"Polygone a {i} sommets")
    print(liste_sommets[:i])
    polygone :Polygone = Polygone(f"polygone {i}", i, liste_sommets[:i])

    debut :float = time()
    liste : list[list[tuple[str, str]]] = triangulations_naives_avec_elagage(polygone)
    fin : float = time()

    debut2 :float = time()
    liste2 : list[list[tuple[str, str]]] = triangulations_naives_sans_elagage(polygone)
    fin2 : float = time()

    print(f"Temps mis pour avec elagage : ", fin-debut)
    tab_temps_avec_elagage = np.append(tab_temps_avec_elagage, fin-debut)
    print(f"Temps mis pour sans elagage : ", fin2-debut2)
    tab_temps_sans_elagage = np.append(tab_temps_sans_elagage, fin2-debut2)
    print("Nombres de triangulations trouvées : ", len(liste), len(liste2),"\n")
    

plt.plot(tab_nb_sommets, tab_temps_avec_elagage, label="Avec elagage", color='blue', linestyle='--', marker='o')
plt.plot(tab_nb_sommets, tab_temps_sans_elagage, label="Sans elagage", color='red', linestyle='-', marker='s')
plt.xlabel("Nombre de sommets")
plt.ylabel("Temps (s)")
plt.title("Rapidite des algorithmes de triangulation")
plt.legend()
plt.grid(True)
plt.show()

