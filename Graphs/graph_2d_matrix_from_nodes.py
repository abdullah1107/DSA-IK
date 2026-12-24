# you have number of node is n = 5
# the edge connection like  [[0, 1], [0, 2], [0, 4], [2, 3]]

def create_graph_2d_matrix(n, edges):
    graph = [[0]*n for _ in range(n)]

    for u, v in edges:
        graph[u][v] = 1
        graph[v][u] = 1
    
    return graph


results_graph = create_graph_2d_matrix(5, [[0, 1], [0, 2], [0, 4], [2, 3]])

for g in results_graph:
    print(g)
