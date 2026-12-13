def delete_bst(root, value):
    
    current = root
    parent = None


    # Find the target node
    while current is not None:

        if current.value == value:
            break

        parent = current

        if value < current.value:
            current = current.left
        else:
            current = current.right

    # Node not found
    if current is None:
        return root

    # CASE 1: No children
    if current.left is None and current.right is None:

        if parent is None:
            return None

        if parent.left is current:
            parent.left = None
        else:
            parent.right = None

    # CASE 2: One child
    elif current.left is None or current.right is None:

        if current.left is not None:
            child = current.left
        else:
            child = current.right

        if parent is None:
            return child

        if parent.left is current:
            parent.left = child
        else:
            parent.right = child

    # CASE 3: Two children

    else:

        successor_parent = current
        successor = current.right

        while successor.left is not None:
            successor_parent = successor
            successor = successor.left

        current.value = successor.value

        if successor_parent.left is successor:
            successor_parent.left = successor.right
        else:
            successor_parent.right = successor.right
    
    return root


    