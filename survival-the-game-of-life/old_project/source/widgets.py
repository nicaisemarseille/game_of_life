import pygame
class Button:
    
    def __init__(self, center: tuple, image, scale: float = 1):
        height = int(scale * image.get_height())
        width = int(scale * image.get_width())
        self.image = pygame.transform.scale(image, (width, height))
        self.rect = self.image.get_rect()
        self.rect.center = center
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