import heapq
import random
import time

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar_path(grid, start, goal):
    n = len(grid)
    pq = [(0, start)]
    g_cost = {start: 0}
    parent = {start: None}

    while pq:
        _, current = heapq.heappop(pq)

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]

        x, y = current

        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x+dx, y+dy

            if 0 <= nx < n and 0 <= ny < n and grid[nx][ny] == 0:
                new_cost = g_cost[current] + 1
                neighbor = (nx, ny)

                if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                    g_cost[neighbor] = new_cost
                    parent[neighbor] = current
                    f = new_cost + heuristic(neighbor, goal)
                    heapq.heappush(pq, (f, neighbor))

    return None

def generate_grid(n, density):
    grid = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if random.random() < density:
                grid[i][j] = 1
    return grid

n = 50
grid = generate_grid(n, 0.2)

start = (0,0)
goal = (n-1,n-1)

grid[0][0] = 0
grid[n-1][n-1] = 0

current = start
steps = 0
replans = 0

start_time = time.time()

while current != goal:
    path = astar_path(grid, current, goal)

    if path is None:
        print("No path possible ")
        break

    if len(path) < 2:
        break

    next_step = path[1]

    if random.random() < 0.2:
        ox, oy = random.randint(0, n-1), random.randint(0, n-1)
        if (ox, oy) != goal:
            grid[ox][oy] = 1
            replans += 1

    if grid[next_step[0]][next_step[1]] == 1:
        continue

    current = next_step
    steps += 1

end_time = time.time()

print(" DYNAMIC OUTPUT ")
print("Steps:", steps)
print("Replans:", replans)
print("Time:", end_time - start_time)