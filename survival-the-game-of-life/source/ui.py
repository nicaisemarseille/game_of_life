import source.functions as functions
from resources.guns import *
import source.widgets as widgets
import pygame
import numpy


class Grid:
    def __init__(self, universe: numpy.array, cell_size, topleft: tuple):
        self.universe = universe
        self.init_universe = numpy.array([row.copy() for row in universe])
        self.cell_size = cell_size
        self.topleft = topleft
        self.width = len(universe[0])*cell_size
        self.height = len(universe) * cell_size

    def draw(self, surface: pygame.surface.Surface):
        top, left = self.topleft
        area_width, area_height = len(self.universe[0])*self.cell_size, len(self.universe)*self.cell_size,
        for x in range(left, left + area_width, self.cell_size):
            pygame.draw.line(surface, "black", (x, top), (x, top + area_height))
        for y in range(top, top + area_height, self.cell_size):
            pygame.draw.line(surface, "black", (left, y), (left + area_width, y))
        for i in range(len(self.universe)):
            for j in range(len(self.universe[0])):
                cell = pygame.rect.Rect(j*self.cell_size, top + i*self.cell_size, self.cell_size, self.cell_size)
                match self.universe[i, j]:
                    case 1: pygame.draw.rect(surface, "blue", cell)
                    case 2: pygame.draw.rect(surface, "red", cell)
                    case 3: pygame.draw.rect(surface, "black", cell)

    def reinit(self):
        self.universe = self.init_universe.copy()


class Interface:
    def __init__(self, background=None, buttons: dict = None, draggables: dict = None, texts: dict = None, font=None):
        self.background = background
        if background is None:
            self.background = pygame.image.load("resources/background.png")
        else:
            self.background = background
        if buttons is not None:
            self.buttons = buttons
        else:
            self.buttons = {}
        if draggables is not None:
            self.draggables = draggables
        else:
            self.draggables = {}
        if texts is not None:
            self.texts = texts
        else:
            self.texts = {}
        if font is None:
            self.font = pygame.font.Font("resources/eightbitdragon.ttf", 25)
        else:
            self.font = font

    def event_handler(self, event):
        for key in self.draggables:
            self.draggables[key].drag_and_drop(event)

    def draw(self, surface: pygame.Surface):
        clicked_button_key = None
        dropped_draggables = []
        surface.blit(self.background, (0, 0))
        for key in self.buttons:
            if self.buttons[key].draw(surface):
                clicked_button_key = key
        for text in self.texts:
            text.draw(surface)
        for key in self.draggables:
            if self.draggables[key].draw(surface):
                dropped_draggables.append(key)
        return clicked_button_key, dropped_draggables


class Level(Interface):
    def __init__(self, grid: Grid, surface: pygame.surface.Surface, init_points: int, gun_list: list[str],
                 total_time: float, background=None, pause=True, buttons: dict = None, draggables: dict = None,
                 texts: dict = None):
        super().__init__(background, buttons, draggables, texts)
        self.total_time = total_time
        self.remaining_time = total_time
        self.grid = grid
        self.init_universe = grid.universe.copy()
        self.init_points = init_points
        self.gun_list = gun_list
        self.surface = surface
        self.pause = pause
        self.remaining_points = init_points
        enemy_health0 = sum([self.grid.universe[i, j] == 2 for i in range(len(self.grid.universe))
                             for j in range(len(self.grid.universe[0]))])
        self.bdv = widgets.BarreDeVie(enemy_health0, enemy_health0)
        self.reset_guns()
        self.can_drop = self.remaining_points >= min([guns_points[key] for key in self.draggables])

    def reset_guns(self):
        
        # add draggables to interface
        top, left = self.grid.topleft
        width, height = self.grid.width, self.grid.height
        area = pygame.rect.Rect(left, top, width, height)
        gun_number, i = len(self.gun_list), 1
        draggable_guns = {}
        for gun in self.gun_list:
            width = len(guns_matrix[gun][0]) * self.grid.cell_size
            height = len(guns_matrix[gun]) * self.grid.cell_size
            destination_rect_list = widgets.rectangles_in_grid(width, height, area, self.grid.cell_size)
            center = (256 + i * 896 // (gun_number + 1), self.surface.get_height() - 64)
            draggable_gun = widgets.DraggableMulti(center, pygame.image.load(guns_images[gun]), destination_rect_list
                                                   )
            draggable_guns[gun] = draggable_gun
            i += 1
        self.draggables = draggable_guns

    def reinit(self):
        self.grid.reinit()
        self.reset_guns()
        self.remaining_points = self.init_points
        self.remaining_time = self.total_time
        self.pause = True

    def draw(self, surface: pygame.surface.Surface, fps=60):

        # draw interface and grid
        clicked_button_key = None
        dropped_draggable_key = None
        dropped = False
        surface.blit(self.background, (0, 0))
        self.grid.draw(self.surface)
        for key in self.buttons:
            if self.buttons[key].draw(surface):
                clicked_button_key = key
        for key in self.draggables:
            if self.draggables[key].draw(surface):
                dropped_draggable_key = key
                dropped = True
        
        # draw points
        points_center = (3 * self.surface.get_width() // 4, 32)
        points_text = widgets.Text("Points: " + str(self.remaining_points), self.font, points_center)
        points_text.draw(self.surface)
        
        # draw time and update
        time_center = (self.surface.get_width() // 2, 32)
        time_text = widgets.Text("Time: " + str(int(self.remaining_time)), self.font, time_center)
        time_text.draw(self.surface)

        # update remaining enemy health
        self.bdv.vie = sum([self.grid.universe[i, j] == 2 for i in range(len(self.grid.universe))
                            for j in range(len(self.grid.universe[0]))])
        health_center = (self.surface.get_width() // 4, 32)
        self.bdv.draw(health_center, self.surface, self.font)

        # drop draggables in grid
        if self.pause:
            if dropped_draggable_key:
                if self.remaining_points >= guns_points[dropped_draggable_key]:
                    area = self.draggables[dropped_draggable_key].rect
                    j, i = area.x // self.grid.cell_size, (area.y - self.grid.topleft[0]) // self.grid.cell_size
                    p, q = len(guns_matrix[dropped_draggable_key]), len(guns_matrix[dropped_draggable_key][0])
                    self.grid.universe[i:i + p, j:j + q] = guns_matrix[dropped_draggable_key]
                    self.remaining_points -= guns_points[dropped_draggable_key]
                    self.draggables.pop(dropped_draggable_key)
                else:
                    self.draggables.pop(dropped_draggable_key)
        
        # evolve the universe
        else:
            functions.evolve(self.grid.universe)
            self.remaining_time -= 5/fps
        if dropped:
            self.reset_guns()
            dropped = False
        return clicked_button_key, dropped_draggable_key

    def event_handler(self, event):
        for key in self.draggables:
            self.draggables[key].drag_and_drop(event, self.can_drop)

