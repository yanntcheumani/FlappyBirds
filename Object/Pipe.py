import pygame.sprite


class Pipe(pygame.sprite.Sprite):
    img_dict = {
        "red": [],
        "blue": [],
        "yellow": []
    }
    def __init__(self, x, y, img):
        pygame.sprite.Sprite.__init__(self)

