
from math import sqrt
from .classe import Polygone



def calculer_longueur(polygone : Polygone, triangulation : list[tuple[str, str]])-> float :
	#calcule la longueur totale d'une triangulation donnée 
	long : float = 0.
	for corde in triangulation :
		s1,s2 = corde
		coord_s1 = polygone.get_coordonnees(s1)
		coord_s2  = polygone.get_coordonnees(s2)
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
	
	if (len(cordes) - k + len(solution)) < n-3 : #elagage 2 : on pourra pas avoir de solution
		return
	
	if k == len(cordes):#si on a parcouru toutes les cordes sans trouver de solution
		return
	
	essai_avec_elagage(k + 1, solution, cordes, n, polygone, triangulations, longueurs)
	corde_k = cordes[k]
	
	a, b = corde_k
	if polygone.validecorde(a, b):
		polygone.ajouter_corde(a, b)
		solution.append(corde_k)
		essai_avec_elagage(k + 1, solution, cordes, n, polygone, triangulations, longueurs)
		solution.pop()
		polygone.cordes.pop()


def triangulations_naives_avec_elagage(polygone: Polygone) -> tuple[list[list[tuple[str, str]]], list[float]]:
	"""Retourne toutes les triangulations possibles du polygone avec l'algorithme par essais successifs."""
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
	"""Retourne toutes les triangulations possibles du polygone avec l'algorithme par essais successifs."""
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




def minimale_naive_avec_elagage(pol : Polygone) -> tuple[list[tuple[str, str]], float]:
	# renvoie la longueur de la triangulation minimale du polygone pol avec l'algorithme par essais successifs avec elagage et la triangulation minimale
	triangulations,longueurs = triangulations_naives_avec_elagage(pol)
	long_triang_mini = min(longueurs)
	triang_mini = triangulations[longueurs.index(long_triang_mini)]
	return triang_mini, long_triang_mini

def minimale_naive_sans_elagage(pol : Polygone)-> tuple[list[tuple[str, str]], float]:
	# renvoie la longueur de la triangulation minimale du polygone pol avec l'algorithme par essais successifs sans elagage et la triangulation minimale
	triangulations,longueurs = triangulations_naives_sans_elagage(pol)
	long_triang_mini = min(longueurs)
	triang_mini = triangulations[longueurs.index(long_triang_mini)]
	return triang_mini, long_triang_mini
