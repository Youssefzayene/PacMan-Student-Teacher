import pygame

from assets_loader import player_img
from utils import draw_circle_image
from settings import GREEN


class Player:

    def __init__(self, x, y):

        self.start_x = x
        self.start_y = y

        self.rect = pygame.Rect(x, y, 28, 28)

        self.speed = 4

    def reset(self):

        self.rect.x = self.start_x
        self.rect.y = self.start_y

    def move(self, dx, dy, walls):

        self.rect.x += dx * self.speed

        for wall in walls:
            if self.rect.colliderect(wall):
                self.rect.x -= dx * self.speed

        self.rect.y += dy * self.speed

        for wall in walls:
            if self.rect.colliderect(wall):
                self.rect.y -= dy * self.speed

    def draw(self):

        draw_circle_image(
            player_img,
            self.rect.center,
            21,
            GREEN
        )