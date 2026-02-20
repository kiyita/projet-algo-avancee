### Partie B

## Question 1 
faite (validcorde dans packages/classe.py)

## Question 2
(Hélène)
Si apr essais successifs on comprend : on part de sommets differents successivement (sommets 1 puis 2 puis 3...) alors on va forcément calculer plusoerus fois la meme triangulation car on va calculer par exemple au premier coup un triangulation avec les cordes (Si, Sj), (Sk, Sl)... et en parcourant tous les sommets on va a un moment calculer les cordes (Sj, Si), (Sl, Sk) qui est donc exactement la meme triangulation puisque les cordes sont symétriques
Comme une corde est symétrique, la corde (Si, Sj) est la meme que la corde (Sj, Si) donc on aura 2 fois la meme triangulation avec exactement les memes cordes mais en symétrique, our toutes les cordes



SI par essais successifs on comprend : on part toujours du meme point, mais quand on prend une des cordes possbiles partant de ce point, on en prend une différentes a chaque fois :
on peut troujoiurs creer une triangulation avec uniquement des cordes partaznt d'un seul et meme sommet S et  reliant tous les autrs sommets non voisin de S, dans ce cas, partir d'une corde plutto qu'une autre n'a aucune influence, on aura toujours les memes cordes


Montrons que cette méthode ne permet pas toujours d'obtenir toutes les triangulations :
par contre exemple 

(Lucie) (j'ai juste réécrit la même chose mais différemment)
Stratégir comrpise de l'algo :
    A chaque étape i, l'aglo considère le sommet s_i et soit il ne trace pas de corde soit il en trace une valide depuis s_i vers un sommet s_j.
    -> c'est comme un arbre de recherche où les noeuds sont des états en cours de la triangulation et chaque branche correspond à un choix de corde en gros

Pseudo-code/fonctionnement pour être claire sur la manière de procéder de l'algo:
    Procédure Triangulation(i, Cordes)
        // Condition d’arrêt : on a assez de cordes
        Si nombre(Cordes) >= n - 3 alors
            retourner Cordes
        FinSi

        // Si on a traité tous les sommets
        Si i = n alors
            retourner Cordes
        FinSi

        // cas ou on ne trace pas
        Si pour toutes les Corde de Cordes, validecorde(Corde) = False alors
            Triangulation(i + 1, Cordes)

        // cas ou on trace
        Pour j allant de i+2 à n-1 faire
            Si j != i-1 (mod n) alors   // éviter les arêtes du polygone
                Si validecorde(i, j, Cordes) alors
                    Ajouter (i, j) à Cordes
                    Triangulation(i + 1, Cordes)
                    Retirer (i, j) de Cordes   // backtracking
                FinSi
            FinSi
        FinPour
FinProcédure

PLusieurs fois la même triangulation :
    Oui car l'odre dans lequel on ajoute les cordes n'affecte pas la triangulation finale, mais l'algorithme explore les cordes une par une par sommet(s0, puis s1 etc). Or, une même triangualtion peut être construite pour plusieurs ordre d'ajout de cordes.

On ne peut pas obtenir toutes les triangulations :
    L'algo prend en compte les sommets dans l'ordre et ne revient jamais en arrière.
    Dans un polygone convexe, il exsite des triangulations dont aucune corde n'est issue du sommet s0. Si l'algo choisi à l'étape 0 de tracer une corde depuis s0 (car à ce moment là si n>3, il peut forcément tracer une corde), toutes ces triangulations sans s0 deviennent impossible. Comme les décision sont prises par sommet localement sans pouvoir revenir en arrière, alors certaines triangulations ne peuvent pas être générées. La méthode n'est donc pas exhaustive.

## Question 3

# A
On pose C le vecteur contenant toutes les cordes possibles et où C[i] contient la ie corde possible avec son sommet de départ et d'arrivée ainsi que sa longueur.
Nous allons proposer une approches récursives qui permet de générer un "arbre" des possibilités 

Procédure Essai(k, Solution)

    // la triangulation est fini (selon le nombre de cordes dans la solution)
    Si taille(Solution) >= n - 3 alors
        afficher Solution
        retourner
    FinSi

    // vecteur des cordes fini
    Si k = m alors
        retourner
    FinSi

    // cas où on ne prend pas la corde
    Essai(k + 1, Solution)

    // cas où on prend la corde C[k] si elle est valide
    Si Valide(C[k], Solution) alors
        Ajouter C[k] à Solution
        Essai(k + 1, Solution)
        Retirer C[k] de Solution   // backtracking
    FinSi

FinProcédure

# B
On a n sommets et m = n(n-3)/2 cordes disponibles dans le vecteur C (question A)
L'algo à chaque étape a le choix entre prendre et ne pas prendre
Dans le pire cas 2^m configuartion explorées
Or m=O(n²) donc 2^m = 2^O(n²)
D'où -> O(2^n²)

# C
Une triangulation a exactement n-3 cordes donc si la taille de la solution dépasse n-3 on arrête car pas besoin de continuer.
Aussi, il reste à chaque fois m-k cordes à examiner, si la solution + m-k est inférieure à n-3 alors on ne pourra jamais atteindre n-3 cordes.
Dans ces deux cas on élague.

# D