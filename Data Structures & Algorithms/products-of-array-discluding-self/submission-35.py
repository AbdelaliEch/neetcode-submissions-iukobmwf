class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # suffix_product = [1] * len(nums)

        # for i in range(len(nums) - 2, -1, -1):
        #     suffix_product[i] = suffix_product[i + 1] * nums[i + 1]

        current_prefix_product = 1
        output = [1] * len(nums)

        for i in range(len(nums)):
            output[i] = current_prefix_product
            current_prefix_product *= nums[i]

        current_suffix_product = 1
        for i in range(len(nums) - 1, -1, -1):
            output[i] *= current_suffix_product
            current_suffix_product *= nums[i]



        return output

# 1

# [1,2,4,6]
# [1 1 2 8] [48 24 6 1]
# [48 24 12 8]