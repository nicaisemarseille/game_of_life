import tkinter as tk
from fonctions import *
root = tk.Tk()

#entrée du nombre de lignes
intruction1 = tk.Label(root, text="donner le nombre de lignes:")
intruction1.pack()
n = tk.IntVar()
entry_n = tk.Entry(root, textvariable= n)
entry_n.pack()
#entrée du nombre de colonnes
intruction2 = tk.Label(root, text="donner le nombre de colonnes:")
intruction2.pack()
m = tk.IntVar()
entry_m = tk.Entry(root, textvariable= m)
entry_m.pack()
#button de validation
valider = tk.Button(root, text="afficher la grille", command= lambda x=n, y=m, z=root: valider_click(x,y,z))
valider.pack()
#----------------------------------------------------------------------------------------------------------
# entrée de l'ammorce
#-----------------------------------------------------------------------------------------------------------



root.mainloop()