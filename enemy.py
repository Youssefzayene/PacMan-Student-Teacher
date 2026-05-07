import pygame
import random

from assets_loader import teacher_img
from utils import draw_circle_image
from settings import RED


class TeacherEnemy:

    def __init__(self, x, y, speed):

        self.start_x = x
        self.start_y = y

        self.rect = pygame.Rect(x, y, 30, 30)

        self.speed = speed

        self.direction = random.choice([
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ])

    def reset(self):

        self.rect.x = self.start_x
        self.rect.y = self.start_y

    def can_move(self, dx, dy, walls):

        test = self.rect.copy()

        test.x += dx * self.speed
        test.y += dy * self.speed

        return not any(test.colliderect(w) for w in walls)

    def move(self, walls, player):

        if self.can_move(*self.direction, walls):

            self.rect.x += self.direction[0] * self.speed
            self.rect.y += self.direction[1] * self.speed

        else:

            moves = [
                (1, 0),
                (-1, 0),
                (0, 1),
                (0, -1)
            ]

            possible = [
                m for m in moves
                if self.can_move(m[0], m[1], walls)
            ]

            if possible:

                self.direction = min(
                    possible,
                    key=lambda m:
                    (
                        self.rect.centerx + m[0] * self.speed
                        - player.rect.centerx
                    ) ** 2
                    +
                    (
                        self.rect.centery + m[1] * self.speed
                        - player.rect.centery
                    ) ** 2
                )

    def draw(self):

        draw_circle_image(
            teacher_img,
            self.rect.center,
            22,
            RED
        )