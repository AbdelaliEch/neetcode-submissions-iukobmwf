class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        self.res = []

        def dfs(current_combination, current_total, current_index):
            if current_total == target:
                self.res.append(current_combination.copy())
                return

            for i in range(current_index + 1, len(candidates)):
                if i > current_index + 1 and candidates[i] == candidates[i - 1]:
                    continue

                if current_total + candidates[i] > target:
                    break

                current_combination.append(candidates[i])

                dfs(current_combination, current_total + candidates[i], i)

                current_combination.pop()


        dfs([], 0, -1)
        return self.res


