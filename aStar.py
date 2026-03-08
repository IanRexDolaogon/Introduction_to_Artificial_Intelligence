import heapq

def a_star(graph, start, goal, h):
    open_list = [(0 + h[start], 0, start, [])]
    visited = set()

    while open_list:
        (f, g, current, path) = heapq.heappop(open_list)
        
        if current in visited: continue
        path = path + [current]
        
        if current == goal: return path, g
        
        visited.add(current)
        for neighbor, cost in graph[current].items():
            if neighbor not in visited:
                new_g = g + cost
                # f(n) = g(n) + h(n)
                heapq.heappush(open_list, (new_g + h[neighbor], new_g, neighbor, path))
    return None

graph_1 = {
    'A': {'B': 1, 'C': 3},
    'B': {'D': 5},
    'C': {'D': 1},
    'D': {}
}
h_1 = {'A': 4, 'B': 2, 'C': 1, 'D': 0}
print("Example 1 Result:", a_star(graph_1, 'A', 'D', h_1))

graph_2 = {
    'S': {'A': 1, 'B': 2},
    'A': {'G': 9},
    'B': {'C': 1},
    'C': {'G': 2},
    'G': {}
}
h_2 = {'S': 5, 'A': 3, 'B': 4, 'C': 2, 'G': 0}
print("Example 2 Result:", a_star(graph_2, 'S', 'G', h_2))