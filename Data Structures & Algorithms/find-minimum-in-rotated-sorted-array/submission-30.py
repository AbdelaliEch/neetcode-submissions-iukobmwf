class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2

            # mid is in right sorted array, so min cant be in front of it, min is either mid
            if nums[mid] < nums[right]:
                right = mid
            else:
                left = mid + 1
        # print(left, mid, right)
        # print(nums[left], nums[mid], nums[right])
        return nums[mid]