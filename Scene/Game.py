import pygame
import os

from Scene.Scene import Scene
from utils import Event


class Game(Scene):
    def __init__(self, width, height, screen, background):
        super().__init__(width, height, screen)
        self.mode: bool = True
        self.bg = background
        self.floor_img = pygame.image.load(os.path.join("assets/sprites", "base.png")).convert_alpha()
        self.floor_img_width = self.floor_img.get_width()
        self.floor_img_height = self.floor_img.get_height()
        self.floor_img_y = self.height - self.floor_img_height

        # Position initiale de deux sols (pour le défilement infini)
        self.floor_img_x1 = 0
        self.floor_img_x2 = self.floor_img_width

        # Vitesse du sol (à ajuster selon la vitesse du jeu)
        self.speed_floor = 0.5

        self.ready = False
        self.prepared = pygame.image.load(os.path.join("assets/sprites", "message.png")).convert_alpha()

        self.pipe_list = pygame.sprite.Group()
        # pygame.mixer.music.load(os.path.join("assets/audio", "lofi.mp3"), "mp3")
        # pygame.mixer.music.set_volume(0.2)
        # pygame.mixer.music.play(-1)

    def event(self, event):
        return self.key_pressed()

    def display_floor(self):
        # --- Défilement du sol ---
        self.floor_img_x1 -= self.speed_floor
        self.floor_img_x2 -= self.speed_floor

        # Si un sol sort complètement de l'écran, on le replace à droite
        if self.floor_img_x1 <= -self.floor_img_width:
            self.floor_img_x1 = self.floor_img_x2 + self.floor_img_width
        if self.floor_img_x2 <= -self.floor_img_width:
            self.floor_img_x2 = self.floor_img_x1 + self.floor_img_width

        # --- Dessin à l'écran ---
        self.screen.blit(self.floor_img, (self.floor_img_x1, self.floor_img_y))
        self.screen.blit(self.floor_img, (self.floor_img_x2, self.floor_img_y))

    def display_intro(self):
        if not self.ready:
            self.screen.blit(self.prepared, ((self.width - self.prepared.get_width()) / 2 , (self.height - self.prepared.get_height()) / 2))

    def display(self):
        self.screen.blit(self.bg, (0, 0))
        if not self.ready:
            self.display_intro()
            return
        self.display_floor()

    def key_pressed(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_x]:
            return Event.EXIT_GAME, None
        return Event.CONTINUE, None
