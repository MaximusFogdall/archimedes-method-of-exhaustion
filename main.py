import math
import sys
import time
import pygame

radius = 200

x = 0
y = 0

pygame.init()
pygame.font.init()

screen = pygame.display.set_mode((600, 600))
clock = pygame.time.Clock()

pygame.display.set_caption("Archimedes' Method of Exhaustion")

n = 0

gameTime = time.time()
timeOfLastShape = time.time()
screen.fill("#000000")

while True:
    gameTime = time.time()
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if (timeOfLastShape + 0.5) < gameTime and not keys[pygame.K_SPACE] and not keys[pygame.K_s]:
        n = n + 1
        timeOfLastShape = time.time()
        screen.fill("#000000")

    if keys[pygame.K_s]:
        n = n + 1
        timeOfLastShape = time.time()
        screen.fill("#000000")

    y = (radius * math.sin(math.radians(360 / (n + 3))))
    x = math.sqrt((radius * radius) - (y * y))

    value = ((math.sqrt(2 - (2 * math.cos(math.radians(360 / (n + 3)))))) * (n + 3)) / 2

    seg = (math.pi * 2 * radius) / (n + 3)
    circ = math.pi * 2 * radius
    angle = 0

    points = []

    scale = 100

    while angle < circ:
        point = ((angle * 360) / circ)

        x = math.cos(math.radians(point)) * scale
        y = math.sin(math.radians(point)) * scale
        points.append((x + 300, y + 300))

        angle += seg

    pygame.draw.lines(screen, (255, 255, 255), True, points, width=1)

    font = pygame.font.SysFont('Arial', 30)
    text_surface = font.render(str(value), True, (255, 255, 255))
    text_rect = text_surface.get_rect()
    text_rect.center = (300, 500)
    screen.blit(text_surface, text_rect)

    font = pygame.font.SysFont('Arial', 20)
    text_surface = font.render(str(n + 3) + " Sides", True, (255, 255, 255))
    text_rect = text_surface.get_rect()
    text_rect.center = (300, 540)
    screen.blit(text_surface, text_rect)


    pygame.display.update()