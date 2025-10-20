import pygame
from pygame import Color
from pygame.time import Clock
import os

from Object.Button import Button


class Game:

    def __init__(self, width, height):
        pygame.init()
        self.bg = pygame.image.load(os.path.join("assets/sprites", "background-day.png"))
        self.width: int = width
        self.height: int = height
        self.clock: Clock = Clock()
        self.running: bool = True
        self.pause: bool  = False
        self.mode: bool = True
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.change_mode_button = Button((255,60,30), self.width / 2 + 130, self.height + 200,
                                         "changer de décor", Color(255, 255, 255))

    def key_pressed(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_x]:
            self.running = False

    def event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.change_mode_button.text_rec.collidepoint(event.pos):
                    self.bg = pygame.image.load(os.path.join("assets/sprites", "background-day.png" if not self.mode else "background-night.png"))
                    self.mode = not (self.mode == True)

        self.key_pressed()

    def run(self):

        while self.running:
            self.screen.blit(self.bg, (0,0))
            self.screen.blit(self.change_mode_button.text, self.change_mode_button.text_rec)
            self.event()
            pygame.display.update()
            self.clock.tick(60)
        print("le jeu est entrain de se fermer")
        pygame.quit()