import random
import pygame
import os
import sys

def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


screen_width = 400
screen_height = 700

pygame.mixer.init()

clock = pygame.time.Clock()

class Player:

    def __init__(self, ui):

        self.collected = 0
        self.health = 100
        self.size_x = 100
        self.size_y = 130
        self.position_x = (screen_width / 2) - (self.size_x / 2)
        self.position_y = (screen_height - self.size_y - ui.size_y)
        self.model = pygame.image.load(resource_path("Pics/PlayerModel.png"))
        self.speed = 7
        self.hitbox = pygame.Rect(self.position_x, self.position_y, self.size_x, self.size_y)

    def draw(self, screen):
        screen.blit(self.model, (self.position_x, self.position_y))


    def move(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:

            if self.position_x < -(self.size_x / 2):
                self.position_x = -(self.size_x / 2)
        
            self.position_x -= self.speed
        if keys[pygame.K_RIGHT]:

            if self.position_x > screen_width - (self.size_x / 2):
                self.position_x = screen_width - (self.size_x / 2)

            self.position_x += self.speed

        self.hitbox.x = self.position_x
    

    def collect(self, obj, audio):

        if self.hitbox.colliderect(obj.hitbox):

            if obj.is_good:
                self.collected += 1
                audio.playCollectSFX()
            else:
                self.health -= 10
                audio.playDamageSFX()
            
            obj.setAttributes()
    

    def resetStats(self):
        self.health = 100
        self.collected = 0


class GameDesign:

    def __init__(self):

        self.background_image = pygame.image.load(resource_path("Pics/GameBackground.png"))
        self.menu_image = pygame.image.load(resource_path("Pics/Menu.png"))
        self.end_screen = pygame.image.load(resource_path("Pics/EndScreen.png"))
        self.font = pygame.font.Font(None, 30)

        self.icon = pygame.image.load(resource_path("Pics/Icon.png"))


    def applyWindowDesign(self):
        pygame.display.set_icon(self.icon)
        pygame.display.set_caption("Fakerio")


    def applyBackground(self, screen, index):
        if index == 0:
            screen.blit(self.background_image, (0, 0))

        elif index == 1:
            screen.blit(self.menu_image, (0, 0))

        elif index == 2:
            screen.blit(self.end_screen, (0, 0))


    def applyScore(self, screen, score):

        score1 = self.font.render(f"Coins collected: {score}", True, (255, 255, 255))
        screen.blit(score1, (100, 400))


class FallingObjects:

    def __init__(self):

        self.options = [True, False]
        self.bulletModel = pygame.image.load(resource_path("Pics/Bullet.png"))
        self.bombModel = pygame.image.load(resource_path("Pics/Bomb.png"))
        self.coinModel = pygame.image.load(resource_path("Pics/Coin.png"))
        self.coinModelSize = [40, 50]
        self.bombModelSize = [30, 35]
        self.bulletModelSize = [30, 50]
        self.models = [self.bombModel, self.bulletModel]
        self.speeds = [3, 3.5, 4, 4.5, 5]

        self.setAttributes()


    def fall(self):

        if self.position_y > screen_height:
            self.setAttributes()

        self.position_y += self.speed

        self.hitbox.y = self.position_y
        self.hitbox.x = self.position_x


    def setAttributes(self):

        self.position_y = -100
        self.position_x = random.randint(0, 350)
        self.speed = random.choice(self.speeds)
        self.is_good = random.choice(self.options)

        if self.is_good:
            self.model = self.coinModel
            self.size_x = self.coinModelSize[0]
            self.size_y = self.coinModelSize[1]
            self.hitbox = pygame.Rect(self.position_x, self.position_y, self.size_x, self.size_y)

        else:

            self.model = random.choice(self.models)

            if self.model == self.models[0]:
                self.size_x = self.bombModelSize[0]
                self.size_y = self.bombModelSize[1]
                self.hitbox = pygame.Rect(self.position_x, self.position_y, self.size_x, self.size_y)

            elif self.model == self.models[1]:
                self.size_x = self.bulletModelSize[0]
                self.size_y = self.bulletModelSize[1]
                self.hitbox = pygame.Rect(self.position_x, self.position_y, self.size_x, self.size_y)
        
        self.hitbox.x = self.position_x
        self.hitbox.y = self.position_y


    def draw(self, screen):

        screen.blit(self.model, (self.position_x, self.position_y))


class Audio:

    def __init__(self):
        self.theme = pygame.mixer.Sound(resource_path("Sfx/gameTheme.mp3"))
        self.collectSfx = pygame.mixer.Sound(resource_path("Sfx/CollectSFX.mp3"))
        self.damageSfx = pygame.mixer.Sound(resource_path("Sfx/DamageSFX.mp3"))
        self.gameOverSfx = pygame.mixer.Sound(resource_path("Sfx/GameOverSFX.mp3"))
        self.themeChannel = None


    def playThemeSong(self):
        self.themeChannel = self.theme.play()


    def playCollectSFX(self):
        self.collectSfx.play()


    def playDamageSFX(self):
        self.damageSfx.play()


    def playGameOverSFX(self):
        self.gameOverSfx.play()


    def checkThemeSong(self):
        return self.themeChannel is not None and self.themeChannel.get_busy()


class UI:

    def __init__(self):
        self.size_x = 400
        self.size_y = 70
        self.position_x = 0
        self.position_y = 630
        self.background = pygame.Rect(self.position_x, self.position_y, self.size_x, self.size_y)
        self.font = pygame.font.Font(None, 20)


    def apply(self, screen, player):
        score = self.font.render(f"Collected: {player.collected}", True, (255, 255, 255))
        health = self.font.render(f"HP: {player.health}", True, (255, 255, 255))
        pygame.draw.rect(screen, (33, 39, 45), self.background)
        screen.blit(score, (5, 670))
        screen.blit(health, (5, 650))
        
        
class GameFunctions:

    def __init__(self):
        self.playButton = pygame.Rect(100, 280, 200, 50)
        self.quitButton = pygame.Rect(100, 340, 200, 50)
    
        self.restartButton = pygame.Rect(75, 577, 250, 50)
        self.quitGameButton = pygame.Rect(75, 635, 250, 50)


    def start_game(self):
        current_cursor = "arrow"
        while True:
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    return False

                if event.type == pygame.MOUSEBUTTONDOWN:

                    mPosition = pygame.mouse.get_pos()

                    if self.playButton.collidepoint(mPosition):
                        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                        return True
                    
                    if self.quitButton.collidepoint(mPosition):
                        return False

            mouse_position = pygame.mouse.get_pos()

            hovering = self.playButton.collidepoint(mouse_position) or self.quitButton.collidepoint(mouse_position)
            if hovering and current_cursor != "hand":
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                current_cursor = "hand"

            elif not hovering and current_cursor != "arrow":
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                current_cursor = "arrow"
            
            pygame.display.update()


    def restart_game(self, audio):

        audio.playGameOverSFX()

        start = False
        current_cursor = "arrow"
        while start != True:
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    return False
                
                mPosition = pygame.mouse.get_pos()

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if self.restartButton.collidepoint(mPosition):
                        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                        return True

                    if self.quitGameButton.collidepoint(mPosition):
                        return False
            
            mouse_position = pygame.mouse.get_pos()

            hovering = self.restartButton.collidepoint(mouse_position) or self.quitGameButton.collidepoint(mouse_position)
            if hovering and current_cursor != "hand":
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                current_cursor = "hand"

            elif not hovering and current_cursor != "arrow":
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                current_cursor = "arrow"
            
            pygame.display.update()
    

    def game_loop(self, screen, design, player, objects, ui, audio):

        running = True
        while running:

            if audio.checkThemeSong() == False:
                audio.playThemeSong()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False

            design.applyBackground(screen, 0)

            for object in objects:
                object.draw(screen)
                object.fall()
                player.collect(object, audio)

            ui.apply(screen, player)

            player.draw(screen)
            player.move()

            if player.health <= 0:
                audio.theme.stop()
                break

            pygame.display.update()
            clock.tick(60)
        

