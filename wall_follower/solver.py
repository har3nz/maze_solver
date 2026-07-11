
def move(dir, position):
    position = list(position)
    match dir:
        case 0:
            position[1] -= 1
            
        case 1:
            position[0] += 1

        case 2:
            position[1] += 1
            
        case 3:
            position[0] -= 1

        case _:
            print("wrong dir : ", dir)

    return tuple(position)


def solve_maze(maze, position, dir):
    future_position = move(dir, position)

    left = move((dir - 1) % 4, position)
    right = move((dir + 1) % 4, position)

    if maze[right[1]][right[0]] in ('0', 'X'):
        print("moved right left is empty")
        dir = (dir + 1) % 4
        right = move(dir, position)
        position = right

    elif maze[future_position[1]][future_position[0]] == '1':
        moved = False
        
        if maze[left[1]][left[0]] == '1' and maze[right[1]][right[0]] in ('0', 'X'):
            print("moved right left is wall")
            dir = (dir + 1) % 4
            right = move(dir, position)
            position = right
            moved = True

        if maze[right[1]][right[0]] == '1' and maze[left[1]][left[0]] in ('0', 'X'):
            print("moved left right is wall")
            dir = (dir - 1) % 4
            left = move(dir, position)
            position = left
            moved = True

        if moved == False:
            print("moved backwards")
            dir = (dir - 2) % 4
            position = move(dir, position)
    else:
        print("moved straight")
        position = future_position


    return (position, dir)
