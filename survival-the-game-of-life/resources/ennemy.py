from resources.conv_rle_mat import *
import numpy as np


# structures stables
bloc = np.array([[2, 2], [2, 2]])

tub1 = np.array([[0, 2, 0], [2, 0, 2], [0, 2, 0]])
tub2 = np.array([[0, 2, 0, 0], [2, 0, 2, 0], [0, 2, 0, 2], [0, 0, 2, 0]])
tub3 = np.array([[0, 2, 0, 0, 0], [2, 0, 2, 0, 0], [0, 2, 0, 2, 0], [0, 0, 2, 0, 2], [0, 0, 0, 2, 0]])
tub4 = np.array([[0, 2, 0, 0, 0, 0], [2, 0, 2, 0, 0, 0], [0, 2, 0, 2, 0, 0], [0, 0, 2, 0, 2, 0], [0, 0, 0, 2, 0, 2],
                 [0, 0, 0, 0, 2, 0]])

boat1 = np.array([[2, 2, 0], [2, 0, 2], [0, 2, 0]])
boat2 = np.array([[2, 2, 0, 0], [2, 0, 2, 0], [0, 2, 0, 2], [0, 0, 2, 0]])
boat3 = np.array([[2, 2, 0, 0, 0], [2, 0, 2, 0, 0], [0, 2, 0, 2, 0], [0, 0, 2, 0, 2], [0, 0, 0, 2, 0]])
boat4 = np.array([[2, 2, 0, 0, 0, 0], [2, 0, 2, 0, 0, 0], [0, 2, 0, 2, 0, 0], [0, 0, 2, 0, 2, 0], [0, 0, 0, 2, 0, 2],
                  [0, 0, 0, 0, 2, 0]])

ship1 = np.array([[2, 2, 0], [2, 0, 2], [0, 2, 2]])
ship2 = np.array([[2, 2, 0, 0], [2, 0, 2, 0], [0, 2, 0, 2], [0, 0, 2, 2]])
ship3 = np.array([[2, 2, 0, 0, 0], [2, 0, 2, 0, 0], [0, 2, 0, 2, 0], [0, 0, 2, 0, 2], [0, 0, 0, 2, 2]])
ship4 = np.array([[2, 2, 0, 0, 0, 0], [2, 0, 2, 0, 0, 0], [0, 2, 0, 2, 0, 0], [0, 0, 2, 0, 2, 0], [0, 0, 0, 2, 0, 2],
                  [0, 0, 0, 0, 2, 2]])

snake = np.array([[2, 2, 0, 2], [2, 0, 2, 2]])
carrier = np.array([[2, 2, 0, 0], [2, 0, 0, 2], [0, 0, 2, 2]])
hive = np.array([[0, 2, 2, 0], [2, 0, 0, 2], [0, 2, 2, 0]])
loaf = np.array([[0, 0, 2, 0], [0, 2, 0, 2], [2, 0, 0, 2], [0, 2, 2, 0]])
fishhook = np.array([[2, 2, 0, 0], [2, 0, 2, 0], [0, 0, 2, 0], [0, 0, 2, 2]])

# structure fat stables
fat1 = conv_ennemy(
    "12b2o4b2o$12bo5bo$7b2o5bo5bo7b2o$6bobo4b2o4b2o4b2o2bo$2b2obo2bob2o2bob2o2bob2o2bobo$2bob2obo2b2obo2b2obo2b2obo2b2o$7b2o4b2o4b2o4b2o3bo$3b2obo2b2obo2b2obo2b2obo2b2o2bo$3bob2o2bob2o2bob2o2bob2o2bob3o$7b2o4b2o4b2o4b2o$4b2o2bob2o2bob2o2bob2o2bob2o$4b2obo2b2obo2b2obo2b2obo2b2o$7b2o4b2o4b2o4b2o5b2o$2b3obo2b2obo2b2obo2b2obo2b2obo2bo$o2bob2o2bob2o2bob2o2bob2o2bob3o$2o5b2o4b2o4b2o4b2o$4b2o2bob2o2bob2o2bob2o2bob2o$4b2obo2b2obo2b2obo2b2obo2b2o$7b2o4b2o4b2o4b2o$2b3obo2b2obo2b2obo2b2obo2b2obo$2bo2b2o2bob2o2bob2o2bob2o2bob2o$3bo3b2o4b2o4b2o4b2o$4b2o2bob2o2bob2o2bob2o2bob2obo$5bobo2b2obo2b2obo2b2obo2bob2o$4bo2b2o4b2o4b2o4bobo$4b2o7bo5bo5b2o$15bo5bo$14b2o4b2o!")

