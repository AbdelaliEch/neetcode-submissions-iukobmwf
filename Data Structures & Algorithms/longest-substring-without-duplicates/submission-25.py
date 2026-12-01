class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLength = 0
        my_set = set()

        left = 0
        for right in range(len(s)):
            while s[right] in my_set:
                my_set.remove(s[left])
                left += 1
            maxLength = max(maxLength, right - left + 1)
            my_set.add(s[right])

        return maxLength