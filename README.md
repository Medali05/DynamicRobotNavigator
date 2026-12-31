Dynamic Robot Navigator

Application Python/Pygame simulant la navigation dynamique d'un robot dans une grille avec obstacles, départ/destination modifiables et portes colorées.

Le projet utilise l'algorithme A* avec tas binaire pour rechercher le meilleur chemin. Il propose trois niveaux de difficulté :

navigation sur une carte fixe ;
obstacles et portes dynamiques ;
navigation sous budget de temps avec plan de repli.
Fonctionnalités
Recherche du plus court chemin avec A* ;
déplacements en 4 ou 8 directions ;
heuristiques Manhattan et octile ;
budget de calcul réglable pour le niveau 3 ;
replanification sélective lorsque le chemin devient invalide ;
obstacles isolés et grands obstacles ;
mode expérimental à cinq portes colorées ;
labyrinthe, cartes aléatoires et cartes jusqu'à 100 × 100 proposées par l'interface ;
zoom sur le robot, plein écran, contrôle pas à pas et animation Pygame ;
comparaison locale avec Dijkstra et une variante A* utilisant une liste.
Prérequis
Python 3.10 ou supérieur ;
Pygame.

Vérifier l'installation de Python :

powershell
py --version
Installation

Depuis la racine du projet :

powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install pygame

Si l'exécution des scripts est bloquée dans PowerShell :

powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
Démarrage

Lancer l'application depuis la racine du projet :

powershell
py main.py

L'application initiale utilise une grille de 60 × 60 avec une graine aléatoire fixe.

Utilisation
Niveaux
Niveau	Comportement
Niveau 1	Recherche un chemin complet sur une carte fixe puis déplace le robot
Niveau 2	Observe les obstacles dynamiques et replanifie lorsqu'un chemin devient invalide
Niveau 3	Utilise un budget temporel ; retourne un plan de repli si la cible n'est pas atteinte à temps
Contrôles
Action	Contrôle
Modifier les obstacles	Clic gauche
Effacer un obstacle	Clic droit
Déplacer le robot	Sélectionner « Robot », puis cliquer
Déplacer la destination	Sélectionner « Destination », puis cliquer
Lancer / mettre en pause	Espace
Revenir au départ	R
Activer le zoom	Z, molette ou bouton cible
Plein écran	F11
Quitter le plein écran	Échap

Les principaux paramètres sont disponibles dans le panneau Pygame : niveau, directions, vitesse, densité, budget de calcul, changements dynamiques et taille de la carte.

Architecture
Arborescence du dépôt
text
DynamicRobotNavigator-MAIN/
├── algorithms/
│   ├── search/
│   │   ├── astar.py
│   │   ├── heuristic.py
│   │   ├── path_manager.py
│   │   ├── result.py
│   │   ├── shortest_path.py
│   │   └── __init__.py
│   ├── world/
│   │   ├── grid.py
│   │   ├── maps.py
│   │   ├── node.py
│   │   └── __init__.py
│   ├── __init__.py
│   └── constants.py
├── tests/
│   └── comparaison.py
├── ui/
│   ├── app.py
│   ├── sprites.py
│   ├── theme.py
│   ├── widgets.py
│   └── __init__.py
├── main.py
├── simulation.py
└── README.md

Les dossiers __pycache__/ sont générés automatiquement par Python ; ils ne font pas partie du dépôt (voir .gitignore).

