class Node:
    
    def __init__(self, value):
        self.value = value
        self.next = None
    
    def has_cycle(head):
        slow = head
        fast = head
        
        while fast and fast.next:
            
            slow = slow.next
            fast = fast.next.next
            
            if slow == fast:
                return True

        return False




# Create a linked list: 1 → 2 → 3 → 4
first = Node(1)
second = Node(2)
third = Node(3)
fourth = Node(4)

first.next = second
second.next = third
third.next = fourth

# Make a cycle: 4 points back to 2
fourth.next = second

print(Node.has_cycle(first))