
# you have number of node is n = 5
# the edge connection like  [[0, 1], [0, 2], [0, 4], [2, 3]]


def create_graph(n, edges):
    
    graph = {}

    for i in range(n):
        graph[i] = []
    # it makes empty list for each each node

    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    
    return graph


# create a adjacent list using this
#print(create_graph(5, [[0, 1], [0, 2], [0, 4], [2, 3]])) 

# Output: {0: [1, 2, 4], 1: [0], 2: [0, 3], 3: [2], 4: [0]}

    




