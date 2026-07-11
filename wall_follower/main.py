import sys
import pygame
import math
import solver as solver
import os

maze = []
tile_size = 20

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "..", "maze.txt")

with open(file_path, 'r') as file:
    content = file.read()

    for line in content.splitlines():
        maze.append(list(line))

pygame.init()
WIDTH = len(maze) * tile_size
HEIGHT = len(maze[0]) * tile_size

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze")

clock = pygame.time.Clock()
FPS = 60

running = True

#   DIRECTIONS
#       0
#   3       1
#       2

dir = 3
position = (0, 0)
finish = (0, 0)
timer_duration = 60
start_time = pygame.time.get_ticks()
moving = True

for r_index, row in enumerate(maze):
    for c_index, column in enumerate(maze[r_index]):
        if column == 'O':
            position = (c_index, r_index)
        if column == 'X':
            finish = (c_index, r_index)


def draw_player(position, direction):
    pygame.draw.rect(screen, (0, 0, 200), (position[0] * tile_size, position[1] * tile_size, tile_size, tile_size))
    center_px = (position[0] * tile_size + tile_size // 2, position[1] * tile_size + tile_size // 2)
    draw_arrow(center_px, 22, direction)


def draw_arrow(center, size, direction):
    base_points = [
        (0, -size),
        (size // 2, 0),
        (size // 4, 0),
        (size // 4, size),
        (-size // 4, size), 
        (-size // 4, 0),      
        (-size // 2, 0)      
    ]
    
    angle_rad = direction * (math.pi / 2)
    
    rotated_points = []
    cos_a = math.cos(angle_rad)
    sin_a = math.sin(angle_rad)
    
    for x, y in base_points:
        rx = x * cos_a - y * sin_a
        ry = x * sin_a + y * cos_a
        rotated_points.append((center[0] + rx, center[1] + ry))
        
    pygame.draw.polygon(screen, (180, 200, 10), rotated_points)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                moving = not moving
    
    if position == finish:
        print("ENTRANCE REACHED!!!!!!")
        moving = False

    screen.fill((40, 44, 52))
    for r_i, row in enumerate(maze):
        for c_i, column in enumerate(maze[r_i]):
            color = (0, 0, 0)
            if column == '0':
                color = (255, 255, 255)
            elif column == 'O':
                color = (0, 255, 0)
            elif column == 'X':
                color =(255, 0, 0)
            else:
                color = (0, 0, 0)
            pygame.draw.rect(screen, color, (c_i * tile_size, r_i * tile_size, tile_size, tile_size))

    current_time = pygame.time.get_ticks()
    if current_time - start_time >= timer_duration:
        if moving:
            position, dir = solver.solve_maze(maze, position, dir)
        start_time = current_time

    draw_player(position, dir)

    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()
sys.exit()
