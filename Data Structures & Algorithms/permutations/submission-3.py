class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.res = []

        def dfs(current_combination, current_set):
            if len(current_combination) == len(nums):
                self.res.append(current_combination.copy())
                return

            for num in nums:
                if num in current_set:
                    continue

                current_combination.append(num)
                current_set.add(num)

                dfs(current_combination, current_set)

                current_combination.pop()
                current_set.remove(num)


        dfs([], set())
        return self.res

            

