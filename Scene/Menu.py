import pygame
from pygame import Color
import os

from Scene.Scene import Scene
from Object.Button import Button


class Menu(Scene):

    def __init__(self, width, height, screen):
        super().__init__(width, height, screen)
        self.mode: bool = True
        self.bg = pygame.image.load(os.path.join("assets/sprites", "background-day.png"))

        self.change_mode_button = Button((255,60,30), self.width / 2 + 130, self.height + 200,
                                         "changer de décor", Color(255, 255, 255))
        self.play_mode_button = Button((255,60,30), self.width / 2 + 130, self.height,
                                         "Jouer", Color(255, 255, 255), Color(20, 30, 00))

    def event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.change_mode_button.text_rec.collidepoint(event.pos):
                self.bg = pygame.image.load(
                    os.path.join("assets/sprites", "background-day.png" if not self.mode else "background-night.png"))
                self.mode = not (self.mode == True)

            if self.play_mode_button.text_rec.collidepoint(event.pos):
                print("il veut jouer !!")

    def display(self):
        self.screen.blit(self.bg, (0, 0))
        self.screen.blit(self.change_mode_button.text, self.change_mode_button.text_rec)
        self.screen.blit(self.play_mode_button.text, self.play_mode_button.text_rec)


