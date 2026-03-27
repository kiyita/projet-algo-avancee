from packages.classe import Polygone
from packages.model import Modele

from packages.essais_successifs import minimale_naive_avec_elagage, minimale_naive_sans_elagage
from packages.dynamique import triangulations_dynamiques
from packages.glouton import glouton

from time import time


def application_des_algos(pol: Polygone) -> None:
    print("\n\n\n")
    pol.afficher_info()
    
    ######## Triangulation naive ########
    debut :float = time()
    resultat_essais_succ_avec_elagage : tuple[list[tuple[str, str]], float] = minimale_naive_avec_elagage(pol)
    fin : float = time()

    debut2 :float = time()
    resultat_essais_succ_sans_elagage : tuple[list[tuple[str, str]], float] = minimale_naive_sans_elagage(pol)
    fin2 : float = time()

    print("\n\n------------------- Pour la triangulation minimale - technique pas essais successifs -------------------\n\n")
    print(f"Temps mis pour avec elagage : ", fin-debut)
    print(f"Temps mis pour sans elagage : ", fin2-debut2)
    assert(resultat_essais_succ_avec_elagage[0] == resultat_essais_succ_sans_elagage[0]) 
    print("Longueur de triangulation minimale trouvée : ", resultat_essais_succ_sans_elagage[1])
    print("Triangulation minimale trouvée : ", resultat_essais_succ_sans_elagage[0])
  
    


    ######## Triangulation minimale dynamique ########
    debut : float = time()
    result_dyn : float = triangulations_dynamiques(pol)  
    fin : float = time()

    print("\n\n------------------- Pour la triangulation minimale - technique dynamique -------------------\n\n")
    print(f"Temps mis pour technique dynamique : ", fin-debut)
    print("Longueur de triangulation minimale trouvée : ", result_dyn)



    ######## Triangulation minimale glouton ########
    debut : float = time()
    result_glouton : tuple[list[tuple[tuple[int,int], tuple[int,int]]], float] = glouton(pol)
    fin : float = time()

    print("\n\n------------------- Pour la triangulation minimale - technique gloutonne -------------------\n\n")
    print(f"Temps mis pour technique gloutonne : ", fin-debut)
    print("Longueur de triangulation minimale trouvée : ", result_glouton[1])
    print("Triangulation minimale trouvée : ", result_glouton[0])

    #pour garder la triangulatio ndans l'objet polygone pour l'affichage
    pol.cordes = resultat_essais_succ_sans_elagage[0]
    
    



def main():
    polygone_11 : Polygone = Polygone("p11", 11, [(61, 11), (83, 13), (102, 23), (116, 40), (122, 61), (118, 83), (106, 101), (87, 113), (65, 116), (44, 110), (27, 96)] )

    polygone_5 : Polygone = Polygone("p5", 5, [(61, 11), (83, 13), (102, 23), (116, 40), (122, 61)] )
    
    polygone_a_tester : Polygone = polygone_11 #modifier cette valeur pour tester sur un autre polygone (ex: polygone_5)
  
    # Essais sur le polygone à tester
    
    application_des_algos(polygone_a_tester)
    
    #pour afficher le polygone ainsi que sa triangulation minimale trouvée parla methode des essais successifs
    modele = Modele()
    modele.afficher(polygone_a_tester)
    modele.afficher_cordes(polygone_a_tester)
    modele.demarrer()


    """
    Si besoin de faire des tests avec des polygones plus grands : 
    polygone a 13 et 14 sommets pour voir à partir de quelle taille les méthodes naives deviennent trop lentes 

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

    """
 
    


        

if __name__ == "__main__":
    main()