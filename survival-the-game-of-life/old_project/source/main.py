import numpy as np 
import random as rd 
from matplotlib import pyplot as plt, animation as animation
import argparse



def genere_univers(taille: tuple):
    return np.zeros(taille)

def cree_amorce(p, q):
    return np.random.randint(2, size=(p,q))

def place_amorce_dans_grille(grille, amorce):
    n = len(grille)
    m = len(grille[0])
    p = len(amorce)
    q = len(amorce[0])
    x0 = rd.randint(0, n-1)
    y0 = rd.randint(0, m-1)
    for i in range(0, p):
        for j in range(0, q):
            grille[(x0+i)%n][(y0+j)%m] = amorce[i][j]

def nb_voisins(grille, i, j):
    n, m = len(grille), len(grille[0])
    voisins = {(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)}
    return sum([grille[(i+x)%n, (j+y)%m] > 0 for x, y in voisins])

def evolue(grille):
    nouvelle_grille = grille.copy()
    n, m = len(grille), len(grille[0])
    for i in range(n):
        for j in range(m):
            nb = nb_voisins(grille, i, j)
            if grille[i, j] > 0:
                if nb < 2 or nb > 3: nouvelle_grille[i, j] = 0
                elif grille[i, j] < 10: nouvelle_grille[i, j] += 1
            elif nb == 3 : nouvelle_grille[i, j] = 1
    grille[::] = nouvelle_grille
    return grille
def affiche_univers(universe):
    for l in universe:
        for e in l:
            print(e, end=" ")
        print("\n", end="")

def affiche_etat_final_text(n, m, p, q, nb_iter):
    grille = donne_etat_final(n,m,p,q,nb_iter)
    affiche_univers(grille)

def donne_etat_final(n,m,p,q,nb_iter):
    grille = genere_univers((n, m))
    amorce = cree_amorce(p, q)
    place_amorce_dans_grille(grille, amorce)
    for i in range(nb_iter):
        evolue(grille)
    return grille

def affiche_etat_final_plot(grille):
    plt.imshow(grille)
    plt.show()

def affiche_animation(n, m, p, q):
    grille = genere_univers((n, m))
    amorce = cree_amorce(p, q)
    place_amorce_dans_grille(grille, amorce)
    fig = plt.figure()
    def animate(frame):
        evolue(grille)
        return plt.imshow(grille)
    ani = animation.FuncAnimation(fig=fig, func=animate, frames=60, interval=1)
    plt.show()



if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("n")
    parser.add_argument("m")
    parser.add_argument("p")
    parser.add_argument("q")
    parser.add_argument("animation")
    args = parser.parse_args()
    print(args.animation)
    if int(args.animation) == 0:
        affiche_animation(int(args.n), int(args.m),int(args.p),int(args.q))
    else:
        nb_iter = int(input("entrer le nombre d'iteration pour s'arreter: "))
        affiche_etat_final_plot(donne_etat_final(int(args.n), int(args.m),int(args.p),int(args.q), nb_iter))




