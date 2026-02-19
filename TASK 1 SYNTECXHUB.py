import heapq


# ----------------------------
# Heuristic Function
# ----------------------------
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# ----------------------------
# A* Algorithm
# ----------------------------
def astar(maze, start, goal):
    rows, cols = len(maze), len(maze[0])

    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}
    g_score = {start: 0}

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path

        x, y = current
        neighbors = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]

        for nx, ny in neighbors:
            if 0 <= nx < rows and 0 <= ny < cols:
                if maze[nx][ny] == 1:
                    continue

                tentative_g = g_score[current] + 1

                if (nx, ny) not in g_score or tentative_g < g_score[(nx, ny)]:
                    g_score[(nx, ny)] = tentative_g
                    f_score = tentative_g + heuristic((nx, ny), goal)
                    heapq.heappush(open_list, (f_score, (nx, ny)))
                    came_from[(nx, ny)] = current

    return None


# ----------------------------
# USER INPUT SECTION
# ----------------------------
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

maze = []
print("Enter maze row by row (0 = free, 1 = wall):")

for i in range(rows):
    while True:
        row = list(map(int, input().split()))
        if len(row) != cols:
            print("Please enter exactly", cols, "values.")
        else:
            maze.append(row)
            break

# Safe start input
while True:
    start_input = input("Enter start point (row col): ").split()
    if len(start_input) != 2:
        print("Enter exactly two numbers separated by space.")
        continue
    start = (int(start_input[0]), int(start_input[1]))
    if 0 <= start[0] < rows and 0 <= start[1] < cols:
        break
    else:
        print("Start point out of range.")

# Safe goal input
while True:
    goal_input = input("Enter goal point (row col): ").split()
    if len(goal_input) != 2:
        print("Enter exactly two numbers separated by space.")
        continue
    goal = (int(goal_input[0]), int(goal_input[1]))
    if 0 <= goal[0] < rows and 0 <= goal[1] < cols:
        break
    else:
        print("Goal point out of range.")

# Check walls
if maze[start[0]][start[1]] == 1 or maze[goal[0]][goal[1]] == 1:
    print("Start or Goal cannot be inside a wall!")
else:
    path = astar(maze, start, goal)

    if path:
        print("\nShortest Path:", path)

        # Visualization
        print("\nMaze with Path (*):")
        for i in range(rows):
            for j in range(cols):
                if (i, j) == start:
                    print("S", end=" ")
                elif (i, j) == goal:
                    print("G", end=" ")
                elif (i, j) in path:
                    print("*", end=" ")
                else:
                    print(maze[i][j], end=" ")
            print()
    else:
        print("Goal not reachable!")
