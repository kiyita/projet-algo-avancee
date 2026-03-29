
import matplotlib.pyplot as plt
import csv
import numpy as np

"""
Ce programme permet de tracer les graphiques de comparaison de rapidité des algorithmes pour trouver la triangulation minimale d'un polygone à partir des valeurs calculées et sotckées dans le fichier csv "comparaison_trouver_triangulation_minimale.csv" créé par le programme calculer_comparaison.py
"""


def lire_fichier_csv_et_tracer_graphique():
    #permet de recuperer les valeurs calculées et sotckées dans le fichier csv et de tracer les graphiques de comparaison de rapidité des algorithmes pour trouver la triangulation minimale d'un polygone

    nb_lignes =0
    tab_temps_avec_elagage_naif = np.array([])
    tab_temps_sans_elagage_naif = np.array([])
    tab_temps_dynamique = np.array([])
    tab_temps_glouton = np.array([])
    tab_temps_dynamique = np.array([])


    try:
        #pour tracer les graphiques sur des polygones jusqu'à 25 sommets, modifier 'comparaison_trouver_triangulation_minimale' par 'comparaison_trouver_triangulation_minimale2'
        with open("comparaison_trouver_triangulation_minimale.csv", mode='r', encoding="utf-8", newline='') as fichier:
            lecteur = csv.reader(fichier, delimiter=",")
            for ligne in lecteur:
                indice_colonne = 0
                if nb_lignes != 0: # ignorer la première ligne d'en tete qui correspond a la description des colonnes
                    for temps in ligne:
                        if indice_colonne == 1:
                            tab_temps_sans_elagage_naif = np.append(tab_temps_sans_elagage_naif, float(temps.strip()))
                        elif indice_colonne == 2:
                            tab_temps_avec_elagage_naif = np.append(tab_temps_avec_elagage_naif, float(temps.strip()))
                        elif indice_colonne == 3:
                            tab_temps_dynamique = np.append(tab_temps_dynamique, float(temps.strip()))
                        elif indice_colonne == 4:
                            tab_temps_glouton = np.append(tab_temps_glouton, float(temps.strip()))

                        indice_colonne += 1
                nb_lignes+=1

    except FileNotFoundError:
        print("Erreur : le fichier  est introuvable.")
    except UnicodeDecodeError:
        print("Erreur : problème d'encodage lors de la lecture du fichier.")
    except Exception as e:
        print(f"Erreur inattendue : {e}")



    tab_nb_sommets=np.array([i for i in range(3,nb_lignes+2)])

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


if __name__ == "__main__":
    lire_fichier_csv_et_tracer_graphique()