fat2 = conv_ennemy(
    "12b2o$9bo3bo$4b2o3b4o13bo$4bo2b2o4b3o4b2o3bobo$5bobo2b2obo2bo2bo2bo2bo2bo$4b2o2bob2o2bo2bo2bo2bob3o$3bo3b2o4b2ob2ob2ob2o$2bo2b2o2bob2o2bo2bo2bo2bob2o$2b3obo2b2obo2bo2bo2bo2b2obo$7b2o4b2ob2ob2ob2o$4b2obo2b2obo2bo2bo2bo2b2o$4b2o2bob2o2bo2bo2bo2bob2o$7b2o4b2ob2ob2ob2o$2obob2o2bob2o2bo2bo2bo2bob3o$ob3obo2b2obo2bo2bo2bo2b2obo2bo$7b2o4b2ob2ob2ob2o5b2o$4b2obo2b2obo2bo2bo2bo2b2o$4b2o2bob2o2bo2bo2bo2bob2o$7b2o4b2ob2ob2ob2o$3bob2o2bob2o2bo2bo2bo2bob3o$3b2obo2b2obo2bo2bo2bo2b2o2bo$7b2o4b2ob2ob2ob2o3bo$2bob2obo2b2obo2bo2bo2bo2b2o$2b2obo2bob2o2bo2bo2bo2bobo$6bobo4b2ob2ob2ob2obo$7b2o6bo2bo2bo2bo$15bobo2bo2bo$16bo4b2o!")

# structures cycliques
blinker = np.array([[2, 2, 2]])
oscillateur = np.array([[2, 2, 0, 0, 0, 2, 0, 0, 0, 2, 2],
                        [2, 2, 0, 0, 2, 2, 2, 0, 0, 2, 2],
                        [0, 0, 2, 2, 2, 0, 2, 2, 2, 0, 0],
                        [0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0],
                        [0, 2, 2, 0, 0, 0, 0, 0, 2, 2, 0],
                        [2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2],
                        [0, 2, 2, 0, 0, 0, 0, 0, 2, 2, 0],
                        [0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0],
                        [0, 0, 2, 2, 2, 0, 2, 2, 2, 0, 0],
                        [2, 2, 0, 0, 2, 2, 2, 0, 0, 2, 2],
                        [2, 2, 0, 0, 0, 2, 0, 0, 0, 2, 2]])

beluchenkoP40 = np.array([[2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0],
                          [2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2],
                          [0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2]])

clock = conv_ennemy("6b2o4b$6b2o4b2$4b4o4b$2obo4bo3b$2obo2bobo3b$3bo2bobob2o$3bobo2bob2o$4b4o4b2$4b2o6b$4b2o!")

figure_eight = conv_ennemy("2o4b$2obo2b$4bob$bo4b$2bob2o$4b2o!")

oscil_stylée = conv_ennemy(
    "2o12b$bo12b$bobo10b$2b2o10b$8bo5b$7b2o5b$8bo5b5$5bo8b$5b2o7b$5bo8b$10b2o2b$10bobob$12bob$12b2o!")

french_kiss = conv_ennemy("o9b$3o7b$3bo6b$2bo2b2o3b$2bo4bo2b$3b2o2bo2b$6bo3b$7b3o$9bo!")

# très gros oscillateur pour niveau difficile
figureeightoncentinal = conv_ennemy(
    "2o48b2o$bo48bo$bobo21b2o21bobo$2b2o8bo12b2o12b2o7b2o$11b2o26bobo$10b2o29bo$11b2o2b2o22b3o4$11b2o2b2o22b3o$10b2o29bo$11b2o26bobo$2b2o8bo12b2o12b2o7b2o$bobo21b2o21bobo$bo48bo$2o48b2o3$23b2o$21bob2o$20bo$23bo$19b2obo$19b2o!")

