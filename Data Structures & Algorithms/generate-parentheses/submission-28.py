class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        output = []

        def dfs(curr_combination, close_count, open_count):
            if len(curr_combination) == n * 2:
                output.append("".join(curr_combination))
                return

            for prnts in ("(", ")"):
                if prnts == "(" and open_count + 1 > n:
                    continue

                if prnts == ")" and close_count + 1 > open_count:
                    continue

                curr_combination.append(prnts)
                if prnts == "(":
                    dfs(curr_combination, close_count, open_count + 1)
                else:
                    dfs(curr_combination, close_count + 1, open_count)

                

                curr_combination.pop()
                


        dfs([], 0, 0)
        return output


        