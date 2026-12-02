class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        current_min_length = float('inf') 

        count1 = defaultdict(int)
        for c in t:
            count1[c] += 1
        
        count2 = defaultdict(int)

        letters_found = 0
        
        left = 0
        res = ""
        for right in range(len(s)):
            if s[right] in count1:
                count2[s[right]] += 1
                if count2[s[right]] == count1[s[right]]:
                    letters_found += 1
                
                while letters_found == len(count1):
                    if right - left + 1 < current_min_length:
                        res, resLen = [left, right], right - left + 1
                        current_min_length = right - left + 1

                    if s[left] in count1:
                        count2[s[left]] -= 1
                        if count2[s[left]] < count1[s[left]]:
                            letters_found -= 1
                    left += 1
        
        if not res:
            return ""
        i, j = res
        return s[i:j+1]
            