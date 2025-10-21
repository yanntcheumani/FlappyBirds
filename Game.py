import pygame
from pygame import Color
from pygame.time import Clock
import os

from Scene.Menu import Menu
from Scene.Scene import Scene


class Game:

    def __init__(self, width, height):
        pygame.init()
        self.width: int = width
        self.height: int = height
        self.clock: Clock = Clock()
        self.running: bool = True
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.scene: Scene = Menu(width, height, self.screen)

    def key_pressed(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_x]:
            self.running = False

    def event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            self.scene.event(event)
        self.key_pressed()

    def run(self):
        while self.running:
            self.scene.display()
            self.event()
            pygame.display.update()
            self.clock.tick(60)
        print("le jeu est entrain de se fermer")
        pygame.quit()