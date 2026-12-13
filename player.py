import pygame
import math
from assets import load_image
pygame.init()

WIDTH, HEIGHT = 900, 650
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Слабый Айзек")

# ---------- игрок ----------
class Player:
    def __init__(self):
        self.x, self.y = WIDTH // 2, HEIGHT // 2
        self.speed = 3.5
        self.hp = self.max_hp = 3          # 6 сердец — много для начала
        self.cooldown = 0
        self.face_x = 1
        self.face_y = 0   # куда смотрит

        self.image = load_image("sprite/chars/tile003.png", (75, 75))
        self.rect = self.image.get_rect(center=(int(self.x), int(self.y)))



    def update(self, keys, tears):
        if self.cooldown > 0:
            self.cooldown -= 1
        dx = dy = 0
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:  dx -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]: dx += 1
        if keys[pygame.K_w] or keys[pygame.K_UP]:    dy -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:  dy += 1
        if dx or dy:
            dist = math.hypot(dx, dy)
            self.x += dx / dist * self.speed
            self.y += dy / dist * self.speed
            self.face_x, self.face_y = dx / dist, dy / dist
        # выстрел — пробел
        if keys[pygame.K_SPACE] and self.cooldown == 0:
            tears.append(Tear(self.x, self.y, self.face_x, self.face_y))
            self.cooldown = 12

    def draw(self):
        self.rect.center = (int(self.x), int(self.y))

        # Спрайт по умолчанию смотрит ВЛЕВО —
        # отражаем, когда смотрим ВПРАВО
        img = self.image
        if self.face_x > 0:
            img = pygame.transform.flip(img, True, False)

        screen.blit(img, self.rect)

# ---------- слеза ----------
class Tear:
    def __init__(self, x, y, dx, dy):
        self.x, self.y = x, y
        self.vx, self.vy = dx * 6, dy * 6
        self.damage = 10
        self.hit = False

    def update(self, enemies):
        if self.hit:
            return
        self.x += self.vx
        self.y += self.vy
        if not (20 <= self.x <= WIDTH-20 and 20 <= self.y <= HEIGHT-120):
            self.hit = True
            return
        for e in enemies:
            if e.alive and math.hypot(self.x - e.x, self.y - e.y) < 18:
                self.hit = True
                e.hp -= self.damage
                if e.hp <= 0:
                    e.alive = False
                return

    def draw(self):
        if not self.hit:
            pygame.draw.circle(screen, (180, 220, 255), (int(self.x), int(self.y)), 5)
