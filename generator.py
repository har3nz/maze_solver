import random
import sys


def generate_maze(width, height):
    rows = 2 * height + 1
    cols = 2 * width + 1
    grid = [['1' for _ in range(cols)] for _ in range(rows)]

    def cell_to_grid(cx, cy):
        return 2 * cy + 1, 2 * cx + 1

    visited = [[False] * width for _ in range(height)]

    start_x, start_y = 0, 0
    stack = [(start_x, start_y)]
    visited[start_y][start_x] = True
    gr, gc = cell_to_grid(start_x, start_y)
    grid[gr][gc] = '0'

    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

    while stack:
        cx, cy = stack[-1]
        random.shuffle(directions)
        moved = False

        for dx, dy in directions:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < width and 0 <= ny < height and not visited[ny][nx]:
                cur_r, cur_c = cell_to_grid(cx, cy)
                next_r, next_c = cell_to_grid(nx, ny)
                wall_r, wall_c = (cur_r + next_r) // 2, (cur_c + next_c) // 2

                grid[wall_r][wall_c] = '0'
                grid[next_r][next_c] = '0'

                visited[ny][nx] = True
                stack.append((nx, ny))
                moved = True
                break

        if not moved:
            stack.pop()

    return grid


def place_entrance_exit(grid):
    rows = len(grid)
    cols = len(grid[0])

    for c in range(cols):
        if grid[1][c] == '0':
            grid[0][c] = 'O'
            break

    for c in range(cols - 1, -1, -1):
        if grid[rows - 2][c] == '0':
            grid[rows - 1][c] = 'X'
            break

    return grid


def maze_to_string(grid):
    return '\n'.join(''.join(row) for row in grid)


def main():
    out_width = int(sys.argv[1]) if len(sys.argv) > 1 else 21
    out_height = int(sys.argv[2]) if len(sys.argv) > 2 else 21
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else None

    if seed is not None:
        random.seed(seed)

    width = max(1, (out_width - 1) // 2)
    height = max(1, (out_height - 1) // 2)

    grid = generate_maze(width, height)
    grid = place_entrance_exit(grid)

    maze_str = maze_to_string(grid)
    print(maze_str)

    with open('maze.txt', 'w') as f:
        f.write(maze_str)


if __name__ == '__main__':
    main()