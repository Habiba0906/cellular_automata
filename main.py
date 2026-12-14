import pygame
import numpy as np
import sys

pygame.init()

WIDTH, HEIGHT = 600, 600
CELL_SIZE = 30
BG_COLOR = (0, 0, 0)
GRID_COLOR = (255, 255, 255)
ROWS, COLS = WIDTH // CELL_SIZE, HEIGHT // CELL_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cellular Automata")


def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))

grid = np.zeros((ROWS, COLS))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BG_COLOR)
    draw_grid()
    pygame.display.flip()

pygame.quit()