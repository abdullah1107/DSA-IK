
# Input: [7, 5, 9]

class BinaryTreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def bst(root):
    
    if root is None:
        return BinaryTreeNode(root.value)
    
    current = root

    while current is not None:

        if root < current:
            if current.left is None:
                current.left = BinaryTreeNode(root.value)
                break
            current = current.left

        elif root > current:
            if current.right is None:
                current.right = BinaryTreeNode(root.value)
                break
            current = current.right

        else:
            break

    return current
    



    

def build_a_bst(values):
    for i in range(len(values)):
        return bst(values[i])

print(build_a_bst([7,5,9]))
    