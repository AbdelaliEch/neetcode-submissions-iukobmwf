class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        rows = len(heights)
        cols = len(heights[0])
        
        pacific = set()
        atlantic = set()

        def dfs(r, c, pac_atl, prev_height):
            if 0 <= r < rows and 0 <= c < cols and (r, c) not in pac_atl and heights[r][c] >= prev_height:
                pac_atl.add((r, c))
                
                dfs(r + 1, c, pac_atl, heights[r][c])
                dfs(r - 1, c, pac_atl, heights[r][c])
                dfs(r, c + 1, pac_atl, heights[r][c])
                dfs(r, c - 1, pac_atl, heights[r][c])

        for j in range(cols):
            dfs(0, j, pacific, heights[0][j])
            dfs(rows - 1, j, atlantic, heights[rows - 1][j])

        for i in range(rows):
            dfs(i, 0, pacific, heights[i][0])
            dfs(i, cols - 1, atlantic, heights[i][cols - 1])


        res = []
        for i in range(rows):
            for j in range(cols):
                if (i, j) in pacific and (i, j) in atlantic:
                    res.append([i, j])
        return res


# so we need to think the opposite, instead of starting from node -> extremity , do dfs only for extremities