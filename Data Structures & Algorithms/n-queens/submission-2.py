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
                board = []
                positions = sorted(current_queens_positions, key= lambda x: x[0])
                for row, column in positions:
                    board.append("." * column + "Q" + "." * (n - column - 1))
                output.append(board)

                # output.append(current_queens_positions.copy())
                return

            for j in range(n):
                if (row_index + 1, j) in current_occupied_positions:
                    continue

                current_queens_positions.add((row_index + 1, j))
                dfs(row_index + 1, current_queens_positions, get_new_occupied_positions(current_occupied_positions.copy(), (row_index + 1, j)))
                current_queens_positions.remove((row_index + 1, j))
            


        current_occupied_positions, current_queens_positions = set(), set()
        for i in range(n):
            current_queens_positions.add((0, i))
            dfs(0, current_queens_positions, get_new_occupied_positions(current_occupied_positions.copy(), (0, i)))
            current_queens_positions.remove((0, i))
        print(output)
        return output



# base case is: starting from each cell in the first row
# and then the choices will be taken from second row valid neighbors

# so we will move row by row?