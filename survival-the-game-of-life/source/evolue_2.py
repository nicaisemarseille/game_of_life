def nb_voisins(grille, i, j):
    n, m = len(grille), len(grille[0])
    voisins = {(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)}
    somme_ami = sum([grille[(i + x) % n, (j + y) % m] == 1 for x, y in voisins])
    somme_ennemi = sum([grille[(i + x) % n, (j + y) % m] == 2 for x, y in voisins])
    return somme_ami, somme_ennemi


def evolue_cellule(grille, i, j):
    if grille[i, j] == 0:
        if nb_voisins(grille, i, j) == (3, 3):
            return 1
        elif nb_voisins(grille, i, j)[0] < 2 and nb_voisins(grille, i, j)[1] == 3:
            return 2
        elif nb_voisins(grille, i, j)[1] < 2 and nb_voisins(grille, i, j)[0] == 3:
            return 1
        return 0
    elif grille[i, j] == 1:
        if nb_voisins(grille, i, j)[1] > 0 or nb_voisins(grille, i, j)[0] < 2 or nb_voisins(grille, i, j)[0] > 3:
            return 0
        return 1
    elif grille[i, j] == 2:
        if nb_voisins(grille, i, j)[0] > 0 or nb_voisins(grille, i, j)[1] < 2 or nb_voisins(grille, i, j)[1] > 3:
            return 0
        return 2


def evolue(grille):
    nouvelle_grille = grille.copy()
    n, m = len(grille), len(grille[0])
    for i in range(n):
        for j in range(m):
            nouvelle_grille[i, j] = evolue_cellule(grille, i, j)
    grille[::] = nouvelle_grille
