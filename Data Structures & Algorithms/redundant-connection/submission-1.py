class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj_list = {i: [] for i in range(1, len(edges) + 1)}
        for n1, n2 in edges:
            adj_list[n1].append(n2)
            adj_list[n2].append(n1)

        current_path, path_lst = set(), []
        def dfs(i, prev):
            if i in current_path:
                return i
            
            current_path.add(i)
            path_lst.append(i)

            for node in adj_list[i]:
                if node == prev:
                    continue
                res = dfs(node, i)
                if res is not None:
                    return res 

            current_path.remove(i)
            path_lst.pop()
            return None
            
        cycle_start = dfs(1, -1)
        cycle_path = set(path_lst[path_lst.index(cycle_start):])
        print(cycle_path)

        for i in range(len(edges) - 1, -1, -1):
            u, v = edges[i]
            if u in cycle_path and v in cycle_path:
                return [u, v]


 