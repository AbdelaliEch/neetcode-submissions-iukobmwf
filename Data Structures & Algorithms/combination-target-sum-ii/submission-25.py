class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        self.res = []

        def dfs(current_combination, current_total, current_index):
            if current_total == target:
                self.res.append(current_combination.copy())
                return

            # print()
            # print(current_combination, candidates[current_index + 1 : len(candidates)])
            for i in range(current_index + 1, len(candidates)):
                if i > current_index + 1 and candidates[i] == candidates[i - 1]:
                    continue

                # print(current_combination, candidates[current_index + 1 : len(candidates)], candidates[i])

                if current_total + candidates[i] > target:
                    break

                current_combination.append(candidates[i])

                # next_index = i
                # while next_index + 1 < len(candidates) and candidates[next_index] == candidates[next_index + 1]:
                #     next_index += 1

                # print(current_combination, i, next_index)

                dfs(current_combination, current_total + candidates[i], i)

                current_combination.pop()


        dfs([], 0, -1)
        return self.res





# [] [1, 2, 2, 4, 5, 6, 9]
# [] [1, 2, 2, 4, 5, 6, 9] 1

# [1] [2, 2, 4, 5, 6, 9]
# [1] [2, 2, 4, 5, 6, 9] 2

# [1, 2] [2, 4, 5, 6, 9]
# [1, 2] [2, 4, 5, 6, 9] 4

# [1, 2, 4] [5, 6, 9]
# [1, 2, 4] [5, 6, 9] 5
# [1, 2] [2, 4, 5, 6, 9] 5
# [1, 2] [2, 4, 5, 6, 9] 6
# [1] [2, 2, 4, 5, 6, 9] 4

# [1, 4] [5, 6, 9]
# [1, 4] [5, 6, 9] 5
# [1] [2, 2, 4, 5, 6, 9] 5

# [1, 5] [6, 9]
# [1, 5] [6, 9] 6
# [1] [2, 2, 4, 5, 6, 9] 6

# [1, 6] [9]
# [1, 6] [9] 9
# [1] [2, 2, 4, 5, 6, 9] 9
# [] [1, 2, 2, 4, 5, 6, 9] 2

# [2] [2, 4, 5, 6, 9]
# [2] [2, 4, 5, 6, 9] 4

# [2, 4] [5, 6, 9]
# [2, 4] [5, 6, 9] 5
# [2] [2, 4, 5, 6, 9] 5

# [2, 5] [6, 9]
# [2, 5] [6, 9] 6
# [2] [2, 4, 5, 6, 9] 6
# [2] [2, 4, 5, 6, 9] 9
# [] [1, 2, 2, 4, 5, 6, 9] 4

# [4] [5, 6, 9]
# [4] [5, 6, 9] 5
# [] [1, 2, 2, 4, 5, 6, 9] 5

# [5] [6, 9]
# [5] [6, 9] 6
# [] [1, 2, 2, 4, 5, 6, 9] 6

# [6] [9]
# [6] [9] 9
# [] [1, 2, 2, 4, 5, 6, 9] 9

