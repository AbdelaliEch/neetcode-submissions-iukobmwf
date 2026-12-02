class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        output = []

        def get_new_occupied_positions(current_occupied_positions, new_queen_position):
            i, j = new_queen_position

            for k in range(n):
                current_occupied_positions.add((i, k))
                current_occupied_positions.add((k, j))

                if i - k >= 0 and j - k >= 0:
                    current_occupied_positions.add((i - k, j - k))
                if i - k >= 0 and j + k < n:
                    current_occupied_positions.add((i - k, j + k))
                if i + k < n and j - k >= 0:
                    current_occupied_positions.add((i + k, j - k))
                if i + k < n and j + k < n:
                    current_occupied_positions.add((i + k, j + k))
            
            return current_occupied_positions


        def dfs(row_index, current_queens_positions, current_occupied_positions):
            if row_index == n - 1:
                # print(current_queens_positions)
                # positions = sorted(current_queens_positions, key= lambda x: x[0])
                board = []
                for row, column in current_queens_positions:
                    board.append("." * column + "Q" + "." * (n - column - 1))
                output.append(board)
                return

            for j in range(n):
                if (row_index + 1, j) in current_occupied_positions:
                    continue

                current_queens_positions.append((row_index + 1, j))
                dfs(row_index + 1, current_queens_positions, get_new_occupied_positions(current_occupied_positions.copy(), (row_index + 1, j)))
                current_queens_positions.pop()
            


        current_occupied_positions, current_queens_positions = set(), []
        for i in range(n):
            current_queens_positions.append((0, i))
            dfs(0, current_queens_positions, get_new_occupied_positions(current_occupied_positions.copy(), (0, i)))
            current_queens_positions.pop()
        return output

