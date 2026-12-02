class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token in ("+", "-", "*", "/"):
                num1 = stack.pop()
                num2 = stack.pop()
            else:
                stack.append(int(token))
                continue
    
            if token == "+":
                stack.append(num2 + num1)
            elif token == "*":
                stack.append(num2 * num1)
            elif token == "-":
                stack.append(num2 - num1)
            elif token == "/":
                stack.append(math.trunc(num2 / num1))
        return stack[0]

            