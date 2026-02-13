import turtle
from .classe import Polygone

class Modele:
    def __init__(self, screen_width=800, screen_height=600):
        self.polygone = None
        self.screen = turtle.Screen()
        self.screen.setup(width=screen_width, height=screen_height)

    def afficher(self, polygone, scale_factor=10):
        """
        Affiche le polygone en adaptant automatiquement le zoom.
        
        Args:
            polygone: Le polygone à afficher
            scale_factor: Facteur multiplicateur pour agrandir la figure (par défaut 10)
        """
        self.polygone = polygone
        turtle_drawer = turtle.Turtle()
        turtle_drawer.speed(0)
        
        # Calculer les limites du polygone
        if polygone.liste_sommets:
            x_coords = [point[1][0] for point in polygone.liste_sommets]
            y_coords = [point[1][1] for point in polygone.liste_sommets]
            
            min_x = min(x_coords) * scale_factor
            max_x = max(x_coords) * scale_factor
            min_y = min(y_coords) * scale_factor
            max_y = max(y_coords) * scale_factor
            
            # Ajouter des marges autour de la figure
            margin = 50
            min_x -= margin
            max_x += margin
            min_y -= margin
            max_y += margin
            
            # Adapter le système de coordonnées de turtle
            self.screen.setworldcoordinates(min_x, min_y, max_x, max_y)
        
        turtle_drawer.penup()  # Relever le stylo au départ
        
        # Afficher les points nommés
        for nom_sommet, point in polygone.liste_sommets:
            x, y = point[0] * scale_factor, point[1] * scale_factor
            turtle_drawer.goto(x, y)
            turtle_drawer.dot(5)
            # Écrire le nom du sommet
            turtle_drawer.penup()
            turtle_drawer.goto(x + 5, y + 5)
            turtle_drawer.write(nom_sommet, font=("Arial", 10, "normal"))
            turtle_drawer.penup()
        
        # Draw lines between points
        turtle_drawer.penup()
        first_point = polygone.liste_sommets[0][1]
        turtle_drawer.goto(first_point[0] * scale_factor, first_point[1] * scale_factor)
        turtle_drawer.pendown()
        
        for nom_sommet, point in polygone.liste_sommets[1:]:
            turtle_drawer.goto(point[0] * scale_factor, point[1] * scale_factor)
        
        turtle_drawer.goto(first_point[0] * scale_factor, first_point[1] * scale_factor)
        self.screen.mainloop()