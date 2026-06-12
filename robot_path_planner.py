import heapq

ROWS = 10
COLS = 10

grid = [
    [0,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,0,0,0,1,1,0],
    [0,0,0,1,0,0,0,1,0,0],
    [0,1,0,1,0,1,0,1,0,0],
    [0,1,0,0,0,1,0,0,0,0],
    [0,1,1,1,0,1,1,1,1,0],
    [0,0,0,0,0,0,0,0,1,0],
    [0,1,1,1,1,1,1,0,1,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,1,1,1,1,0,0]
]

start = (0, 0)
goal = (9, 9)


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_neighbors(node):
    row, col = node

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    neighbors = []

    for dr, dc in directions:
        nr = row + dr
        nc = col + dc

        if 0 <= nr < ROWS and 0 <= nc < COLS:
            if grid[nr][nc] == 0:
                neighbors.append((nr, nc))

    return neighbors


def astar(start, goal):
    open_set = []

    heapq.heappush(open_set, (0, start))

    came_from = {}

    g_score = {start: 0}

    while open_set:

        current = heapq.heappop(open_set)[1]

        if current == goal:

            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()

            return path

        for neighbor in get_neighbors(current):

            tentative_g = g_score[current] + 1

            if neighbor not in g_score or tentative_g < g_score[neighbor]:

                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                f_score = tentative_g + heuristic(neighbor, goal)

                heapq.heappush(
                    open_set,
                    (f_score, neighbor)
                )

    return None


def display_grid(path):

    visual = []

    for row in grid:
        visual.append(row.copy())

    for r, c in path:
        visual[r][c] = "*"

    sr, sc = start
    gr, gc = goal

    visual[sr][sc] = "S"
    visual[gr][gc] = "G"

    print("\nPath Planning Result\n")

    for row in visual:

        line = ""

        for cell in row:

            if cell == 1:
                line += "█ "

            elif cell == "*":
                line += "* "

            elif cell == "S":
                line += "S "

            elif cell == "G":
                line += "G "

            else:
                line += ". "

        print(line)


def main():

    print("Robot Path Planning Simulator")
    print("Algorithm: A* Search")

    path = astar(start, goal)

    if path:

        print("\nPath Found!")
        print("Path Length:", len(path))

        print("\nCoordinates:")

        for p in path:
            print(p)

        display_grid(path)

    else:
        print("No path exists")


if __name__ == "__main__":
    main()
