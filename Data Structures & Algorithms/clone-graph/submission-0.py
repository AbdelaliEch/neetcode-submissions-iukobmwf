"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        original_to_copy = {}
        
        q = deque([node])
        visited = {node}

        while q:
            n = q.popleft()
            original_to_copy[n] = Node(n.val)

            for neighbor in n.neighbors:
                if neighbor not in visited:
                    q.append(neighbor)
                    visited.add(neighbor)

        for n in original_to_copy:
            for neighbor in n.neighbors:
                original_to_copy[n].neighbors.append(original_to_copy[neighbor])
        
        return original_to_copy[node]



# both bfs and dfs visit all nodes, the issue is we need a two pass        

