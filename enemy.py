import pygame
import random
import math
from settings import WIDTH, HEIGHT
from assets import load_image

screen = pygame.display.set_mode((WIDTH, HEIGHT))


class Enemy:
    def __init__(self, kind):
        self.kind = kind

        if kind == "маска":            # слабый, медленный, 15 HP
            self.hp = self.max_hp = 15
            self.speed = 1.2
            self.damage = 0.5
            self.color = (160, 90, 90)
            self.image = load_image("sprite/monsters/tile025.png", (70, 70))
        elif kind == "паук":           # средний, 30 HP
            self.hp = self.max_hp = 30
            self.speed = 1.8
            self.damage = 0.8
            self.color = (120, 120, 150)

            self.image = load_image("sprite/monsters/tile051.png", (70, 50))
        else:                          # "брюхо" — прочный, 55 HP, медленный
            self.hp = self.max_hp = 55
            self.speed = 0.9
            self.damage = 1.2
            self.color = (150, 110, 170)
            self.image = load_image("sprite/monsters/tile080.png", (60, 45))

        self.rect = self.image.get_rect()
        self.x = random.randint(60, WIDTH - 60)
        self.y = random.randint(40, 220)
        self.alive = True

    def update(self, player):
        if not self.alive:
            return
        dx = player.x - self.x
        dy = player.y - self.y
        dist = math.hypot(dx, dy)
        if dist > 0:
            self.x += dx / dist * self.speed
            self.y += dy / dist * self.speed

        # отражаем спрайт по направлению движения
        self.flip = dx < 0

    def draw(self):
        if not self.alive:
            return

        self.rect.center = (int(self.x), int(self.y))

        img = self.image
        # если враг идёт влево, а спрайт нарисован вправо — отражаем
        if getattr(self, "flip", False):
            img = pygame.transform.flip(img, True, False)

        screen.blit(img, self.rect)

        # полоска HP над врагом
        ratio = self.hp / self.max_hp
        bar_w = self.rect.width
        bar_x = self.rect.left
        bar_y = self.rect.top - 8
        pygame.draw.rect(screen, (50, 50, 50), (bar_x, bar_y, bar_w, 4))
        pygame.draw.rect(screen, (0, 200, 0), (bar_x, bar_y, bar_w * ratio, 4))


def spawn_room(floor):
    enemies = []
    n = 3 + floor
    for _ in range(n):
        kind = random.choices(
            ["маска", "паук", "брюхо"],
            weights=[0.6, 0.3, 0.1],
            k=1,
        )[0]
        enemies.append(Enemy(kind))
    return enemies


# ---------- сердечки (лечение) ----------
def drop_hearts(enemies):
    hearts = []
    for e in enemies:
        if not e.alive and random.random() < 0.35:
            hearts.append((e.x, e.y))
    return hearts