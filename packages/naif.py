from .classe import Polygone


def essai(
	k: int,
	solution: list[tuple[str, str]],
	cordes: list[tuple[str, str]],
	n: int,
	polygone: Polygone,
	triangulations: list[list[tuple[str, str]]],
) -> None:

	if len(solution) >= n - 3:
		triangulations.append(solution.copy())
		return

	if k == len(cordes):
		return

	essai(k + 1, solution, cordes, n, polygone, triangulations)

	corde_k = cordes[k]
	a, b = corde_k
	if polygone.validecorde(a, b):
		polygone.ajouter_corde(a, b)
		solution.append(corde_k)
		essai(k + 1, solution, cordes, n, polygone, triangulations)
		solution.pop()
		polygone.cordes.pop()


def triangulations_naives(polygone: Polygone) -> list[list[tuple[str, str]]]:
	"""Retourne toutes les triangulations possibles du polygone avec l'algorithme naïf."""
	n = len(polygone.liste_sommets)
	if n < 3:
		return []

	cordes_initiales = polygone.cordes.copy()
	polygone.cordes = []
	try:
		cordes = polygone._generer_cordes_possibles()
		triangulations: list[list[tuple[str, str]]] = []
		essai(0, [], cordes, n, polygone, triangulations)
		return triangulations
	finally:
		polygone.cordes = cordes_initiales