octogone = conv_ennemy(
    "7b2o$7b2o2$6b4o$5bo4bo$4bo6bo$3bo8bo$2obo8bob2o$2obo8bob2o$3bo8bo$4bo6bo$5bo4bo$6b4o2$7b2o$7b2o!")

eureka = conv_ennemy("bo14bob$obo4bo7bobo$bo3b2ob2o6bob$7bo10b4$7bo10b$bo3b2ob2o6bob$obo4bo7bobo$bo14bo!")

# plutôt gros oscillateur
ocellus = conv_ennemy(
    "7b2o4bo$7b2o3bobo$13bo3$2o2b2o2b2o$2o2b2ob2o16bo$9bo15b3o$22bo5bo$22b6obo$3b2o22bobo$2bo2b2o15b2o2bo2b2o$2bo4b2o13bobo2b2o$2o3bob2o17bobo$bobo23bo$bob6o$2bo5bo$3b3o$5bo19b2o2b2o$25b2o2b2o3$17bo$16bobo3b2o$17bo4b2o!")

twinbees = conv_ennemy("17b2o$2o15bobo7b2o$2o17bo7b2o$17b3o4$17b3o$2o17bo$2o15bobo$17b2o!")

# canons


# guns_matrix_ennemy = {
#     "glider": np.array([
#         [1, 0, 1],
#         [0, 1, 1],
#         [0, 1, 0]],
#     ),
#     "bombe": np.array([
#         [0, 1, 0, 0, 0, 1, 0],
#         [1, 1, 1, 0, 1, 1, 1],
#         [0, 1, 0, 0, 0, 1, 0]]
#     ),
#     "missile_gauche": np.array([[0, 1, 0, 0, 1],
#                                 [1, 0, 0, 0, 0],
#                                 [1, 0, 0, 0, 1],
#                                 [1, 1, 1, 1, 0]]
#                                ),
#     "missile_droite": np.array([[1, 0, 0, 1, 0],
#                                 [0, 0, 0, 0, 1],
#                                 [1, 0, 0, 0, 1],
#                                 [0, 1, 1, 1, 1]]
#                                ),
#     "missile_haut": np.array([[0, 1, 1, 0, 0, 1, 1, 0],
#                               [0, 0, 0, 1, 1, 0, 0, 0],
#                               [0, 0, 0, 1, 1, 0, 0, 0],
#                               [1, 0, 1, 0, 0, 1, 0, 1],
#                               [1, 0, 0, 0, 0, 0, 0, 1],
#                               [0, 0, 0, 0, 0, 0, 0, 0],
#                               [1, 0, 0, 0, 0, 0, 0, 1],
#                               [0, 1, 1, 0, 0, 1, 1, 0],
#                               [0, 0, 1, 1, 1, 1, 0, 0],
#                               [0, 0, 0, 0, 0, 0, 0, 0],
#                               [0, 0, 0, 1, 1, 0, 0, 0],
#                               [0, 0, 0, 1, 1, 0, 0, 0]]
#                              ),
#     "missile_bas": np.flip(np.array([[0, 1, 1, 0, 0, 1, 1, 0],
#                                      [0, 0, 0, 1, 1, 0, 0, 0],
#                                      [0, 0, 0, 1, 1, 0, 0, 0],
#                                      [1, 0, 1, 0, 0, 1, 0, 1],
#                                      [1, 0, 0, 0, 0, 0, 0, 1],
#                                      [0, 0, 0, 0, 0, 0, 0, 0],
#                                      [1, 0, 0, 0, 0, 0, 0, 1],
#                                      [0, 1, 1, 0, 0, 1, 1, 0],
#                                      [0, 0, 1, 1, 1, 1, 0, 0],
#                                      [0, 0, 0, 0, 0, 0, 0, 0],
#                                      [0, 0, 0, 1, 1, 0, 0, 0],
#                                      [0, 0, 0, 1, 1, 0, 0, 0]])
#                            ),
#     "glider_gun": np.array(
#         [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
#          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
#          [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#          [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
#     )}
