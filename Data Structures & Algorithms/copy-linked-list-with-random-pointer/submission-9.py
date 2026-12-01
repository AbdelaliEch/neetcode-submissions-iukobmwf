"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        
        original_to_copy = dict()
        c = head
        while c:
            original_to_copy[c] = Node(c.val)
            c = c.next

        c = head
        while c:
            original_to_copy[c].next = original_to_copy[c.next] if c.next else None
            original_to_copy[c].random = original_to_copy[c.random] if c.random else None
            c = c.next

        return original_to_copy[head]

