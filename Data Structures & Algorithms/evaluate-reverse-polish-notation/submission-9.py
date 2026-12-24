class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token.isnumeric() or token[1:].isnumeric():
                stack.append(token)
            else:
                result = int(stack.pop())
                if not stack:
                    return result
                if token == "*":
                    result *= int(stack.pop())
                elif token == "/":
                    result = int(int(stack.pop()) / result)
                elif token == "+":
                    result = int(stack.pop()) + result
                else:
                    result = int(stack.pop()) - result
                stack.append(result)
        return int(stack[-1])