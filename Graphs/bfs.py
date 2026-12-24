
from collections import deque

def bfs(graph, source):
    visited = set()
    q = deque()

    q.append(source)

    visited.add(source)

    results = []


    while q:
        node = q.popleft()
        results.append(node)

        for neighbhour in graph[node]:
            if neighbhour not in visited:
                visited.add(neighbhour)
                q.append(neighbhour)

    return results



graph = {
    0: [1,2],
    1: [0,3,4],
    2: [0,5],
    3: [1],
    4: [1],
    5: [2]
}

print(bfs(graph, 0))