import heapq


def astar_path(graph, start, goal, heuristic):
    priority_queue = []
    heapq.heappush(priority_queue, (0, start, [start], 0))

    visited = set()

    while priority_queue:
        f_cost, node, path, g_cost = heapq.heappop(priority_queue)

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor, cost in graph[node]:
                new_g_cost = g_cost + cost
                h_cost = heuristic[neighbor]
                new_f_cost = new_g_cost + h_cost
                new_path = path + [neighbor]

                heapq.heappush(
                    priority_queue, (new_f_cost, neighbor, new_path, new_g_cost)
                )
    return None


graph = {
    "A": [("B", 1), ("C", 4)],
    "B": [("D", 2), ("E", 5)],
    "C": [("F", 3)],
    "D": [("F", 1)],
    "E": [("F", 1)],
    "F": [],
}

heuristic = {"A": 4, "B": 3, "C": 2, "D": 1, "E": 1, "F": 0}

print(astar_path(graph, "A", "F", heuristic))
