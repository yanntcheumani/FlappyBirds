import pygame
from pygame import Color
import os

from Scene.Scene import Scene
from Object.Button import Button
from utils import Event


class Menu(Scene):

    def __init__(self, width, height, screen):
        super().__init__(width, height, screen)
        self.mode: bool = True
        self.bg = pygame.image.load(os.path.join("assets/sprites", "background-day.png"))

        self.change_mode_button = Button((255,60,30), self.width / 2 + 130, self.height + 250,
                                         "changer de décor", Color(255, 255, 255))

        self.play_mode_button = Button((255,60,30), self.width / 2 + 130, self.height,
                                         "Jouer", Color(255, 255, 255), Color(20, 30, 00))

        self.play_IA_mode_button = Button((255,60,30), self.width / 2 + 130, self.height + 140,
                                         "Lancer Les IA", Color(255, 255, 255), Color(20, 30, 00))

        pygame.mixer.music.load(os.path.join("assets/audio", "lofi.mp3"), "mp3")
        pygame.mixer.music.set_volume(0.2)
        pygame.mixer.music.play(-1)


    def event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.change_mode_button.text_rec.collidepoint(event.pos):
                self.bg = pygame.image.load(
                    os.path.join("assets/sprites", "background-day.png" if not self.mode else "background-night.png"))
                self.mode = not (self.mode == True)

            if self.play_mode_button.text_rec.collidepoint(event.pos):
                return Event.GAME, self.bg
        return self.key_pressed()

    def display(self):
        self.screen.blit(self.bg, (0, 0))
        self.screen.blit(self.change_mode_button.text, self.change_mode_button.text_rec)
        self.screen.blit(self.play_IA_mode_button.text, self.play_IA_mode_button.text_rec)
        self.screen.blit(self.play_mode_button.text, self.play_mode_button.text_rec)


    def key_pressed(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_x]:
            return Event.EXIT_GAME, None
        return Event.CONTINUE, None