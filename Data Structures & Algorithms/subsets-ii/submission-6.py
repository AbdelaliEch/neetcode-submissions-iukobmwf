class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        output = []
        
        nums.sort()
        def dfs(depth, comb):
            # print(depth)
            if depth == len(nums):
                output.append(comb.copy())
                return
            
            # 1st choice: add
            comb.append(nums[depth])
            dfs(depth + 1, comb)
            comb.pop()

            # 2nd choice: skip
            depth_to_skip = depth + 1
            while depth_to_skip < len(nums) and nums[depth_to_skip] == nums[depth]:
                depth_to_skip += 1
            # dfs(depth + 1, comb)
            dfs(depth_to_skip, comb)

        dfs(0, [])
        return output


# when skipping, we need to skip the current number and its next if next is same
# we will skip one of the cases if the next number is repetitive
# we should not do the skip choice in same cases
# we should stop choosing the same number horizontally, i.e in same depth level


