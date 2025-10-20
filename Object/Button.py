import pygame
from pygame import Color
import os


class Button(pygame.sprite.Sprite):

    # Constructor. Pass in the color of the block,
    # and its x and y position
    def __init__(self, color, width, height, text: str, text_color: Color, background: Color = (0, 0, 0)):
       # Call the parent class (Sprite) constructor
        pygame.sprite.Sprite.__init__(self)

        self.background = background
        self.text_color = text_color

       # This could also be an image loaded from the disk.
        self.image = pygame.Surface([width, height])
        self.image.fill(color)

       # Fetch the rectangle object that has the dimensions of the image
       # Update the position of this object by setting the values of rect.x and rect.y
        self.image_rect = self.image.get_rect()

        self.font = pygame.font.Font(os.path.join("assets/sweet_melon", "Sweet_Melon.otf"), 32)

        self.text = self.font.render(text, False, self.text_color, self.background)
        self.text_rec = self.text.get_rect()
        self.text_rec.center = (self.image_rect.width // 2, self.image_rect.height // 2)