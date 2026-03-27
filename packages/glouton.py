
import sys
from .classe import Polygone
from math import sqrt



def mini(l :list[tuple[tuple[int,int], tuple[int,int]]])-> tuple[ tuple[tuple[int,int], tuple[int,int]], int, float]:
    # renvoie la corde exterieure de taille minimale, son indice dans la liste des cordes exterieures et sa taille
    mini : float = float(sys.maxsize)
    arrete_mini : tuple[tuple[int,int], tuple[int,int]] = l[0]
    i: int=0
    indice_mini: int=0

    for t in l :
        s1 :tuple[int, int] = t[0] # un sommet de la corde exterieure
        s2 :tuple[int, int]= t[1] # l'autre sommet de la corde exterieure
        taille : float = sqrt ( (s1[0]-s2[0])**2 + (s1[1] - s2[1])**2 )

        if taille < mini :
            mini = taille
            arrete_mini = t
            indice_mini = i
        i+=1
    return (arrete_mini,indice_mini, mini)


def glouton(pol : Polygone) -> tuple[list[tuple[tuple[int,int], tuple[int,int]]], float]:
    # renvoie une liste de cordes exterieures foramnt la triangulation minimale calculee et la longueur totale de ces cordes
    liste_des_sol : list[tuple[tuple[int,int], tuple[int,int]]]= []
    longueur =0

    # tant qu'on peut encore triangulariser le polygone, on cherche la corde exterieure de taille minimale et on la garde pour la triangulation finale
    while pol.nombre_cotes > 3 :
        liste_des_cordes_exterieures : list[tuple[tuple[int,int], tuple[int,int]]] = pol._generer_cordes_exterieures_possibles()

        reponse : tuple[ tuple[tuple[int,int], tuple[int,int]], int, float] = mini(liste_des_cordes_exterieures)
        arrete_mini : tuple[tuple[int,int], tuple[int,int]] = reponse[0] #arete exterieure de taille minimale
        indice_mini : int = reponse[1]
        liste_des_sol.append(arrete_mini) #on ajoute cette arete a la liste des cordes exterieures de la triangulation finale

        longueur+=reponse[2]# on augmente la longueur totale de la triangulation finale
        liste_sommets_a_garder=[]

        for i, t in enumerate(liste_des_cordes_exterieures):#on recree un nouveau polygone a partir de l'ancien en supprimant le sommet qui est coupe par l'arete exterieure de taille minimale
            if i!=indice_mini+1:
                liste_sommets_a_garder.append(t[0])

        pol = Polygone("polygone", pol.nombre_cotes-1,liste_sommets_a_garder)
    return (liste_des_sol,longueur)

