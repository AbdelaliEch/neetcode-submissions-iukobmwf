class Solution:
    def isPacificExtremity(self, i, j, rows, cols):
        if i == 0 or j == 0:
            return True
        return False

    def isAtlanticExtremity(self, i, j, rows, cols):
        if i == rows - 1 or j == cols - 1:
            return True
        return False

    def isBothExtremities(self, i, j, rows, cols):
        if (i, j) == (0, cols - 1) or (i, j) == (rows - 1, 0):
            return True
        return False



    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        output = []
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        rows = len(heights)
        cols = len(heights[0])

        def dfs(i, j):
            stack = [(i, j)]
            visited = {(i, j)}
            pacific_extrem_count = 0 if not self.isPacificExtremity(i, j, rows, cols) else 1
            atlantic_extrem_count = 0 if not self.isAtlanticExtremity(i, j, rows, cols) else 1

            while stack:
                r, c = stack.pop()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and heights[nr][nc] <= heights[r][c]:
                        if self.isPacificExtremity(nr, nc, rows, cols):
                            print("for", (i, j), "found a pacific extremity", (nr, nc))
                            pacific_extrem_count += 1
                        if not atlantic_extrem_count and self.isAtlanticExtremity(nr, nc, rows, cols):
                            print("for", (i, j), "found an atlantic extremity", (nr, nc))
                            atlantic_extrem_count += 1

                        stack.append((nr, nc))
                        visited.add((nr, nc))
                
            return pacific_extrem_count > 0 and atlantic_extrem_count > 0

        for i in range(rows):
            for j in range(cols):
                if self.isBothExtremities(i, j, rows, cols):
                    output.append([i, j])
                elif dfs(i, j):
                    output.append([i, j])

        return output

# go to each node and run dfs from it, if there is a node that is bigger strictly, then no
# what about extremities

# if extremity of both then yes
# should i maybe see only the top and bottom neighbors

# lets change the logic, we need to check if we reached an extremity where result is true; else false