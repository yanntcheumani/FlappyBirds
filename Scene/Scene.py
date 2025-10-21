import pygame
import os

class Scene:

    def __init__(self, width, height, screen):
        self.width: int = width
        self.height: int = height
        self.screen = screen

    def event(self, event):
        pass

    def display(self):
        pass

