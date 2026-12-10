class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        max_area = 0
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def bfs(i, j):

            q = deque()
            q.append((i, j))
            visited.add((i, j))

            area = 1

            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if nr in range(rows) and nc in range(cols) and grid[nr][nc] == 1 and (nr, nc) not in visited:
                        q.append((nr, nc))
                        visited.add((nr, nc))
                        area += 1
            
            return area

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i, j) not in visited:
                    max_area = max(max_area, bfs(i, j))

        return max_area





# so we need bfs, but we won't run it on each cell, only on 1 cells not visited






