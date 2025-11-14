import pygame
import source.widgets as widgets
import source.ui as ui
import numpy
import resources.levels as db

# import levels from database
levels = list(db.load_levels().values())

# define parameters
window_width, window_height = 1280, 768
fps = 60
upper_bar_height = 64
lower_bar_height = 128
cell_size = 8

# initialize pygame
pygame.init()

# set up screen, clock, icon and title
screen = pygame.display.set_mode((window_width, window_height))
clock = pygame.time.Clock()
icon = pygame.image.load("resources/icon.png")
pygame.display.set_icon(icon)
pygame.display.set_caption("Survival: The Game of Life")

# load music and sound
pygame.mixer.init()
pygame.mixer.music.load("resources/music.mp3")
click = pygame.mixer.Sound("resources/click.mp3")
win = pygame.mixer.Sound("resources/win.mp3")
lose = pygame.mixer.Sound("resources/lose.mp3")

# load images
main_menu_background = pygame.image.load("resources/main_menu_background 1280x768.png")
background = pygame.image.load("resources/background 1280x768.png")
gameplay_background = pygame.image.load("resources/gameplay_background 1280x768.png")
win_background = pygame.image.load("resources/win_background 1280x768.png")
lose_background = pygame.image.load("resources/lose_background 1280x768.png")
credits_background = pygame.image.load("resources/credits_background 1280x768.png")
campaign_button_img = pygame.image.load("resources/campaign_button 256x64.png")
credits_button_img = pygame.image.load("resources/credits_button 256x64.png")
exit_button_img = pygame.image.load("resources/exit_button 256x64.png")
level_button_images = {str(i): pygame.image.load(f"resources/button_{i} 128x128.png") for i in range(1, len(levels) + 1)}
level_selection_button_img = pygame.image.load("resources/level_selection_button 256x64.png")
main_menu_button_img = pygame.image.load("resources/main_menu_button 256x64.png")
start_button_img = pygame.image.load("resources/start_button 128x64.png")
restart_button_img = pygame.image.load("resources/restart_button 128x64.png")
back_button_img = pygame.image.load("resources/back_button 128x64.png")

# define buttons
campaign_button = widgets.Button((640, 320), campaign_button_img)
credits_button = widgets.Button((640, 448), credits_button_img)
exit_button = widgets.Button((640, 576), exit_button_img)
level_buttons = {}
level_button_size = 128
n = 9
for i in range(1, len(levels) + 1):
    x = ((i - 1) % n) * (level_button_size + 13) + level_button_size // 2 + 10
    y = ((i - 1) // n) * (level_button_size + 10) + level_button_size // 2 + 10
    level_buttons[str(i)] = widgets.Button((x, y), level_button_images[str(i)])
level_selection_button = widgets.Button((128, window_height - 3 * lower_bar_height // 4), level_selection_button_img)
main_menu_button = widgets.Button((128, window_height - lower_bar_height // 4), main_menu_button_img)
start_button = widgets.Button((window_width - 64, window_height - 3 * lower_bar_height // 4), start_button_img)
restart_button = widgets.Button((window_width - 64, window_height - lower_bar_height // 4), restart_button_img)
back_button = widgets.Button((window_width - 128, window_height - lower_bar_height // 2), back_button_img)
level_buttons["back_button"] = back_button
level_selection_button_middle = widgets.Button((window_width // 2, window_height - lower_bar_height // 2),
                                               level_selection_button_img)

# set up interfaces
level_menu = ui.Interface(background, level_buttons)
main_menu = ui.Interface(main_menu_background, {"campaign_button": campaign_button,
                                                "credits_button": credits_button,
                                                "exit_button": exit_button})
credits_interface = ui.Interface(credits_background, {"back_button": back_button})
win_interface = ui.Interface(win_background, {"level_selection_button": level_selection_button_middle})
lose_interface = ui.Interface(lose_background, {"level_selection_button": level_selection_button_middle})

# main loop
running = True
current_interface = main_menu
pygame.mixer.music.play(loops=-1)
while running:
    
    # event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        current_interface.event_handler(event)

    clicked_button, dropped_draggable = current_interface.draw(screen)

    # define button actions
    if clicked_button:
        click.play()
        match clicked_button:
            case "campaign_button":
                current_interface = level_menu
            case "credits_button":
                current_interface = credits_interface
            case "exit_button":
                running = False
            case "restart_button":
                current_interface.reinit()
            case "start_button":
                current_interface.pause = False
            case "level_selection_button":
                pygame.mixer.music.unpause()
                current_interface = level_menu
            case "main_menu_button":
                current_interface = main_menu
            case "back_button":
                current_interface = main_menu
            case clicked_button:
                level = levels[int(clicked_button) - 1]
                grid = ui.Grid(numpy.array(level['univers']), cell_size, (upper_bar_height, 0))
                current_interface = ui.Level(grid, screen, level['points'], level['guns'].keys(), 30,
                                             gameplay_background,
                                             buttons={"start_button": start_button,
                                                      "restart_button": restart_button,
                                                      "level_selection_button": level_selection_button,
                                                      "main_menu_button": main_menu_button})
    if type(current_interface) is ui.Level:
        if current_interface.bdv.vie == 0:
            pygame.mixer.music.pause()
            win.play()
            current_interface = win_interface
        elif current_interface.remaining_time < 0:
            current_interface = lose_interface
            pygame.mixer.music.pause()
            lose.play()

            # update display
    clock.tick(fps)
    pygame.display.flip()

# quit pygame
pygame.quit()
