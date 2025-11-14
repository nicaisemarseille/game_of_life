import tkinter as tk
from main import *
import time
x_max = 2000
y_max = 1000
n,m = 0,0


def evolue2(grille):
    """autre forme de la fonction evolue qui ne chenge pas la valeur de la grille (juste pour simplifier le code)"""
    nouvelle_grille = grille.copy()
    n, m = len(grille), len(grille[0])
    for i in range(n):
        for j in range(m):
            nb = nb_voisins(grille, i, j)
            if grille[i, j]:
                if nb < 2 or nb > 3: nouvelle_grille[i, j] = 0
            elif nb == 3: nouvelle_grille[i, j] = 1
    return nouvelle_grille


def valider_click(entry_n, entry_m, Root):
    """valide le choix du nombre de lignes et nombre de colonnes et déclenche la fenetre animation"""
    global root, grille
    global n, m
    root = Root
    m = int(entry_n.get())#nombre de lignes --> y
    n = int(entry_m.get())#nombre de colonnes --> x
    grille = genere_univers((n,m))
    root.destroy()
    grille_entre(n,m)

def suivante_grille_tkinter():
    """fonction utilisé pour afficher la grille suivante dans le cadre de simplification du code"""
    global grille, canvas, root
    nouveau = evolue2(grille)
    affiche_etat(nouveau)
    root.update()

def affiche_etat(nouveau):
    """change l'état de la grille vers le nouveau état"""

    global grille, canvas, root
    for i in range(len(grille)):
        x0 = i*x_max/n
        x1 = (i+1)*x_max/n
        for j in range(len(grille[0])):
            y0 = (j*(y_max/m))
            y1 = (j+1)*(y_max/m)
            if grille[i][j] != nouveau[i][j]:
                if nouveau[i][j] == 1:
                    canvas.create_rectangle(x0, y0, x1, y1, fill="black")
                else:
                    canvas.create_rectangle(x0, y0, x1, y1, fill="white")
    grille = nouveau

def affiche_animation():
    """declenché lorsque le button go! est cliqué et affiche l'animation"""
    global grille, canvas
    global root
    global p
    p = True
    while p:
        suivante_grille_tkinter()
        time.sleep(1/64)
        if (grille == evolue2(grille)).all():
            break

def pause_animation():
    """pauses animation"""
    global p
    p = False


def key_pressed(event):
    """attend qu'on click espace"""
    global p
    if p == False:
        affiche_animation()
    else:
        pause_animation()

def grille_entre(n,m):
    """fonction appelé au début de l'affichage de la grille
    prend deux parametres
    n: nombre de lignes
    m: nombre de colonnes"""
    global root
    root = tk.Tk()
    global x_max
    global y_max
    root.geometry(f"{x_max}x{y_max}")
    global canvas
    canvas = tk.Canvas(root)
    for i in range(n):

        x0 = i*x_max/n
        x1 = (i+1)*x_max/n
        for j in range(m):
            
            y0 = (j*(y_max/m))
            y1 = (j+1)*(y_max/m)
            canvas.create_rectangle(
                x0,y0,x1,y1
            )
    canvas.pack(fill=tk.BOTH, expand=True)
    canvas.bind('<Button-1>', click_event)
    button = tk.Button(root, text= "go!", command=affiche_animation)
    button.pack()
    pause = tk.Button(root, text="pause", command= pause_animation)
    pause.pack()
    root.bind("<space>", key_pressed)
    root.mainloop()

def click_event(event):
    """
        implémenté pour valider les cases qui seront vivantes au début de l'animation
    """
    global grille
    i = int(n*event.x/x_max)
    j = int(m*event.y/y_max)
    x0 = i*x_max/n
    x1 = (i+1)*x_max/n
    y0 = (j*(y_max/m))
    y1 = (j+1)*(y_max/m)
    if grille[i,j] == 0:
        grille[i,j] = 1
        canvas.create_rectangle(x0,y0,x1,y1, fill="black")
    else:
        grille[i,j] = 0
        canvas.create_rectangle(x0,y0,x1,y1, fill="white")