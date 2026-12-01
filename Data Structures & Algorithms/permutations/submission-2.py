class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.res = []


        def dfs(depth, current_combination, current_set):
            if depth == len(nums):
                self.res.append(current_combination.copy())
                return

            for num in nums:
                if num in current_set:
                    continue

                current_combination.append(num)
                current_set.add(num)

                dfs(depth + 1, current_combination, current_set)

                current_combination.pop()
                current_set.remove(num)


        dfs(0, [], set())
        return self.res

            

