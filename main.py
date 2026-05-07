import pygame

pygame.init()
pygame.font.init()
pygame.mixer.init()

from game import Game

if __name__ == "__main__":
    Game().run()