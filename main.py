import pygame
import math
from player import Player
from enemy import spawn_room, drop_hearts
pygame.init()

WIDTH, HEIGHT = 900, 650
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Слабый Айзек")


# ---------- игровой цикл ----------
clock = pygame.time.Clock()
player = Player()
floor = 1
enemies = spawn_room(floor)
tears = []
hearts = []
font = pygame.font.SysFont(None, 26)
message = ""
msg_timer = 0

running = True
while running:
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    player.update(keys, tears)

    for e in enemies:
        e.update(player)
    for t in tears:
        t.update(enemies)
    tears = [t for t in tears if not t.hit]

    # урон по игроку — касание
    for e in enemies:
        if e.alive and math.hypot(player.x - e.x, player.y - e.y) < 30:
            player.hp -= e.damage / FPS

    # подбор сердец
    for h in hearts[:]:
        if math.hypot(player.x - h[0], player.y - h[1]) < 30:
            player.hp = min(player.max_hp, player.hp + 1)
            hearts.remove(h)

    # зачистка комнаты
    if all(not e.alive for e in enemies):
        if not hearts:                      # роняем сердца один раз
            hearts = drop_hearts(enemies)
        msg_timer += 1 / FPS
        if msg_timer > 1.5 and msg_timer < 1.7:
            message = "Комната очищена! Дверь открыта"
        if msg_timer > 3:
            floor += 1
            enemies = spawn_room(floor)
            hearts = []
            msg_timer = 0
            message = f"Этаж {floor}"

    # смерть
    if player.hp <= 0:
        message = "Поражение — R заново"
        # ждём R
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                player = Player()
                floor = 1
                enemies = spawn_room(floor)
                tears = []
                hearts = []
                message = ""
                msg_timer = 0

    # ---------- отрисовка ----------
    screen.fill((30, 30, 35))
    # пол комнаты
    pygame.draw.rect(screen, (55, 50, 45), (20, 20, WIDTH-40, HEIGHT-140))
    # дверь (когда комната очищена)
    if all(not e.alive for e in enemies):
        pygame.draw.rect(screen, (150, 120, 80), (WIDTH//2-30, 10, 60, 40))
        screen.blit(font.render("↓", True, (240, 240, 240)), (WIDTH//2-8, 16))

    for e in enemies:
        e.draw()
    for t in tears:
        t.draw()
    for h in hearts:
        pygame.draw.circle(screen, (220, 60, 60), (int(h[0]), int(h[1])), 8)
        pygame.draw.circle(screen, (255, 200, 200), (int(h[0])-3, int(h[1])-2), 3)
    player.draw()

    # интерфейс — сердца
    for i in range(player.max_hp):
        x = 10 + i * 26
        full = i < player.hp
        pygame.draw.rect(screen, (220, 60, 60) if full else (90, 40, 40), (x, 10, 22, 22))
        pygame.draw.rect(screen, (40, 40, 40), (x, 10, 22, 22), 1)

    screen.blit(font.render(f"Этаж {floor}", True, (230, 230, 230)), (10, 38))
    if message:
        screen.blit(font.render(message, True, (255, 230, 140)), (WIDTH//2-120, HEIGHT-90))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()