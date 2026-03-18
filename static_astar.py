import heapq
import random
import time

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar(grid, start, goal):
    n = len(grid)
    pq = [(0, start)]
    g_cost = {start: 0}

    while pq:
        _, current = heapq.heappop(pq)

        if current == goal:
            return g_cost[current]

        x, y = current

        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x+dx, y+dy

            if 0 <= nx < n and 0 <= ny < n and grid[nx][ny] == 0:
                new_cost = g_cost[current] + 1
                neighbor = (nx, ny)

                if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                    g_cost[neighbor] = new_cost
                    f = new_cost + heuristic(neighbor, goal)
                    heapq.heappush(pq, (f, neighbor))

    return -1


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

start_time = time.time()
result = astar(grid, start, goal)
end_time = time.time()

print(" STATIC A* OUTPUT ")
if result == -1:
    print("No path found")
else:
    print("Path length:", result)
    print("Time:", end_time - start_time)