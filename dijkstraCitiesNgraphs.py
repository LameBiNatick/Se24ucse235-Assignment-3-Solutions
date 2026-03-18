import heapq

def dijkstra(n, adj, src):
    dist = [float('inf')] * n
    dist[src] = 0

    pq = [(0, src)]

    while pq:
        d, u = heapq.heappop(pq)

        if d > dist[u]:
            continue

        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))

    return dist

cities = ["Delhi", "Jaipur", "Mumbai", "Bangalore", "Chennai"]

adj = {
    0: [(1, 300), (2, 1400)],
    1: [(0, 300), (2, 1100)],
    2: [(0, 1400), (1, 1100), (3, 980), (4, 1330)],
    3: [(2, 980), (4, 350)],
    4: [(2, 1330), (3, 350)]
}

adj_list = [adj[i] for i in range(len(cities))]

dist = dijkstra(len(cities), adj_list, 0)

print(" DIJKSTRA OUTPUT ")
for i in range(len(cities)):
    print(f"Delhi to {cities[i]} = {dist[i]} km")