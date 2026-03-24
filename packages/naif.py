
from math import sqrt
from .classe import Polygone

#from .model import Modele

"""
p1 : Polygone = Polygone("p1", 5, [((0, 0),), ((1, 0),), ((1, 1),), ((0, 1),), ((-1, 0.5),)])
mod1 : Modele = Modele()
mod1.polygone = p1
mod1.afficher(p1)
"""

def calculer_longueur(polygone : Polygone, triangulation : list[tuple[str, str]])-> float :
	long : float = 0.
	
	for corde in triangulation :
		s1,s2 = corde
		#assert(polygone.get_coordonnees(s1)!= None and polygone.get_coordonnees(s2) != None)
		coord_s1 = polygone.get_coordonnees(s1)
		coord_s2  = polygone.get_coordonnees(s2)
		#print(corde,'corde', coord_s1, 'coord_s1')
		assert(coord_s1!= None and coord_s2 != None)
		long += sqrt((coord_s1[0]-coord_s2[0]) **2 + (coord_s1[1]-coord_s2[1]) **2 )
	return long


def essai_avec_elagage(
	k: int,
	solution: list[tuple[str, str]],
	cordes: list[tuple[str, str]],
	n: int,
	polygone: Polygone,
	triangulations: list[list[tuple[str, str]]],
	longueurs: list[float]
) -> None:

	if len(solution) >= n - 3: #elagage 1
		sol : list[tuple[str, str]]= solution.copy()
		triangulations.append(sol)
		longueurs.append(calculer_longueur(polygone, sol))
		return
	
	if (len(cordes) - k + len(solution)) < n-3 : #elagage 2 on pourra pas avoir de solution
		return
	
	

	if k == len(cordes):#si on a parcouru toutes les cordes sans trouver de solution
		return

	
	essai_avec_elagage(k + 1, solution, cordes, n, polygone, triangulations, longueurs)

	corde_k = cordes[k]
	
	a, b = corde_k
	#print('a =',a ,' b =', b)
	if polygone.validecorde(a, b):
		polygone.ajouter_corde(a, b)
		solution.append(corde_k)
		essai_avec_elagage(k + 1, solution, cordes, n, polygone, triangulations, longueurs)
		solution.pop()
		polygone.cordes.pop()


def triangulations_naives_avec_elagage(polygone: Polygone) -> tuple[list[list[tuple[str, str]]], list[float]]:
	"""Retourne toutes les triangulations possibles du polygone avec l'algorithme naïf."""
	n = len(polygone.liste_sommets)
	if n < 3:
		return [],[]

	cordes_initiales = polygone.cordes.copy()
	polygone.cordes = []
	try:
		cordes = polygone._generer_cordes_possibles()
		triangulations: list[list[tuple[str, str]]] = []
		longueurs : list[float] = []
		essai_avec_elagage(0, [], cordes, n, polygone, triangulations,longueurs)
		return (triangulations, longueurs)
	finally:
		polygone.cordes = cordes_initiales



def essai_sans_elagage(
	k: int,
	solution: list[tuple[str, str]],
	cordes: list[tuple[str, str]],
	n: int,
	polygone: Polygone,
	triangulations: list[list[tuple[str, str]]],
	longueurs: list[float]
) -> None:

	
	if len(solution) >= n - 3: #elagage 1
		sol : list[tuple[str, str]]= solution.copy()
		triangulations.append(sol)
		longueurs.append(calculer_longueur(polygone, sol))
		return

	if k == len(cordes):#si on a parcouru toutes les cordes sans trouver de solution
		return

	essai_sans_elagage(k + 1, solution, cordes, n, polygone, triangulations, longueurs)

	corde_k = cordes[k]
	a, b = corde_k
	if polygone.validecorde(a, b):
		polygone.ajouter_corde(a, b)
		solution.append(corde_k)
		
		essai_sans_elagage(k + 1, solution, cordes, n, polygone, triangulations, longueurs)
		solution.pop()
		polygone.cordes.pop()


def triangulations_naives_sans_elagage(polygone: Polygone) -> tuple[list[list[tuple[str, str]]], list[float] ]:
	"""Retourne toutes les triangulations possibles du polygone avec l'algorithme naïf."""
	n = len(polygone.liste_sommets)
	if n < 3:
		return [],[]

	cordes_initiales = polygone.cordes.copy()
	polygone.cordes = []
	try:
		cordes = polygone._generer_cordes_possibles()
		triangulations: list[list[tuple[str, str]]] = []
		longueurs : list[float] = []
		essai_sans_elagage(0, [], cordes, n, polygone, triangulations,longueurs)
		return (triangulations,longueurs)
	finally:
		polygone.cordes = cordes_initiales




def minimale_naive_avec_elagage(pol : Polygone) -> float:
	triang,longueurs = triangulations_naives_avec_elagage(pol)
	#mini = min(longueurs)
	#t_mini = triang[longueurs.index(mini)]
	return min(longueurs)

def minimale_naive_sans_elagage(pol : Polygone)-> float:
	_,longueurs = triangulations_naives_sans_elagage(pol)
	return min(longueurs)



#p1 : Polygone = Polygone("p1", 11, [(61, 11), (83, 13), (102, 23), (116, 40), (122, 61), (118, 83), (106, 101), (87, 113), (65, 116), (44, 110), (27, 96)] )

#print(minimale_naive_avec_elagage(p1))

#print(minimale_naive_avec_elagage(p1))


"""

def trouver_minimale_naif_avec_elagage(k: int,
	solution: list[tuple[tuple[int,int], tuple[int,int]]],
	cordes: list[tuple[tuple[int,int], tuple[int,int]]],
	n: int,
	polygone: Polygone,
	triangulations: list[list[tuple[tuple[int,int], tuple[int,int]]]],
	) -> None:
	

	if len(solution) >= n - 3: #elagage 1
		triangulations.append(solution.copy())
		return
	
	if (len(cordes) - k + len(solution)) < n-3 : #elagage 2 on pourra pas avoir de solution
		return
	
	

	if k == len(cordes):#si on a parcouru toutes les cordes sans trouver de solution
		return

	trouver_minimale_naif_avec_elagage(k + 1, solution, cordes, n, polygone, triangulations)

	corde_k = cordes[k]
	a, b = corde_k
	if polygone.validecorde(a, b):
		polygone.ajouter_corde(a, b)
		solution.append(corde_k)
		essai_avec_elagage(k + 1, solution, cordes, n, polygone, triangulations)
		solution.pop()
		polygone.cordes.pop()

"""
