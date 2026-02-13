class Polygone:
    def __init__(self, nom, nombre_cotes, liste_sommets):
        """Classe représentant un polygone.
        Args:
            nom (str): Le nom du polygone.
            nombre_cotes (int): Le nombre de côtés du polygone.
            liste_sommets (list): La liste des sommets du polygone, chaque sommet étant un tuple ((x, y),)"""
        self.nom = nom
        self.nombre_cotes = nombre_cotes
        
        self.liste_sommets = []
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

    def validecorde(self, i, j):
        """Vérifie si une corde entre les sommets i et j est valide (pas déjà tracée et ne coupe aucune corde déjà tracée)."""
        if (i, j) in self.cordes or (j, i) in self.cordes:
            return False  # La corde existe déjà
        
        # Vérifier si la corde coupe une corde existante
        

    def afficher_info(self):
        print(f"Le polygone {self.nom} a {self.nombre_cotes} côtés.")
        print("Sommets:")
        for nom, coords in self.liste_sommets:
            print(f"  {nom}: {coords}")
    
    def get_coordonnees(self, nom_sommet):
        """Récupère les coordonnées d'un sommet par son nom."""
        return self.sommets_nommes.get(nom_sommet)