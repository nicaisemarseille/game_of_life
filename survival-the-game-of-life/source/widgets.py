import pygame


def closest(rectangle: pygame.rect.Rect, rectangle_list):
    closest_rect = -1, None
    max_area = 0
    for i, rect in enumerate(rectangle_list):
        if rectangle.colliderect(rect):
            left = max(rectangle.left, rect.left)
            right = min(rectangle.right, rect.right)
            top = max(rectangle.top, rect.top)
            bottom = min(rectangle.bottom, rect.bottom)
            area = (right - left) * (bottom - top)
            if area > max_area:
                max_area = area
                closest_rect = i, rect
    return closest_rect


def rectangles_in_grid(width: int, height: int, area: pygame.rect.Rect, cell_size: int):
    rect_list = []
    for x in range(0, area.width + 1, cell_size):
        for y in range(0, area.height + 1, cell_size):
            rectangle = pygame.rect.Rect(x, y, width, height)
            if area.contains(rectangle):
                rect_list.append(rectangle)
    return rect_list


class Text:
    def __init__(self, text, font: pygame.font.Font, center: tuple):
        self.text = text
        self.font = font
        self.center = center
        self.surface = font.render("{}".format(text), True, "black")

    def draw(self, surface: pygame.Surface):
        box = self.surface.get_rect(center=self.center)
        surface.blit(self.surface, box)


class Widget:
    def __init__(self, center: tuple, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = center


class Button(Widget):
    def __init__(self, center: tuple, image):
        super().__init__(center, image)
        self.clicked = False

    def draw(self, surface: pygame.surface):
        action = False
        pos = pygame.mouse.get_pos()
        right_click = pygame.mouse.get_pressed()[0]
        if self.rect.collidepoint(pos) and right_click and not self.clicked:
            self.clicked = True
            action = True
        if not right_click:
            self.clicked = False
        surface.blit(self.image, (self.rect.x, self.rect.y))
        return action


class DraggableMono(Widget):
    def __init__(self, center: tuple, image, destination_rect: pygame.rect.Rect):
        super().__init__(center, image)
        self.source_rect = self.rect.copy()
        self.destination_rect = destination_rect
        self.dragged = False
        self.dropped = False

    def draw(self, surface: pygame.surface):
        surface.blit(self.image, self.rect)
        return self.dropped

    def drag_and_drop(self, event: pygame.event.Event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos):
            self.dragged = True
            self.dropped = False
        if self.dragged and event.type == pygame.MOUSEMOTION:
            self.rect.move_ip(event.rel)
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragged = False
            if self.rect.colliderect(self.destination_rect):
                self.rect = self.destination_rect.copy()
                self.dropped = True
            else:
                self.rect = self.source_rect.copy()


class DraggableMulti(Widget):
    def __init__(self, center: tuple, image, destination_rect_list: list):
        super().__init__(center, image)
        self.source_rect = self.rect.copy()
        self.destination_rect_list = destination_rect_list
        self.dragged = False
        self.dropped = False

    def draw(self, surface: pygame.surface):
        surface.blit(self.image, (self.rect.x, self.rect.y))
        return self.dropped

    def drag_and_drop(self, event: pygame.event.Event, condition=True):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos):
            self.dragged = True
            self.dropped = False
        if self.dragged and event.type == pygame.MOUSEMOTION:
            self.rect.move_ip(event.rel)
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragged = False
            if self.rect.collidelist(self.destination_rect_list) != -1 and condition:
                i, rectangle = closest(self.rect, self.destination_rect_list)
                self.rect = rectangle.copy()
                self.dropped = True
            else:
                self.rect = self.source_rect.copy()


class BarreDeVie:
    def __init__(self, vie, vie_max, hauteur=40, largeur=300) -> None:
        self.vie_max = vie_max
        self.vie = vie
        self.hauteur = hauteur
        self.largeur = largeur

    def draw(self, center, surface, font):
        x = center[0]-self.largeur//2
        y = center[1]-self.hauteur//2
        pygame.draw.rect(surface, 'black', (x-1, y-1, self.largeur+2, self.hauteur+2))
        pygame.draw.rect(surface, 'white', (x, y, self.largeur, self.hauteur))
        largeur = self.vie/self.vie_max*self.largeur
        if largeur < self.largeur:
            pygame.draw.rect(surface, 'red', (x, y, largeur, self.hauteur))
        else:
            pygame.draw.rect(surface, 'red', (x, y, self.largeur, self.hauteur))
        Text(str(self.vie)+'/'+str(self.vie_max), font, center).draw(surface)
        Text('Health :', font, (x - 60, center[1])).draw(surface)
