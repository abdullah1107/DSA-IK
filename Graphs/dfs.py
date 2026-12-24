
def dfs(graph, source):
    visited = set()
    stack = [source]

    results = []

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.add(node)
            results.append(node)

        for neg in reversed(graph[node]):
            if neg not in visited:
                stack.append(neg)
    return results
    

graph = {
    0: [1,2],
    1: [0,3,4],
    2: [0,5],
    3: [1],
    4: [1],
    5: [2]
}

print(dfs(graph, 0))