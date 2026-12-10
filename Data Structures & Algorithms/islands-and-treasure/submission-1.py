class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid:
            return None
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        rows = len(grid)
        cols = len(grid[0])

        q = deque()
        visited = set()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    visited.add((i, j))
                    q.append((i, j))

        distance = 0
        while q:
            for k in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = distance

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] != -1:
                        q.append((nr, nc))
                        visited.add((nr, nc))

            distance += 1




