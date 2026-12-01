class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        
        def dfs(depth, curr_combination):
            if depth == len(nums):
                res.append(curr_combination.copy())
                return

            curr_combination.append(nums[depth])
            dfs(depth + 1, curr_combination)
            curr_combination.pop()

            dfs(depth + 1, curr_combination)

        dfs(0, [])
        return res