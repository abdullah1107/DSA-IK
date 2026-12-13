from collections import deque

# q = deque()

# q.append(10)
# q.append(20)
# q.append(30)

# q.appendleft(5)

# print(q)

# print(q.popleft())

# print(q.pop())

#[2, 5, 4, 0, 1, 3, 6]

def level_order_traversal(root):
    
    if root is None:
        return []
    
    q = deque()
    q.append(root)
    results = []
    
    while q:
        level = []
        
        for i in range(len(q)):
            node = q.popleft()
            level.append(node)
            
            if node.left is not None:
                q.append(node.left)
            if node.right is not None:
                q.append(node.right)
        results.append(level)
    
    return results

print(level_order_traversal([2, 5, 4, 0, 1, 3, 6]))