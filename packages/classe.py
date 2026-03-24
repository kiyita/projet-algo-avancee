class Polygone:
    def __init__(self, nom, nombre_cotes, liste_sommets):
        """Classe représentant un polygone.
        Args:
            nom (str): Le nom du polygone.
            nombre_cotes (int): Le nombre de côtés du polygone.
            liste_sommets (list): La liste des sommets du polygone, chaque sommet étant un tuple ((x, y),)"""
        self.nom = nom
        self.nombre_cotes = nombre_cotes
        
        self.liste_sommets : list[tuple[str,tuple[int,int]]] = []
        self.sommets_nommes = {}
        
        for i, sommet in enumerate(liste_sommets):
            nom_sommet = f"s{i}"  # s1, s2, s3...
            self.liste_sommets.append((nom_sommet, sommet))
            self.sommets_nommes[nom_sommet] = sommet
        
        self.cordes = []

    def ajouter_corde(self, sommet1, sommet2):
        """Ajoute une corde entre deux sommets du polygone."""
        if sommet1 in self.sommets_nommes and sommet2 in self.sommets_nommes:
            self.cordes.append((sommet1, sommet2))
        else:
            print("Erreur : Les sommets doivent être dans le polygone pour ajouter une corde.")

    ### DEBUT Question B.1 ###
    def validecorde(self, i, j):
        """Vérifie si une corde entre les sommets i et j est valide (pas déjà tracée et ne coupe aucune corde déjà tracée)."""
        if (i, j) in self.cordes or (j, i) in self.cordes:
            return False  # La corde existe déjà
        
        # Vérifier si la corde coupe une corde existante
        for corde in self.cordes:
            if self.intersecte((i, j), corde):
                return False  # La corde coupe une corde existante
        return True

    def intersecte(self, corde1, corde2):
        """Retourne True si deux cordes se coupent, sinon False.

        Args:
            corde1 (tuple[str, str]): noms des 2 sommets de la 1re corde.
            corde2 (tuple[str, str]): noms des 2 sommets de la 2e corde.
        """
        s1, s2 = corde1
        s3, s4 = corde2
        #print('s1=',s1,' s2=',s2,' s3=', s3, ' s4=',s4)

        # Si les cordes partagent un sommet, on ne considère pas cela comme une coupure.
        if len({s1, s2, s3, s4}) < 4:
            return False

        p1 = self.get_coordonnees(s1)
        p2 = self.get_coordonnees(s2)
        p3 = self.get_coordonnees(s3)
        p4 = self.get_coordonnees(s4)

        #print('p1=',p1,' p2=',p2,' p3=', p3, ' p4=',p4)

        if p1 is None or p2 is None or p3 is None or p4 is None:
            return False


        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4

        denom = (y4 - y3) * (x2 - x1) - (x4 - x3) * (y2 - y1)
        if denom == 0:  # segments parallèles (ou colinéaires)
            return False

        ua = ((x4 - x3) * (y1 - y3) - (y4 - y3) * (x1 - x3)) / denom
        if ua < 0 or ua > 1:
            return False

        ub = ((x2 - x1) * (y1 - y3) - (y2 - y1) * (x1 - x3)) / denom
        if ub < 0 or ub > 1:
            return False

        return True
        ### FIN Question B.1 ###
        

    def afficher_info(self):
        print(f"Le polygone {self.nom} a {self.nombre_cotes} côtés.")
        print("Sommets:")
        for nom, coords in self.liste_sommets:
            print(f"  {nom}: {coords}")
    
    def get_coordonnees(self, nom_sommet):
        """Récupère les coordonnées d'un sommet par son nom."""
        return self.sommets_nommes.get(nom_sommet)
    
    def _est_arete(self, i: int, j: int, n: int) -> bool:
        """Retourne True si (i, j) correspond à une arête du polygone."""
        if i == j:
            return True
        return abs(i - j) == 1 or abs(i - j) == n - 1

    def _generer_cordes_possibles(self) -> list[tuple[str, str]]:
        """Génère toutes les cordes potentielles (sans arêtes) du polygone."""
        n = len(self.liste_sommets)
        cordes: list[tuple[str, str]] = []

        for i in range(n):
            for j in range(i + 1, n):
                if not self._est_arete(i, j, n):
                    cordes.append((f"s{i}", f"s{j}"))

        return cordes
    
    def _generer_cordes_exterieures_possibles(self) -> list[tuple[tuple[int,int], tuple[int,int]]]:
        """Génère toutes les cordes extérieures potentielles (sans arêtes) du polygone."""
        n = len(self.liste_sommets)
        #print("liste des sommets: ", self.liste_sommets, '\n\n')
        cordes: list[tuple[tuple[int,int], tuple[int,int]]] = []

        
        for i in range(n):
            #if not self._est_arete(i, i+2, n):
            #print(self.liste_sommets[i][1])
            #print(self.liste_sommets[(i+2) % n][1],'\n\n')
            cordes.append((self.liste_sommets[i][1], self.liste_sommets[(i+2) % n][1]))
            #print(cordes,'\n')
        #print("cordes : ",cordes)
        return cordes
    