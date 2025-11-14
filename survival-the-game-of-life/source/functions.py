import numpy
import random
from resources.guns import *


def neighbour_number(universe, i, j):
    n, m = len(universe), len(universe[0])
    neighbours = {(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)}
    friend_number = enemy_number = 0
    for (x, y) in neighbours:
        if universe[(i + x) % n, (j + y) % m] == 1:
            friend_number += 1
        if universe[(i + x) % n, (j + y) % m] == 2:
            enemy_number += 1
    return friend_number, enemy_number


def evolve_cell(universe, i, j):
    friend_number, enemy_number = neighbour_number(universe, i, j)
    cell = new_cell = universe[i, j]
    if cell == 0:
        if friend_number == 3:
            new_cell = 1
        elif enemy_number == 3:
            new_cell = 2
    elif cell == 1:
        if friend_number < 2 or friend_number > 3 or enemy_number > friend_number:
            new_cell = 0
    elif cell == 2:
        if enemy_number < 2 or enemy_number > 3 or enemy_number < 2 + friend_number:
            new_cell = 0
    return new_cell


def evolve(universe):
    n, m = len(universe), len(universe[0])
    new_universe = universe.copy()
    for i in range(n):
        for j in range(m):
            new_universe[i, j] = evolve_cell(universe, i, j)
    universe[::] = new_universe


def create_grain(p, q, values):
    return numpy.array([[numpy.random.choice(numpy.array(values)) for _ in range(p)] for _ in range(q)])


def put_grain_in_universe(universe, grain):
    n, m = len(universe), len(universe[0])
    p, q = len(grain), len(grain[0])
    r, s = random.randint(0, n - 1), random.randint(0, m - 1)
    for i in range(p):
        for j in range(q):
            universe[(i + r) % n, (j + s) % m] = grain[i, j]


def points_update(points, canon):
    cost = guns_points[canon]
    return points - cost
