class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        self.res = []


        def dfs(current_combination, current_total, current_index):
            if current_total == target:
                self.res.append(current_combination.copy())
                return

            for i in range(current_index, len(nums)):
            # for num in nums:
                if current_total + nums[i] > target:
                    break
                current_combination.append(nums[i])
                dfs(current_combination, current_total + nums[i], i)
                current_combination.pop()


        dfs([], 0, 0)
        return self.res



