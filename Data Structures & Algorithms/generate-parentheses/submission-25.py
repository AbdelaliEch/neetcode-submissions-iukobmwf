class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        output = []

        def dfs(curr_combination, close_count, open_count):
            print(len(curr_combination), curr_combination, close_count, open_count)
            if len(curr_combination) == n * 2:
                if close_count == open_count:
                    output.append("".join(curr_combination))
                return

            for prnts in ("(", ")"):
                if prnts == "(" and open_count + 1 > n:
                    continue

                if prnts == ")" and close_count + 1 > open_count:
                    continue

                curr_combination.append(prnts)
                if prnts == "(":
                    open_count += 1
                else:
                    close_count += 1

                dfs(curr_combination, close_count, open_count)

                curr_combination.pop()
                if prnts == "(":
                    open_count -= 1
                else:
                    close_count -= 1


        dfs([], 0, 0)
        return output


        