from packages.classe import Polygone

"""
Pourvalidcord : regarer si ca fait pas un truc en dehors du polygone (je pnensde qu'on peut verifier la convexite avec ca)
regarder toutes les autre cordes et regarder si elles se croisent (on peut regarder les coordonnees je pense)
regarderf si on relie pas 2 points adjacent (une arete)
regarder si la corde est pas deja tracee
"""

p : Polygone


liste_sommet : list =[(0,0),(0,1),(1,1),(1,0)]

cordes_deja_tracees : list = []





def triangulation_naive(p:Polygone):
    n : int = len(p.liste_sommets)
    position_actuelle : tuple
    for i in range(n): #on parcourt tous les sommets
        position_actuelle = p.liste_sommets[i]
        j : int = 0
        on_continue : bool = True
        while(j<n and on_continue): #je parcours tous les autres
            if (j!=i) and p.validecorde(position_actuelle, p.liste_sommets[j]):#je peux tracer la corde et elle existe pas deja
                p.ajouter_corde(position_actuelle, p.liste_sommets[j])
                j+=1
        

"""
question B2
Si apr essais successifs on comprend : on part de sommets differents successivement (sommets 1 puis 2 puis 3...) alors on va forcément calculer plusoerus fois la meme triangulation car on va calculer par exemple au premier coup un triangulation avec les cordes (Si, Sj), (Sk, Sl)... et en parcourant tous les sommets on va a un moment calculer les cordes (Sj, Si), (Sl, Sk) qui est donc exactement la meme triangulation puisque les cordes sont symétriques
Comme une corde est symétrique, la corde (Si, Sj) est la meme que la corde (Sj, Si) donc on aura 2 fois la meme triangulation avec exactement les memes cordes mais en symétrique, our toutes les cordes



SI par essais successifs on comprend : on part toujours du meme point, mais quand on prend une des cordes possbiles partant de ce point, on en prend une différentes a chaque fois :
on peut troujoiurs creer une triangulation avec uniquement des cordes partaznt d'un seul et meme sommet S et  reliant tous les autrs sommets non voisin de S, dans ce cas, partir d'une corde plutto qu'une autre n'a aucune influence, on aura toujours les memes cordes


Montrons que cette méthode ne permet pas toujours d'obtenir toutes les triangulations :
par contre exemple 
"""