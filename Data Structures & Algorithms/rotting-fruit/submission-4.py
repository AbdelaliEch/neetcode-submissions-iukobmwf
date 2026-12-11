class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        directions =[(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        rows = len(grid)
        cols = len(grid[0])

        visited = set()
        q = deque()

        fresh_count = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    fresh_count += 1 
                if grid[i][j] == 2:
                    q.append((i, j))
                    visited.add((i, j))

        minutes = 0
        while q and fresh_count > 0:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] == 1:

                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        visited.add((nr, nc))
                        fresh_count -= 1

            minutes += 1

        return minutes if fresh_count == 0 else -1




# multi source bfs from 