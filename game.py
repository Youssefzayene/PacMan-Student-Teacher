import pygame
import sys

from settings import *
from assets_loader import screen, clock, font, small_font, big_font
from utils import load_high_score, save_high_score, draw_circle_image

from player import Player
from enemy import TeacherEnemy

from assets_loader import player_img


class Game:

    def __init__(self):

        self.state = "menu"

        self.score = 0
        self.level = 1
        self.lives = 3

        self.high_score = load_high_score()

        self.player = Player(MAP_X + 45, MAP_Y + 45)

        self.walls = []
        self.components = []
        self.batteries = []
        self.enemies = []

        self.create_map()

    def create_map(self):

        layout = [
            "WWWWWWWWWWWWWWWWWWWW",
            "W........W.........W",
            "W.WWWW...W...WWWW..W",
            "W..................W",
            "W...WWWWWWWWWW...W.W",
            "W..................W",
            "W..WWWW...WWWWWW...W",
            "W..................W",
            "W...WWWWWWWWWWWW...W",
            "W........W.........W",
            "WWWWWWWWWWWWWWWWWWWW",
        ]

        self.walls.clear()
        self.components.clear()
        self.batteries.clear()
        self.enemies.clear()

        for r, row in enumerate(layout):

            for c, cell in enumerate(row):

                x = MAP_X + c * TILE
                y = MAP_Y + r * TILE

                if cell == "W":

                    self.walls.append(
                        pygame.Rect(x, y, TILE, TILE)
                    )

                elif cell == ".":

                    self.components.append(
                        pygame.Rect(x + 17, y + 17, 7, 7)
                    )

        self.batteries = [

            pygame.Rect(MAP_X + 25, MAP_Y + 65, 18, 18),

            pygame.Rect(MAP_X + 735, MAP_Y + 65, 18, 18),

            pygame.Rect(MAP_X + 25, MAP_Y + 375, 18, 18),

            pygame.Rect(MAP_X + 735, MAP_Y + 375, 18, 18),
        ]

        speed = 2 + min(self.level, 3)

        self.enemies.append(
            TeacherEnemy(
                MAP_X + 3 * TILE + 5,
                MAP_Y + 3 * TILE + 5,
                speed
            )
        )

        self.enemies.append(
            TeacherEnemy(
                MAP_X + 16 * TILE + 5,
                MAP_Y + 3 * TILE + 5,
                speed
            )
        )

        if self.level >= 2:

            self.enemies.append(
                TeacherEnemy(
                    MAP_X + 16 * TILE + 5,
                    MAP_Y + 7 * TILE + 5,
                    speed
                )
            )

    def start_game(self):

        try:
            pygame.mixer.music.play(-1)
        except:
            pass

        self.score = 0
        self.level = 1
        self.lives = 3

        self.player.reset()

        self.create_map()

        self.state = "play"

    def next_level(self):

        self.level += 1

        self.player.reset()

        self.create_map()

        self.state = "play"

    def check_high_score(self):

        if self.score > self.high_score:

            self.high_score = self.score

            save_high_score(self.high_score)

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    pygame.quit()
                    sys.exit()

                if self.state == "menu":

                    if event.key == pygame.K_RETURN:

                        self.start_game()

                elif self.state == "play":

                    if event.key == pygame.K_p:

                        self.state = "pause"

                        pygame.mixer.music.pause()

                elif self.state == "pause":

                    if event.key == pygame.K_p:

                        self.state = "play"

                        pygame.mixer.music.unpause()

                elif self.state in ["gameover", "win"]:

                    if event.key == pygame.K_RETURN:

                        self.start_game()

                elif self.state == "level_complete":

                    if event.key == pygame.K_RETURN:

                        self.next_level()

    def update(self):

        if self.state != "play":
            return

        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if keys[pygame.K_LEFT]:
            dx = -1

        elif keys[pygame.K_RIGHT]:
            dx = 1

        elif keys[pygame.K_UP]:
            dy = -1

        elif keys[pygame.K_DOWN]:
            dy = 1

        self.player.move(dx, dy, self.walls)

        for comp in self.components[:]:

            if self.player.rect.colliderect(comp):

                self.components.remove(comp)

                self.score += 10

        for battery in self.batteries[:]:

            if self.player.rect.colliderect(battery):

                self.batteries.remove(battery)

                self.score += 50

        for enemy in self.enemies:

            enemy.move(self.walls, self.player)

            if self.player.rect.colliderect(enemy.rect):

                self.lives -= 1

                self.player.reset()

                for e in self.enemies:
                    e.reset()

                pygame.time.delay(500)

                if self.lives <= 0:

                    self.check_high_score()

                    pygame.mixer.music.stop()

                    self.state = "gameover"

        if len(self.components) == 0 and len(self.batteries) == 0:

            self.check_high_score()

            if self.level >= 3:

                pygame.mixer.music.stop()

                self.state = "win"

            else:

                self.state = "level_complete"

    def center_text(self, text, y, color=WHITE, large=True):

        used_font = big_font if large else small_font

        img = used_font.render(text, True, color)

        rect = img.get_rect(center=(WIDTH // 2, y))

        screen.blit(img, rect)

    def draw_hud(self):

        screen.blit(
            font.render("Score:", True, WHITE),
            (25, 20)
        )

        screen.blit(
            font.render(str(self.score), True, YELLOW),
            (140, 20)
        )

        screen.blit(
            font.render("Level:", True, WHITE),
            (300, 20)
        )

        screen.blit(
            font.render(str(self.level), True, YELLOW),
            (410, 20)
        )

        screen.blit(
            font.render("Lives:", True, WHITE),
            (520, 20)
        )

        for i in range(self.lives):

            draw_circle_image(
                player_img,
                (650 + i * 45, 38),
                18,
                GREEN
            )

        screen.blit(
            font.render("High Score:", True, WHITE),
            (850, 20)
        )

        screen.blit(
            font.render(str(self.high_score), True, RED),
            (1040, 20)
        )

    def draw_game(self):

        self.draw_hud()

        for wall in self.walls:

            pygame.draw.rect(
                screen,
                BLUE,
                wall,
                4
            )

            pygame.draw.rect(
                screen,
                BLUE,
                wall.inflate(-8, -8),
                2
            )

        for comp in self.components:

            pygame.draw.circle(
                screen,
                YELLOW,
                comp.center,
                4
            )

        for battery in self.batteries:

            pygame.draw.rect(
                screen,
                GREEN,
                battery,
                border_radius=5
            )

        self.player.draw()

        for enemy in self.enemies:
            enemy.draw()

    def draw(self):

        screen.fill(BLACK)

        if self.state == "menu":

            self.center_text(
                "MISSION MAZE",
                210,
                YELLOW
            )

            self.center_text(
                "Collect components. Avoid the teacher!",
                300,
                CYAN,
                False
            )

            self.center_text(
                "Press ENTER to Start",
                360,
                WHITE,
                False
            )

        elif self.state == "play":

            self.draw_game()

        elif self.state == "pause":

            self.center_text(
                "PAUSE",
                300,
                ORANGE
            )

        elif self.state == "level_complete":

            self.center_text(
                "MISSION COMPLETE!",
                300,
                GREEN
            )

        elif self.state == "gameover":

            self.center_text(
                "MISSION FAILED",
                300,
                RED
            )

        elif self.state == "win":

            self.center_text(
                "MISSION SUCCESS!",
                300,
                GREEN
            )

        pygame.display.flip()

    def run(self):

        while True:

            clock.tick(FPS)

            self.handle_events()

            self.update()

            self.draw()