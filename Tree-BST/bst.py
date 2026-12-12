# Input: values = [7, 5, 9, 3, 6, 8, 10]

# Output:
#         7
#        / \
#       5   9
#      / \ / \
#     3  6 8  10

#BST (insert, found, delete)


class NewNode:
    
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None


    # def insert_bst(node, value):

        

    #     if node is None:
    #         return NewNode(value)

    #     if value < node.value:
    #         node.left = NewNode.insert_bst(node.left, value)
    #     elif value > node.value:
    #         node.right = NewNode.insert_bst(node.right, value)

    #     return node

    def insert(self, value):

        if self.value is None:
            return NewNode(value)

        if self.value > value:
            self.left = self.insert(self.left, value)
        else:
            self.right = self.insert(self.right, value)

        return self
    

    def is_found(node, value):
        
        if node is None:
            return False

        if node.value == value:
            return True

        if value < node.value:
            return NewNode.is_found(node.left, value)

        else:
            return NewNode.is_found(node.right, value)




values = [7, 5, 9, 3, 6, 8, 10]

for value in values:
    root = insert(value)

# root = None

# for value in values:
#     root = NewNode.insert_bst(root, value)



# print(NewNode.is_found(root, 6))
# print(NewNode.is_found(root, 10))
# print(NewNode.is_found(root, 15))
        
    
    

        

        

    
        