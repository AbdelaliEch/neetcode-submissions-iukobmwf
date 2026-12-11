class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not edges:
            return n == 1

        adj_list = {i: [] for i in range(n)}
        for node, edge in edges:
            adj_list[edge].append(node)
            adj_list[node].append(edge)
        
        visited = set()
        def dfs(i, prev):
            if i in visited:
                return False
            if adj_list[i] == []:
                return True
    
            visited.add(i)
            for node in adj_list[i]:
                if node == prev:
                    continue
                if not dfs(node, i):
                    return False

            return True

        return dfs(0, -1) and len(visited) == n


# difference between a graph and a tree
# a tree is a graph that is not disconnected and doesn't have cycles 

