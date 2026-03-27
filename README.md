# Projet Algo Avancée

Python 3.14.2
ROUCHOUZE Hélène
BIHET Lucie
2026

## Packages

### Classe & Model

classe.py sert à implémenter la classe qui définit les polygones, les cordes, les points, tous les objets nécessaires et certaines méthodes utiles à leur fonctionnement.
model.py sert à la partie affichage avec turtle.

### Dynamique, Essais_Successifs & Glouton
Ces trois fonctions implémentent chacune les algorithmes décrits dans leur nom.

## Comment lancer le programme

### Main

1. Deux polygones sont prédéfinis (11 et 5 sommets). Vous pouvez modifier la variable `polygone_a_tester` pour choisir quel polygone analyser.

3. Exécution des 4 algorithmes différents :
   - **Essais successifs avec élagage** : Algorithme naïf optimisé
   - **Essais successifs sans élagage** : Algorithme naïf exhaustif
   - **Dynamique** : Programmation dynamique pour trouver la triangulation minimale
   - **Glouton** : Approche gloutonne

4. **Mesurer et comparer les performances** : Pour chaque algorithme, le temps d'exécution et la longueur totale de la triangulation minimale sont affichés.

**Lancer le programme :**
```bash
python main.py
```

**Note** : À partir de 14 sommets, les algorithmes naïfs deviennent trop lents (> 2 min).

### Tracer comparaison

1. **Lecture du fichier CSV** : Récupère les temps d'exécution stockés dans `comparaison_trouver_triangulation_minimale.csv` (généré par nous précédemment)

2. 
   - **Graphique 1** : Comparaison des 4 algorithmes (avec élagage, sans élagage, dynamique, glouton)
   - **Graphique 2** : Zoom sur dynamique et glouton
   - **Graphique 3** : Glouton seul

**Lancer le programme :**
```bash
python tracer_comparaison.py
```

**Prérequis** : Le fichier `comparaison_trouver_triangulation_minimale.csv` et `polygones.txt`doit exister