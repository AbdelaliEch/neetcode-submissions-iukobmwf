class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        
        output = []
        digits_to_letters = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        def dfs(index, current_combination):
            if index == len(digits):
                output.append("".join(current_combination))
                return
            
            # print(index, current_combination, digits_to_letters[digits[index]])

            for ltr in digits_to_letters[digits[index]]:
                current_combination.append(ltr)
                dfs(index + 1, current_combination)
                current_combination.pop()


        dfs(0, [])
        
        return output

