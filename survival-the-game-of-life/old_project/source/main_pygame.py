from main import *
import pygame, sys, banque_amorces, widgets

pygame.init()
background_raw = pygame.image.load("../resources/background.png")
icon = pygame.image.load("../resources/icon.png")
w, h = (1280, 720)
background = pygame.transform.scale(background_raw, (w, h))
surface = pygame.display.set_mode((w, h))
clock = pygame.time.Clock()
pygame.display.set_icon(icon)
pygame.display.set_caption("The Game of Life")

text_box_img = pygame.image.load("../resources/text_box.png").convert_alpha()
play_pause_img = pygame.image.load("../resources/play_pause_button.png").convert_alpha()

pygame.mixer.init()
pygame.mixer.music.load("../resources/music.mp3")
click = pygame.mixer.Sound("../resources/click.mp3")

# Configure dimensions
def dimensions(H_max, W_max, h, w, cell_size_min):
    cell_size = H_max/h
    if h <= H_max/cell_size_min and w <= W_max/cell_size_min:
        if cell_size*w <= W_max:
            window_size = (cell_size*w, H_max)
        elif cell_size*h <= H_max:
            cell_size = W_max/w
            window_size = (W_max, cell_size*h)
    else: raise ValueError
    return cell_size, window_size

# Take input
def show_text(words):
    font = pygame.font.Font("../resources/eightbitdragon.ttf", 25)
    text = font.render("{}".format(words), True, "black")
    center = surface.get_rect().center
    box = text.get_rect(center = center)
    return box, surface.blit(text, box)
def take_input(message, limit = 100):
    n = ""
    done = False
    while not done:
        surface.blit(background, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
                pygame.quit()
            elif event.type == pygame.KEYDOWN:
                click.play()
                if event.key == pygame.K_RETURN: done = True
                elif event.key == pygame.K_BACKSPACE: n = n[:-1]
                elif len(n) < limit: n += event.unicode
        box, _ = show_text(message + n)
        pygame.rect.Rect.inflate_ip(box, 60, 80)
        text_box = pygame.transform.smoothscale(text_box_img, (box.width, box.height))
        surface.blit(text_box, (box.left, box.top))
        _, text = show_text(message + n)
        pygame.display.flip()
    return n

# Universe size input
cell_size_min, H_max, W_max = 16, 720, 1280
h_max, w_max = H_max//cell_size_min, W_max//cell_size_min
n = int(take_input(f"Universe height (< {h_max + 1}): ", 3))
m = int(take_input(f"Universe width (< {w_max + 1}): ", 3))

# Resize window
cell_size, window_size = dimensions(H_max, W_max, n, m, cell_size_min)
window_size = (window_size[0], window_size[1] + 64)
w, h = window_size
surface = pygame.display.set_mode(window_size)
background = pygame.transform.scale(background_raw, (w, h))

# Loading buttons
play_pause_button = widgets.Button((w // 2, h - 32), play_pause_img, 1 / 3.5)

# Draw universe
def draw(universe):
    n, m = len(universe), len(universe[0])
    for i in range(n):
        for j in range(m):
            cell = pygame.Rect(j*cell_size, i*cell_size, cell_size, cell_size)
            black = ["black"]*10
            blue = ["white", "#E8EAF6", "#C5CAE9", "#9FA8DA", "#7986CB", "#5C6BC0", "#5C6BC0", "#3F51B5", "#3949AB", "#303F9F", "#283593"]
            red = ["white", "#FFCDD2", "#FFCDD2", "#EF9A9A", "#E57373", "#EF5350", "#F44336", "#E53935", "#D32F2F", "#C62828", "#B71C1C"]
            spectrum = ["white", "#E3E700", "#50E100", "#00E481", "#00DBE1", "#005DDB", "#7A00E0", "#C300E2", "#E40083", "#EC000E", "#5F0007"]
            pygame.draw.rect(surface, spectrum[int(universe[i, j])], cell)                
            pygame.draw.rect(surface, "black", cell, 1)
    pygame.display.flip()

choice = int(take_input("Grain choice (1 - 2 - 3): ", 1))
# Choice 1: random grain
if choice == 1:
    p = int(take_input(f"Grain height (< {n + 1}): ", 3))
    q = int(take_input(f"Grain width (< {m + 1}): ", 3))
    universe = donne_etat_final(n, m, p, q, 0)
# Choice 2: choose 3 grains
elif choice == 2:
    universe = genere_univers((n, m))
    for i in range(3):
        grain = banque_amorces.seed(take_input(f"Grain number {i + 1}: "))
        place_amorce_dans_grille(universe, grain)
# Choice 3: manual configuration
elif choice == 3:
    universe = genere_univers((n, m))

# Music
pygame.mixer.init()
pygame.mixer.music.play(loops=-1)

# Animation
fps = 15
pause = True    
while True:
    surface.fill("white")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            click.play()
            pause = not pause
    if play_pause_button.draw(surface):
        pause = not pause
        click.play()
    if pause:
        x, y = pygame.mouse.get_pos()
        if y < h - 64:
            left, _, right = pygame.mouse.get_pressed()
            i, j = int(y/cell_size), int(x/cell_size)
            if left:
                universe[i, j] = 1
            if right:
                universe[i, j] = 0
    if not pause:
        evolue(universe)
    draw(universe)
    clock.tick(fps)
    