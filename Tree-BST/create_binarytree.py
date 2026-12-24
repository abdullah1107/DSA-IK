class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def build_tree(arr):
    if not arr:
        return None

    nodes = [TreeNode(x) if x is not None else None for x in arr]

    i = 1

    for node in nodes:
        if node is not None:
            if i < len(nodes):
                node.left = nodes[i]
                i += 1

            if i < len(nodes):
                node.right = nodes[i]
                i += 1

    return nodes[0]


arr = [3, 9, 20, None, None, 15, 7]
#root = build_tree(arr)

#print(root.left.val)