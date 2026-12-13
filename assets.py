import pygame

def load_image(path: str, size: tuple):
    image = pygame.image.load(path).convert_alpha()
    image = pygame.transform.scale(image, size)

    return image