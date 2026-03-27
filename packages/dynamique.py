from .classe import Polygone
import math



def _distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


def _distance_sommets(polygone: Polygone, i: int, j: int) -> float:
    # retourne la distance entre les sommets i et j du polygone, ou 0 si ce sont des arêtes
    if abs(i - j) == 1 or abs(i - j) == len(polygone.liste_sommets) - 1: 
        # les sommets sont adjacents, pas de corde possible
        return 0.0
    _, p_i = polygone.liste_sommets[i]
    _, p_j = polygone.liste_sommets[j]
    return _distance(p_i, p_j)


def triangulations_dynamiques(polygone: Polygone) -> float:
    """Retourne le coût minimal de triangulation du polygone."""
    n = len(polygone.liste_sommets)
    if n < 3:
        return 0.0

    # tab[i][t] = coût min du sous-polygone (s_i ... s_{i+t-1})
    tab = [[float("inf")] * (n + 1) for _ in range(n)]

    for i in range(n):
        tab[i][2] = 0.0
        tab[i][3] = 0.0

    for t in range(4, n + 1):          # taille sous-polygone
        for i in range(n - t + 1):     # sommet de départ
            for k in range(1, t - 1):  # k = 1 .. t-2
                cout = (
                    tab[i][k + 1]
                    + tab[i + k][t - k]
                    + _distance_sommets(polygone, i, i + k)
                    + _distance_sommets(polygone, i + k, i + t - 1)
                )
                if cout < tab[i][t]:
                    tab[i][t] = cout

    return tab[0][n]
