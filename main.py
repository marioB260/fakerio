import elements
import pygame

screen_width = 400
screen_height = 700

pygame.init()

design = elements.GameDesign()
func = elements.GameFunctions()
screen = pygame.display.set_mode((screen_width, screen_height))
ui = elements.UI()
audio = elements.Audio()
player = elements.Player(ui)

design.applyWindowDesign()
design.applyBackground(screen, 1)
pygame.display.update()
start = func.start_game()

if start:
    running = True
    while running:

        objects = []
        for i in range(6):
            objects.append(elements.FallingObjects())

        early_quit = func.game_loop(screen, design, player, objects, ui, audio)
        if early_quit == False:
            running = False
        else:

            design.applyBackground(screen, 2)
            design.applyScore(screen, player.collected)
            pygame.display.update()

            action = func.restart_game(audio)
            if action:
                player.resetStats()
                continue

            else:
                running = False

pygame.quit()