Rôle des fichiers
Fichier	Rôle
main.py	Point d'entrée : lance App().run()
ui/app.py	Boucle Pygame, panneau de paramètres et commandes graphiques
ui/sprites.py, theme.py, widgets.py	Dessin des sprites, couleurs et polices, composants d'interface
simulation.py	État de la simulation (grille, robot, niveaux 1 à 3) et replanification
algorithms/constants.py	√2, infini, directions 4 et 8
algorithms/world/grid.py	Grille, obstacles et voisins
algorithms/world/node.py	Nœud temporaire de recherche (g, parent)
algorithms/world/maps.py	Cartes aléatoires et labyrinthes
algorithms/search/astar.py	Recherche A* (tas pour l'application, liste pour la comparaison)
algorithms/search/heuristic.py	Heuristiques Manhattan et octile
algorithms/search/shortest_path.py	Interface de recherche appelée par simulation.py
algorithms/search/path_manager.py	Reconstruction du chemin à partir des parents
algorithms/search/result.py	Résultat et statistiques d'une recherche
tests/comparaison.py	Comparaison locale : Dijkstra, A* avec liste, A* avec tas
Dépendances entre modules
text
main.py
└── ui/app.py                 Boucle Pygame et commandes graphiques
    └── simulation.py         État de la simulation et replanification
        └── algorithms/
            ├── world/        La carte : grid, node, maps
            └── search/       Le calcul : astar, heuristic, shortest_path, path_manager, result

Le calcul est indépendant de Pygame : Simulation utilise shortest_path(), tandis que ui/app.py se limite à l'affichage et aux interactions.

Fonctionnement de l'algorithme

A* évalue chaque case avec :

text
f = g + h

g : coût réel depuis le départ
h : coût estimé jusqu'à la cible
Manhattan est utilisée en 4 directions ;
octile est utilisée en 8 directions ;
les déplacements diagonaux coûtent √2 ;
une diagonale ne peut pas couper le coin entre deux obstacles.

Chaque recherche commence depuis la position courante du robot. L'algorithme place les cases dans un tas binaire, puis :

extrait la case ayant le plus petit f ;
vérifie si cette case est la cible ;
examine ses voisins libres ;
améliore leur coût g et met à jour leur parent ;
les réinsère dans le tas si nécessaire.

Une fois la cible atteinte, PathManager remonte les pointeurs parent pour reconstruire le chemin.

Structures de données
Structure	Rôle
Grid.blocked	Tableau 2D des cases libres ou bloquées
AStar.nodes	Dictionnaire associant chaque coordonnée à un Node
heapq	File de priorité binaire
AStar.fermees	Ensemble des cases déjà développées
Node.parent	Prédécesseur utilisé pour reconstruire le chemin
Node.__slots__	Réduction de la mémoire réservée à chaque nœud
SearchResult	Chemin, coût, durée, nombre de cases explorées et état

Les voisins sont calculés à la demande ; le graphe n'est donc pas construit sous forme de matrice d'adjacence.

Complexité

Soient :

V le nombre de cases libres visitées ;
E le nombre de transitions du graphe ;
n le nombre d'entrées présentes dans la file ouverte.

Pour A* avec tas :

insertion/suppression : O(log n) ;
nombre d'arêtes sur une grille : E ≤ 4V ou E ≤ 8V ;
pire cas sur une grille : O(V log V) ;
mémoire de recherche : O(V) ;
reconstruction du chemin : O(L), avec L le nombre de cases du chemin.

La variante utilisant une liste existe uniquement pour comparer les performances. Elle peut nécessiter O(n) pour trouver puis retirer le minimum et atteindre O(V²) dans le pire cas.

Niveau 3 : budget temporel

Le budget de calcul est exprimé en millisecondes. Le chronomètre est vérifié toutes les 64 cases développées afin d'éviter une mesure d'horloge trop coûteuse.

Lorsque l'échéance est dépassée :

la recherche s'arrête ;
SearchResult.timed_out vaut True ;
le chemin reconstruit mène vers la case développée ayant la plus petite heuristique h ;
l'interface affiche ce plan de repli en orange ;
les pas suivants poursuivent la recherche depuis la nouvelle position.

Le budget est approximatif : dépasser légèrement l'échéance est possible entre deux contrôles de l'horloge.

Comparaison et tests

Le script fourni compare A* guidé, Dijkstra et les versions avec liste/tas :

powershell
py tests\comparaison.py

Il vérifie notamment que A* avec liste et A* avec tas trouvent la même longueur de chemin lorsqu'ils vont jusqu'à la cible.

Performances

Les valeurs ci-dessous sont des mesures de la machine utilisée pour le développement, pas des garanties universelles.

Dans les essais rapportés (cartes aléatoires, trajet d'un coin à l'autre) :

60 × 60 : environ 3,9 ms en moyenne ;
80 × 80 : environ 10 ms en moyenne ;
100 × 100 : environ 11 ms en moyenne ;
une recherche peut développer moins de 12 % des cases grâce à l'heuristique.

Les temps varient selon la machine, la densité d'obstacles, la position du départ, la destination et le chemin actuellement disponible.

Limites
les mesures ne couvrent pas toutes les configurations possibles ;
le budget temporel est approximatif ;
chaque replanification repart depuis la position courante ;
les performances dépendent fortement de la carte ;
les résultats du niveau 3 peuvent être partiels sous budget très faible ;
la taille 200 × 200 est connue par Simulation, mais n'est pas proposée par la taille de carte actuelle de l'interface.
Auteurs

Projet réalisé par :

LEBSIR Mohamed Ali
LAADJ Zakaria

Module : Programmation avancée
Encadrement : M. GOUTAL Abdelhak
Université Abderrahmane Mira — Béjaïa
Master 1 — Administration et Sécurité des Réseaux Informatiques