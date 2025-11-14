# Survival: The Game of Life

## Description

Survival: The Game of Life est un jeu inspiré du Jeu de la Vie de Conway. Le joueur a pour objectif de détruire les cellules ennemies (en rouge) dans le temps imparti, en déployant des cellules bleues qui constituent des cannons, des projectiles ...

## Table de matières

- [Installation](#installation)
- [Contrôles](#contrôles)
- [Code](#Code)
    - [main.py](#mainpy)
    - [widgets.py](#widgetspy)
    - [ui.py](#uipy)
    - [fonctions.py](#fonctionspy)
    - [conv_rle_mat.py](#onvrlematpy)


## Installation

Avant d'éxecuter le jeu, installer les modules nécessaire en exécutatant la commande ```pip install -r requirements.txt```.
Pour exécuter le jeu, il suffit de cloner le dépôt git: https://gitlab-cw2.centralesupelec.fr/mouad.leachouri/survival-the-game-of-life, de se placer dans le dossier survival-the-game-of-life, et d'éxecuter le fichier python ```main.py```

## Contrôles

Le jeu est un simple jeu drag&drop. Il suffit de glisser vos guns (tant que vous avez assez de points) et d'essayer d'exploser les cellules ennemies, bonne chance à vous!

## Code

### main.py

C'est le fichier principal du jeu. Il importe les niveaux enregistrés dans la base de donnée ```levels.json``` et les images nécessaires au bon fonctionnement du jeu, et définit les différentes interfaces du jeu et les met en harmonie par des transitions provoquées par des clics sur des boutons, afin que l'ensemble du jeu soit cohérent. Il s'occupe aussi de la musique et des effets sonores du jeu.

### widgets.py

C'est un fichier python définissant les classes qui gouvernent l'affichage des:
- Boutons: (objets ```Button```) des objets qu'on peut cliquer et qui renvoient une valeur booléenne correspondant à leur état (True: cliqué).
- Glissables: (objets ```Draggable```) des objets qu'on peut glisser et poser dans des positions particulières et qui renvoient une valeur booléenne qui corresponde à leur état (True: dropped).
- Barre de Vie: (objet ```BareDeVie```) objet graphique qui indique le pourcentage d'ennemis restants.

### ui.py

C'est un fichier python définissant les classes qui gouvernent les diffeérentes interfaces graphiques:
- Grille: (objet ```Grid``` ) un objet spécial pour le jeu, responsable de la représentation graphique de l'univers.
- Interface: (objet ```Interface```) une classe mère, responsable de la représentation graphique de toutes les interfaces du jeu.
- Niveau: (objet ```Level```) sous-classe de Interface, mais plus adaptée à la représentation graphique des niveaux du jeu.

### fonctions.py

Ce sont les outils qui servent à opérer sur l'univers et à définir les règles qui régissent les interactions entre les cellules:
- Vides: en blanc, représentées par des 0.
- Alliées: en bleu, représentées par des 1.
- Ennemies: en rouge, représentées par des 2.
- Obstacles: en noir, représentées par des 3.

### conv_rle_mat.py

C'est un outil pour convertir des strings qui représentent les structures du jeu de la vie, couramment trouvées sur internet, en des matrices numpy adaptées.

## Contributeurs

- DELEST Aurélien [@aurelien.delest] (https://gitlab-cw5.centralesupelec.fr/aurelien.delest)
- NICAISE Maxime [@maxime.nicaise] (https://gitlab-cw5.centralesupelec.fr/maxime.nicaise)
- MADRANGES Noe [@noe.madranges] (https://gitlab-cw5.centralesupelec.fr/noe.madranges)
- JACQUIER Nathanaël [@nathanael.jacquier] (https://gitlab-cw5.centralesupelec.fr/nathanael.jacquier)
- MEDYOUNI EL HASSOUNI Achraf [@achraf.medyounielhassouni] (https://gitlab-cw5.centralesupelec.fr/achraf.medyounielhassouni)
- LEACHOURI Mouad [@mouad.leachouri] (https://gitlab-cw5.centralesupelec.fr/mouad.leachouri)