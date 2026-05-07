import pygame
import os

from settings import *
from assets_loader import screen


def load_high_score():
    if not os.path.exists(HIGH_SCORE_FILE):
        return 0

    try:
        return int(open(HIGH_SCORE_FILE).read())
    except:
        return 0


def save_high_score(score):
    with open(HIGH_SCORE_FILE, "w") as f:
        f.write(str(score))


def draw_circle_image(img, center, radius, border_color):

    if img:
        rect = img.get_rect(center=center)

        mask = pygame.Surface(img.get_size(), pygame.SRCALPHA)

        pygame.draw.circle(
            mask,
            (255, 255, 255, 255),
            (img.get_width() // 2, img.get_height() // 2),
            radius
        )

        result = img.copy()

        result.blit(mask, (0, 0),
                    special_flags=pygame.BLEND_RGBA_MULT)

        screen.blit(result, rect)

        pygame.draw.circle(
            screen,
            border_color,
            center,
            radius,
            3
        )

    else:
        pygame.draw.circle(screen, border_color, center, radius)