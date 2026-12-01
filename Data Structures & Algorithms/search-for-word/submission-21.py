class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        self.found = False

        def get_valid_neighbors(index, i, j):
            neighbors = []
            if (i - 1) >= 0 and board[i - 1][j] == word[index + 1]:
                neighbors.append((i - 1, j))
            if (j - 1) >= 0 and board[i][j - 1] == word[index + 1]:
                neighbors.append((i, j- 1))
            if (j + 1) < len(board[i]) and board[i][j + 1] == word[index + 1]:
                neighbors.append((i, j + 1))
            if (i + 1) < len(board) and board[i + 1][j] == word[index + 1]:
                neighbors.append((i + 1, j))
            return neighbors



        def dfs(index, i, j, visited):
            # print(i, j, board[i][j], index)
            # print("here", index, len(word))
            if self.found:
                return

            if index == len(word) - 1:
                # print("found it", index, i, j, board[i][j])
                self.found = True
                return

            neighbors = get_valid_neighbors(index, i, j)
            # print(neighbors)
            # print()
            for i1, j1 in neighbors:
                if self.found:
                    return
                if (i1, j1) in visited:
                    continue
                visited.add((i1, j1))
                dfs(index + 1, i1, j1, visited)
                visited.remove((i1, j1))

        visited = set()
        for i, row in enumerate(board):
            for j, ltr in enumerate(row):
                if ltr == word[0]:
                    visited.add((i, j))
                    dfs(0, i, j, visited)
                    visited.remove((i, j))


        return self.found


# starting cells are any cell in the grid



