class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj_list = {i: [] for i in range(n)}
        for n1, n2 in edges:
            adj_list[n1].append(n2)
            adj_list[n2].append(n1)
        
        count = 0
        visited = set()

        def dfs(i):
            if i in visited:
                return
            
            visited.add(i)
            for n in adj_list[i]:
                dfs(n)
            
        for j in range(n):
            if j not in visited:
                dfs(j)
                count += 1

        return count


# dfs, one visited dfs
