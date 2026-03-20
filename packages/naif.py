from classe import Polygone
#from .model import Modele

"""
p1 : Polygone = Polygone("p1", 5, [((0, 0),), ((1, 0),), ((1, 1),), ((0, 1),), ((-1, 0.5),)])
mod1 : Modele = Modele()
mod1.polygone = p1
mod1.afficher(p1)
"""



def essai_avec_elagage(
	k: int,
	solution: list[tuple[str, str]],
	cordes: list[tuple[str, str]],
	n: int,
	polygone: Polygone,
	triangulations: list[list[tuple[str, str]]],
) -> None:

	if len(solution) >= n - 3: #elagage 1
		triangulations.append(solution.copy())
		return
	
	if (len(cordes) - k + len(solution)) < n-3 : #elagage 2 on pourra pas avoir de solution
		return
	
	

	if k == len(cordes):#si on a parcouru toutes les cordes sans trouver de solution
		return

	essai_avec_elagage(k + 1, solution, cordes, n, polygone, triangulations)

	corde_k = cordes[k]
	a, b = corde_k
	if polygone.validecorde(a, b):
		polygone.ajouter_corde(a, b)
		solution.append(corde_k)
		essai_avec_elagage(k + 1, solution, cordes, n, polygone, triangulations)
		solution.pop()
		polygone.cordes.pop()


def triangulations_naives_avec_elagage(polygone: Polygone) -> list[list[tuple[str, str]]]:
	"""Retourne toutes les triangulations possibles du polygone avec l'algorithme naïf."""
	n = len(polygone.liste_sommets)
	if n < 3:
		return []

	cordes_initiales = polygone.cordes.copy()
	polygone.cordes = []
	try:
		cordes = polygone._generer_cordes_possibles()
		triangulations: list[list[tuple[str, str]]] = []
		essai_avec_elagage(0, [], cordes, n, polygone, triangulations)
		return triangulations
	finally:
		polygone.cordes = cordes_initiales



def essai_sans_elagage(
	k: int,
	solution: list[tuple[str, str]],
	cordes: list[tuple[str, str]],
	n: int,
	polygone: Polygone,
	triangulations: list[list[tuple[str, str]]],
) -> None:

	
	

	if k == len(cordes):#si on a parcouru toutes les cordes sans trouver de solution
		return

	essai_sans_elagage(k + 1, solution, cordes, n, polygone, triangulations)

	corde_k = cordes[k]
	a, b = corde_k
	if polygone.validecorde(a, b):
		polygone.ajouter_corde(a, b)
		solution.append(corde_k)
		essai_sans_elagage(k + 1, solution, cordes, n, polygone, triangulations)
		solution.pop()
		polygone.cordes.pop()


def triangulations_naives_sans_elagage(polygone: Polygone) -> list[list[tuple[str, str]]]:
	"""Retourne toutes les triangulations possibles du polygone avec l'algorithme naïf."""
	n = len(polygone.liste_sommets)
	if n < 3:
		return []

	cordes_initiales = polygone.cordes.copy()
	polygone.cordes = []
	try:
		cordes = polygone._generer_cordes_possibles()
		triangulations: list[list[tuple[str, str]]] = []
		essai_sans_elagage(0, [], cordes, n, polygone, triangulations)
		return triangulations
	finally:
		polygone.cordes = cordes_initiales
