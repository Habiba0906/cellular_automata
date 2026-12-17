import pygame
import numpy as np
import sys

pygame.init()

WIDTH, HEIGHT = 600, 600
CELL_SIZE = 30
BG_COLOR = (0, 0, 0)
GRID_COLOR = (255, 255, 255)
ALIVE_COLOR = (255, 255, 255)
ROWS, COLS = WIDTH // CELL_SIZE, HEIGHT // CELL_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cellular Automata")


grid = np.zeros((ROWS, COLS))
paused = True

def count_n():
    for a in [-1, 0, 1]:
        total = 0
        for b in [-1, 0, 1]:
            if a == 0 and b == 0:
                continue
            r = row + a
            c = col + b

            if 0 <= r < ROWS and 0 <= c < COLS:
                total += grid[r][c]
    return total


def update_grid():
    pass


def draw_cells():
    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col] == 1:
                x = col * CELL_SIZE
                y = row * CELL_SIZE
                pygame.draw.rect(screen, ALIVE_COLOR, (x, y, CELL_SIZE, CELL_SIZE))


def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            col = mouse_x // CELL_SIZE
            row = mouse_y // CELL_SIZE

            grid[row][col] = 1 - grid[row][col]

    screen.fill(BG_COLOR)
    draw_grid()
    draw_cells()
    pygame.display.flip()

pygame.quit()