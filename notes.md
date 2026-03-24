# Partie B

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
            Si j != i-1 (mod n) alors   // éviter les arêtes du polygone //H : forcement vrai d'apres le for non ?
                Si validecorde(i, j, Cordes) alors
                    Ajouter (i, j) à Cordes
                    Triangulation(i + 1, Cordes)
                    Retirer (i, j) de Cordes   // backtracking //H: j'ai po compris faut que je demande a lucie oupsi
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

### a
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

### b
On a n sommets et m = n(n-3)/2 cordes disponibles dans le vecteur C (question A)
L'algo à chaque étape a le choix entre prendre et ne pas prendre
Dans le pire cas 2^m configuartion explorées
Or m=O(n²) donc 2^m = 2^O(n²)
D'où -> O(2^n²)

### c
Une triangulation a exactement n-3 cordes donc si la taille de la solution dépasse n-3 on arrête car pas besoin de continuer.
Aussi, il reste à chaque fois m-k cordes à examiner, si la solution + m-k est inférieure à n-3 alors on ne pourra jamais atteindre n-3 cordes.
Dans ces deux cas on élague.

### d
En utilisant la version optimisée, jusqu’à quel nombre de sommets peut-on aller
en pratique pour obtenir un résultat en moins de 2 minutes ?

A partir de 14 sommets (inclus), on depasse les 2 minutes meme avec l'elagage

15 sommets > 2 min
14 sommets > 2 min (> 6min)



# C

## Question 1
- T(i, t) : triangulation minimale du polygone formé par si, si+1, ..., si+t-1
- La corde (si, si+t-1) est une arête de sous polygone

1. Cas de base 
Un polygone triangulé a au moins 3 sommets
Donc T(i, t) = 0 si t<=2
et aussi T(i, 3) = 0

2. Pour trianguler T(i,t), on choisit un sommet intermédiare si+k avec 1<=k<=t-2
Cela forme le triangle (si, si+k, si+t-1)
Et découpe le problème en deux sous polygones : T(i, k+1) et T(i+k, t-k)

3. Ce triangle ajoute les cordes (si, si+k) et (si+k, si+t-1)
On note d(a, b) la distance entre deux sommets

4. La triangulation minimale est au final :
T(i, t) = min pour k entre 1 et t-2 (T(i, k+1) + T(i+k, t-k) + d(s(i), s(i+k)) + d(s(i+k), s(i+t-1)))

## Question 2
Entrée : n somments de s0 à s(n-1)

Créer un tableau T[n][n]

Pour i de 0 à n-1 faire :
    T[i][2] = 0
    T[i][3] = 0
Fin Pour

Pour t de 4 à n faire : //taille sous-polygone
    Pour i de 0 à n-t faire : //sommet de dép

        T[i][t] = +infini

        Pour k de 1 à t-2 faire :
            coût = T[i][k+1] + T[i+k][t-k] + d(si, s(i+k)) + d(s(i+k), s(i+t-1))

            Si coût < T[i][t] alors :
                T[i][t] = coût
            Fin Si
        
        Fin Pour
    Fin Pour

Fin Pour
Retourne T[0][n]

## Question 3

Cmplx spatiale :
    L'algo utilise un tableau T[i][t]

    avec i : sommet de départ de 0 à n-1 et t : taille du sous polygone de 2 à n

    Donc tableau nxn en gros -> mémoire utilisée est O(n²)

Cmplx temporelle :
    - Boucle 1 : t = 4 à n donc O(n)
    - bocule 2 : i de 0 à n-t environ O(n)
    - boucle 3 : k de 1 à t-2 environ 0(n)

    D'où O(n3)

Chque itération boucle sur k compare une nouvelle valeur avec le minimum courant donc nombre total de comparaison proportionnel à n3

## Question 4
On va décomposer les triangles du polygone en partitions propres sans chevauchement.
La corde (si, si+t-1) est une arrête commune pour les deux sous-polygones, et le sommet si+k est toujours un point commun entre les deux.
Solution stockable dans un tableau T[i][t] selon variables de l'énoncé.
Chaque triangle appartient à exactement un des deux sous problèmes
-> Chaque triangulation construite une seule fois (pas de recomptage -> dynamique)

Avec modif :
- pourrait partager plusieurs sommets au lieu d'un seul commun
- sous problèmes plsu complexes -> plus la simple description par sommet de départ et taille
- risque de recomptage -> même triangulation atteinte par plusieurs moye
- table de mémorisation plus grande

Csq : plus possible d'utiliser T[i][t], mémorisation de tout les sous ensemble de sommets nécessaire -> plus de la programmation dynamique



# Partie D - Glouton

procedure glouton(polygone pol)
var tab cordes_exterieures, segment corde_minimal
debut
    tant que nombre_cotes(pol) > 3 faire
        cordes_exterieures <- toutes_cordes_exterieures_possibles(pol)
        corde_minimale <- corde_minimale(cordes_exterieures)
        longueur <- longueur + longueur(corde_minimale)
        pol <- polygone_sans_sommet_i(pol, sommet_coupe_par(corde_minimale))


## Question 2 

Cette stratégie n'est pas optimale : contre exemple :

Polygone a 11 sommets
[(61, 11), (83, 13), (102, 23), (116, 40), (122, 61), (118, 83), (106, 101), (87, 113), (65, 116), (44, 110), (27, 96)] 
Longueur de triangulation minimale ntrouvée :  473.22636475909565
triangulation minimale: [('s0', 's2'), ('s0', 's6'), ('s2', 's4'), ('s2', 's6'), ('s4', 's6'), ('s6', 's8'), ('s6', 's10'), ('s8', 's10')]
Longueur de triangulation minimale ntrouvée :  480.0062596636119
triangulation minimale : [((83, 13), (116, 40)), ((65, 116), (27, 96)), ((116, 40), (118, 83)), ((118, 83), (87, 113)), ((61, 11), (116, 40)), ((87, 113), (27, 96)), ((116, 40), (87, 113)), ((116, 40), (27, 96))]