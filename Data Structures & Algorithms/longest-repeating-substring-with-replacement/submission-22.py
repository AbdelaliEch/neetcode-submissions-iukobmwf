class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxLength = 0
        count = [0] * 26
        left = 0
        for right in range(len(s)):
            # print("outer loop", left, right)
            count[ord(s[right]) - ord('A')] += 1
            while left < right and k < (right - left + 1) - max(count):
                # print("entered inner loop", count)
                count[ord(s[left]) - ord('A')] -= 1    
                left += 1
            # print("after inner loop", left, right)
            # print()
            

            maxLength = max(maxLength, right - left + 1)
            # count[ord(s[right]) - ord('A')] += 1
        return maxLength