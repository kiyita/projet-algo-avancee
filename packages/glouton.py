
import sys
#sys.path.append('\\..\\packages\\')
from .classe import Polygone
#from model import Modele
from math import sqrt
#from time import sleep
"""
list[tuple[tuple[tuple[int,int], tuple[int,int]], tuple[tuple[int,int], tuple[int,int]]]] car

tuple[int,int] = un point
tuple[tuple[int, int], tuple[int, int]] = corde

"""


def mini(l :list[tuple[tuple[int,int], tuple[int,int]]])-> tuple[ tuple[tuple[int,int], tuple[int,int]], int, float]:
    mini : float = float(sys.maxsize)
    arrete_mini : tuple[tuple[int,int], tuple[int,int]] = l[0]
    i: int=0
    indice_mini: int=0
    for t in l :
        s1 :tuple[int, int] = t[0]
        s2 :tuple[int, int]= t[1]
        #print(t,"  ",s1,"   ",s2)
        taille : float = sqrt ( (s1[0]-s2[0])**2 + (s1[1] - s2[1])**2 )
        if taille < mini :
            mini = taille
            arrete_mini = t
            indice_mini = i
        i+=1
    #print("indice mini et arete mini :", indice_mini, "  ",arrete_mini)
    return (arrete_mini,indice_mini, mini)


def glouton(pol : Polygone) -> tuple[list[tuple[tuple[int,int], tuple[int,int]]], float]:
    liste_des_sol : list[tuple[tuple[int,int], tuple[int,int]]]= []
    longueur =0
    while pol.nombre_cotes > 3 :
        liste_des_cordes_exterieures : list[tuple[tuple[int,int], tuple[int,int]]] = pol._generer_cordes_exterieures_possibles()
        reponse : tuple[ tuple[tuple[int,int], tuple[int,int]], int, float] = mini(liste_des_cordes_exterieures)
        arrete_mini : tuple[tuple[int,int], tuple[int,int]] = reponse[0]
        indice_mini : int = reponse[1]
        liste_des_sol.append(arrete_mini)
        longueur+=reponse[2]
        #print("indice mini : ",indice_mini)
        liste_sommets_a_garder=[]
        for i, t in enumerate(liste_des_cordes_exterieures):
            if i!=indice_mini+1:
                liste_sommets_a_garder.append(t[0])
        #print("sommets a garde :   ",liste_sommets_a_garder)
        pol = Polygone("polygone", pol.nombre_cotes-1,liste_sommets_a_garder)
    return (liste_des_sol,longueur)


"""polygone_11 = Polygone("polygone 11", 11, [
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
print("liste des sommets: ", polygone_11.liste_sommets, '\n\n\n\n')
#sleep(10)


sol,longueur = glouton(polygone_11)

print("\n\n\n\n",sol, 'longueur totale = ', longueur)

"""
