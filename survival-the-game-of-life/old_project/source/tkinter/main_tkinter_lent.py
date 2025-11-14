import numpy as np 
import random as rd 
import argparse
import tkinter as tk
from banque_amorces import seeds


def genere_univers(taille: tuple):
    return np.zeros(taille)

def cree_amorce(p, q):
    amorce=np.random.randint(2, size=(p,q))
    return amorce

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
    return sum([grille[(i+x)%n, (j+y)%m] for x, y in voisins])

def evolue(grille):
    nouvelle_grille = grille.copy()
    n, m = len(grille), len(grille[0])
    for i in range(n):
        for j in range(m):
            nb = nb_voisins(grille, i, j)
            if grille[i, j]:
                if nb < 2 or nb > 3: nouvelle_grille[i, j] = 0
            elif nb == 3: nouvelle_grille[i, j] = 1
    grille[::] = nouvelle_grille


def affiche_grille_tkinter(grille,canvas):
    canvas.delete("all")
    cote = 10
    for i in range(len(grille)):
        for j in range(len(grille[0])):
            x0, y0 = j * cote, i * cote
            x1, y1 = x0 + cote, y0 + cote
            color = "white" if grille[i][j] == 0 else "black"
            canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="gray")
            

def suivante_grille_tkinter(grille,canvas,root):
    evolue(grille)
    affiche_grille_tkinter(grille,canvas)
    root.update()
    root.after(30, suivante_grille_tkinter(grille,canvas,root)) 

def animation_tkinter(n,m,p,q):
    
    grille = genere_univers((n, m))
    amorce = cree_amorce(p, q)
    place_amorce_dans_grille(grille, amorce)
    root = tk.Tk()
    canvas = tk.Canvas(root, width=n * 10, height=m * 10)
    canvas.pack()
    suivante_grille_tkinter(grille,canvas,root)
    root.mainloop()
        
def animation_tkinter_amorce(n,m,amorce):
    grille = genere_univers((n, m))
    place_amorce_dans_grille(grille, seeds[amorce])
    root = tk.Tk()
    canvas = tk.Canvas(root, width=n * 10, height=m * 10)
    canvas.pack()
    suivante_grille_tkinter(grille,canvas,root)
    root.mainloop()



def animation_tkinter_avec_widgets():
    root=tk.Tk()
    intruction1 = tk.Label(root, text="donner le nombre de lignes (n):")
    intruction1.pack()
    entree_n1 = tk.IntVar()
    entree_n2 = tk.Entry(root,textvariable=entree_n1)
    entree_n2.pack()
    intruction2 = tk.Label(root, text="donner le nolbre de colonnes (m):")
    intruction2.pack()
    entree_m1 = tk.IntVar()
    entree_m2 = tk.Entry(root,textvariable=entree_m1)
    entree_m2.pack()
    def depart_animation(n,m):
        intruction1.pack_forget()
        intruction2.pack_forget()
        entree_n2.pack_forget()
        afficheur.pack_forget()
        entree_m2.pack_forget()
        grille = genere_univers((n, m))
        canvas = tk.Canvas(root, width=n * 10, height=m * 10)
        canvas.pack()
        affiche_grille_tkinter(grille,canvas)
        largeur = 10
        hauteur = 10
        cote =10
        boutons=[[] for _ in range (n)]
        flags = [[False for _ in range (m)] for _ in range (n)]
        jeu_en_cours = False
        def clique(i,j):
            x0, y0 = j * cote, i * cote
            x1, y1 = x0 + cote, y0 + cote
            canvas.create_rectangle(x0, y0, x1, y1, fill="black", outline="gray")
            grille[i%n][j%m] =1
            boutons[i][j].configure(bg="black")
            flags[i%n][j%m]=True
            root.update()
        for i in range(n):
            for j in range(m):
                x0, y0 = j * cote, i * cote
                x1, y1 = x0 + cote, y0 + cote
                boutons[i].append(tk.Button(root,command=lambda i=i, j=j: clique(i, j)))
                canvas.create_window((x0 + x1) // 2,(y0 + y1) // 2,window = boutons[i][j], width =largeur,height = hauteur)
        def jeuvie(t):
            if t:
                canvas.pack_forget()
                declencheur.pack_forget()
                canvas2 = tk.Canvas(root, width=n * 10, height=m * 10)
                canvas2.pack()
                affiche_grille_tkinter(grille,canvas2)
                root.update()
                suivante_grille_tkinter(grille,canvas2,root)
        declencheur = tk.Button(root,text = "commencer jeu de la vie",command = lambda t=True: jeuvie(True))
        declencheur.pack()
        root.update()
        root.mainloop()
    def get_user_input():
        nstring = entree_n1.get()
        mstring = entree_n2.get()
        n = int(nstring)
        m = int(mstring)
        depart_animation(n, m)
    afficheur = tk.Button(root, text="affiche grille", command=get_user_input)
    afficheur.pack()
    root.mainloop()

if __name__ == "__main__":
    animation_tkinter_avec_widgets()