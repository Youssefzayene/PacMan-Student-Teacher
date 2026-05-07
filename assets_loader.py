import pygame
from settings import *

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mission Maze")

clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 32, bold=True)
small_font = pygame.font.SysFont("arial", 24, bold=True)
big_font = pygame.font.SysFont("arial", 60, bold=True)


def load_image(path, size):
    try:
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.smoothscale(img, size)
    except:
        return None


player_img = load_image("assets/images/player.jpg", (42, 42))
teacher_img = load_image("assets/images/teacher.jpg", (42, 42))

try:
    pygame.mixer.music.load("assets/sounds/Pac_music.mp3")
except:
    print("Music not found")