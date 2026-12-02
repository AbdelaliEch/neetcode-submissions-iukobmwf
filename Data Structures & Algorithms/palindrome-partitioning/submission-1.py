class Solution:
    def isPalindrome(self, s, i, j):
        print("(i, j) = ", (i, j))
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True


    def partition(self, s: str) -> List[List[str]]:
        output = []
        
        def dfs(i, current_combination):
            # print()
            # print(i, current_combination)
            if i == len(s):
                output.append(current_combination.copy())
                return

            print("we gonna enter with new i", i)
            for j in range(i, len(s)):
                # print("entered", "i is", i, ", j is", j, " => i to j is:",  s[i : j + 1])
                # print(self.isPalindrome(s, i, j))
                print("next i for dfs will be:", i + 1, j + 1)
                print()
                if not self.isPalindrome(s, i, j):
                    continue
                
                
                current_combination.append(s[i:j+1])
                dfs(j + 1, current_combination)
                current_combination.pop()

        
        dfs(0, [])
        # print(output)
        return output