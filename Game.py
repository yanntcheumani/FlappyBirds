import pygame
from pygame.time import Clock

from Scene.Menu import Menu
from Scene.Scene import Scene
from utils import Event
from Scene.Game import Game as Flappy

class Game:

    def __init__(self, width, height):
        pygame.init()
        self.width: int = width
        self.height: int = height
        self.clock: Clock = Clock()
        self.running: bool = True
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.scene: Scene = Menu(width, height, self.screen)



    def event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            _event, bg = self.scene.event(event)

            if _event == Event.CONTINUE:
                return

            if _event == Event.EXIT_GAME:
                self.running = False

            if _event == Event.GAME:
                self.scene = Flappy(self.width, self.height, self.screen, self.scene.bg)

    def run(self):
        while self.running:
            self.scene.display()
            self.event()
            pygame.display.update()
            self.clock.tick(60)
        print("le jeu est entrain de se fermer")
        pygame.quit()