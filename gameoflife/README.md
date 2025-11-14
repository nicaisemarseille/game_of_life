# Game of Life

Le Jeu de la vie est un « jeu à zéro joueur », puisqu'il ne nécessite aucune intervention du joueur lors de son déroulement. Il s’agit d’un automate cellulaire, un modèle où chaque état conduit mécaniquement à l’état suivant à partir de règles préétablies.

Le jeu se déroule sur une grille à deux dimensions, théoriquement infinie, dont les cases — appelées « cellules », par analogie avec les cellules vivantes — peuvent prendre deux états distincts : « vivante » ou « morte ».

Une cellule possède huit voisines, qui sont les cellules adjacentes horizontalement, verticalement et diagonalement.

À chaque itération, l'état d’une cellule est entièrement déterminée par l’état de ses huit cellules voisines, selon les règles suivantes :

- une cellule morte possédant exactement trois cellules voisines vivantes devient vivante (elle naît) ;
- une cellule vivante possédant deux ou trois cellules voisines vivantes le reste, sinon elle meurt.

Ce projet git contient plusieurs implémentations du jeu de la vie.

## main.py

Cette première implémentation propose une version du jeu de la vie où une graine aléatoire de dimension choisie par l'utilisateur est placée dans l'univers. Pour l'utiliser, il faut taper dans le terminal la commande suivante :
python main.py n m p q a
où n et m sont respectivement le nombre de lignes et le nombre de colonnes de l'univers, p et q sont le nombre de lignes et de colonnes de la graine aléatoire, et a est un booléen (0 ou 1), qui indique si on préfère voir une animation du jeu de la vie avec matplotlib, ou  l'état final après un certain nombre d'itérations. Auquel cas, ce nombre sera demandé à l'utilisateur dans la console.

## main_tkinter_lent

On propose une deuxième implémentation du jeu de la vie, utilisant la librairie Tkinter et qui offre cette fois la possibilité à l'utilisateur de placer lui même les cellules vivantes avant le début de l'animation. Un clic droit sur une case y placera une cellule vivante, puis on lance la simulation en cliquant sur le bouton en bas.
A cause de la présence d'un grand nombre de widgets boutons, si la taille de la grille choisie par l'utilisateur est trop grande (>60 lignes ou colonnes), l'animation met du temps à se metttre en route.

## main_tkinter_rapide

Toujours en utilisant Tkinter, mais en supprimant les boutons, on obtient une implémentation au fonctionnement moins lent ; ici, la taille de la grille est beaucoup moins limitée, on peut aller jusqu'à 500 cases par 500. Cette version s'utilise de la même façon que la précédente.

## main_pygame

( il faut executer le fichier main_pygame.py depuis source )

Le joueur choisit:

- La taille de l'univers (ne devant pas dépasser une certaine limite en fonction de la taille de la fenêtre par soucis de visibilité des cellules).

- La méthode dont il préfère initialiser le jeu, il en existe trois:
    - Choix 1: L'utilisateur choisit une taille de l'amorce. Cette amorce est remplis arbitrairement par des cellules mortes ou vivantes. Enfin, elle est placée aléatoirement dans l'univers'.
    - Choix 2: L'utilisateur choisit successivement trois noms d'amorces prédéfinies dans le dictionnaire dans "banque_amorces", qui sont posé aléatoirement dans l'univers.
    - Choix 3: L'univers est initialisée vide. Et c'est donc à l'utilisateur de configurer manuellement l'état initial de l'univers.


Une fois l'univers est initialisé: 

- Le bouton "PLAY/PAUSE" en bas de la fenêtre et le boutan ESPACE du clavier permettent de mettre en pause/reprendre l'évolution de l'univers.

- Quand le jeu est en pause, le joueur peut manellement dessiner ou effacer des cellules respectivement par un click/click-and-drag droit ou gauche.

La couleur de chaque cellule indique le nombre de génerations qu'elle a survécu, du jaune (une géneration) à un rouge foncé (10 géneration ou plus).