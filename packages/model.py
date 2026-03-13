import turtle
from .classe import Polygone

class Modele:
    def __init__(self, screen_width=800, screen_height=600):
        self.polygone : Polygone = None # type: ignore
        self.screen = turtle.Screen()
        self.screen.setup(width=screen_width, height=screen_height)

    def _safe_draw(self, draw_fn):
        """Exécute un dessin turtle en ignorant les fermetures de fenêtre."""
        try:
            draw_fn()
        except turtle.Terminator:
            return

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

        def draw_polygon():
            # Afficher les points nommés
            for nom_sommet, point in polygone.liste_sommets:
                x, y = point[0] * scale_factor, point[1] * scale_factor
                turtle_drawer.goto(x, y)
                turtle_drawer.dot(5)
                turtle_drawer.penup()
                turtle_drawer.goto(x + 5, y + 5)
                turtle_drawer.write(nom_sommet, font=("Arial", 10, "normal"))
                turtle_drawer.penup()

            turtle_drawer.penup()
            first_point = polygone.liste_sommets[0][1]
            turtle_drawer.goto(first_point[0] * scale_factor, first_point[1] * scale_factor)
            turtle_drawer.pendown()

            for _, point in polygone.liste_sommets[1:]:
                turtle_drawer.goto(point[0] * scale_factor, point[1] * scale_factor)

            turtle_drawer.goto(first_point[0] * scale_factor, first_point[1] * scale_factor)

        self._safe_draw(draw_polygon)

    def afficher_cordes(self, polygone, scale_factor=10):
        """Affiche les cordes du polygone."""
        self.polygone : Polygone = polygone

        turtle_drawer = turtle.Turtle()
        turtle_drawer.speed(0)
        turtle_drawer.color("red")

        def draw_cords():
            for corde in self.polygone.cordes:
                s1, s2 = corde
                p1 = self.polygone.get_coordonnees(s1)
                p2 = self.polygone.get_coordonnees(s2)

                if p1 and p2:
                    x1, y1 = p1[0] * scale_factor, p1[1] * scale_factor
                    x2, y2 = p2[0] * scale_factor, p2[1] * scale_factor
                    turtle_drawer.penup()
                    turtle_drawer.goto(x1, y1)
                    turtle_drawer.pendown()
                    turtle_drawer.goto(x2, y2)

        self._safe_draw(draw_cords)

    def demarrer(self):
        """Lance la boucle d'événements Turtle."""
        try:
            self.screen.mainloop()
        except turtle.Terminator:
            return