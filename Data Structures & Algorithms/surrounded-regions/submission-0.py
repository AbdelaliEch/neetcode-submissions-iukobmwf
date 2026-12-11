class Solution:
    def solve(self, board: List[List[str]]) -> None:

        rows, cols = len(board), len(board[0])

        def uncapture_dfs(i, j):
            if 0 <= i < rows and 0 <= j < cols and board[i][j] == "O":
                board[i][j] = "T"
                uncapture_dfs(i + 1, j)
                uncapture_dfs(i - 1, j)
                uncapture_dfs(i, j + 1)
                uncapture_dfs(i, j - 1)



        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O" and (i in (0, rows - 1) or j in (0, cols - 1)):
                    uncapture_dfs(i, j)

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O":
                    board[i][j] = "X"

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "T":
                    board[i][j] = "O"
                
                



# each cell in the board is captured EXCEPT the cells that are connected to the border
# and the ones connected with those cells