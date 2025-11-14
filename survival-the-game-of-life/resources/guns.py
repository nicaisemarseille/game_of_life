import numpy as np
from resources.ennemy import *

obstacle={'cellule-seule':np.array([[3]])
          ,'ligne-horiz2':np.array([[3,3]]),'ligne-horiz3':np.array([[3,3,3]]),'ligne-horiz4':np.array([[3,3,3,3]]),'ligne-horiz5':np.array([[3 for i in range(20)]]),'ligne-horiz6':np.array([[3,3,3,3,3,3]]),'ligne-horiz7':np.array([[3,3,3,3,3,3,3]]),'ligne-horiz8':np.array([[3,3,3,3,3,3,3,3]]),'ligne-horiz9':np.array([[3,3,3,3,3,3,3,3,3]]),'ligne-horiz10':np.array([[3,3,3,3,3,3,3,3,3,3]])
          ,'ligne-verti2':np.array([[3],[3]]),'ligne-verti3':np.array([[3],[3],[3]]),'ligne-verti4':np.array([[3],[3],[3],[3]]),'ligne-verti5':np.array([[3] for _ in range(20)]),'ligne-verti6':np.array([[3],[3],[3],[3],[3],[3]]),'ligne-verti7':np.array([[3],[3],[3],[3],[3],[3],[3]]),'ligne-verti8':np.array([[3],[3],[3],[3],[3],[3],[3],[3]]),'ligne-verti9':np.array([[3],[3],[3],[3],[3],[3],[3],[3],[3]]),'ligne-verti10':np.array([[3],[3],[3],[3],[3],[3],[3],[3],[3],[3]])
          ,'cube2*2':np.array([[3,3],[3,3]])
          ,'coin-haut-droite':np.array([[3,3,3,3,3],[0,0,0,0,3],[0,0,0,0,3],[0,0,0,0,3],[0,0,0,0,3]])
          ,'coin-haut-gauche':np.array([[3,3,3,3,3],[3,0,0,0,0],[3,0,0,0,0],[3,0,0,0,0],[3,0,0,0,0]])  
          ,'coin-bas-droite':np.array([[0,0,0,0,0,3],[0,0,0,0,0,3],[0,0,0,0,0,3],[0,0,0,0,0,3],[3,3,3,3,3,3]])
          ,'coin-bas-gauche':np.array([[3,0,0,0,0],[3,0,0,0,0],[3,0,0,0,0],[3,0,0,0,0],[3,3,3,3,3]])}


guns_matrix = {
    "glider": np.array([
        [1, 0, 1],
        [0, 1, 1],
        [0, 1, 0]],
    ),
    "bombe": np.array([
        [0, 1, 0, 0, 0, 1, 0],
        [1, 1, 1, 0, 1, 1, 1],
        [0, 1, 0, 0, 0, 1, 0]]
    ),
    "missile_gauche": np.array([[0, 1, 0, 0, 1],
                                [1, 0, 0, 0, 0],
                                [1, 0, 0, 0, 1],
                                [1, 1, 1, 1, 0]]
                               ),
    "missile_droite": np.array([[1, 0, 0, 1, 0],
                                [0, 0, 0, 0, 1],
                                [1, 0, 0, 0, 1],
                                [0, 1, 1, 1, 1]]
                               ),
    "missile_haut": np.array([[0, 1, 1, 0, 0, 1, 1, 0],
                              [0, 0, 0, 1, 1, 0, 0, 0],
                              [0, 0, 0, 1, 1, 0, 0, 0],
                              [1, 0, 1, 0, 0, 1, 0, 1],
                              [1, 0, 0, 0, 0, 0, 0, 1],
                              [0, 0, 0, 0, 0, 0, 0, 0],
                              [1, 0, 0, 0, 0, 0, 0, 1],
                              [0, 1, 1, 0, 0, 1, 1, 0],
                              [0, 0, 1, 1, 1, 1, 0, 0],
                              [0, 0, 0, 0, 0, 0, 0, 0],
                              [0, 0, 0, 1, 1, 0, 0, 0],
                              [0, 0, 0, 1, 1, 0, 0, 0]]
                             ),
    "missile_bas": np.flip(np.array([[0, 1, 1, 0, 0, 1, 1, 0],
                                     [0, 0, 0, 1, 1, 0, 0, 0],
                                     [0, 0, 0, 1, 1, 0, 0, 0],
                                     [1, 0, 1, 0, 0, 1, 0, 1],
                                     [1, 0, 0, 0, 0, 0, 0, 1],
                                     [0, 0, 0, 0, 0, 0, 0, 0],
                                     [1, 0, 0, 0, 0, 0, 0, 1],
                                     [0, 1, 1, 0, 0, 1, 1, 0],
                                     [0, 0, 1, 1, 1, 1, 0, 0],
                                     [0, 0, 0, 0, 0, 0, 0, 0],
                                     [0, 0, 0, 1, 1, 0, 0, 0],
                                     [0, 0, 0, 1, 1, 0, 0, 0]])
                           ),
    "glider_gun": np.array(
        [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
         [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
         [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
         [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
    ), "flingue" : np.array([[0,0,0,0,0,0,0,1,1,0,1,0,0,0,0,0],
                             [0,0,0,0,1,1,0,1,0,1,1,0,1,1,1,0],
                             [0,1,1,1,1,0,0,1,1,0,0,0,0,0,0,1],
                             [1,0,0,0,0,1,0,0,0,1,0,0,0,1,1,0],
                             [0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0]])}

guns_points = {
    "glider": 10,
    "bombe": 20,
    "missile_gauche": 30,
    "missile_droite": 30,
    "missile_haut": 50,
    "missile_bas": 50,
    "glider_gun": 100,
    "flingue" : 30}

guns_images = {"ennemy1": "resources/button_0 32x32.png",
               "ennemy2": "resources/button_1 32x32.png",
               "ennemy3": "resources/button_2 32x32.png",
               "ennemy4": "resources/button_3 32x32.png",
               "obstacle1": "resources/button_0 32x32.png",
               "obstacle2": "resources/button_1 32x32.png",
               "obstacle3": "resources/button_2 32x32.png",
               "obstacle4": "resources/button_3 32x32.png",
               "glider": "resources/glider 24x24.png",
               "bombe": "resources/bombe 56x24.png",
               "missile_gauche": "resources/missile_gauche 40x32.png",
               "missile_droite": "resources/missile_droite 40x32.png",
               "missile_haut": "resources/missile_haut 64x96.png",
               "missile_bas": "resources/missile_bas 64x96.png",
               "glider_gun": "resources/glider_gun 288x72.png",
               "flingue": "resources/flingue 128x40.png"}
