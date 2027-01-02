class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in ("+", "-", "*", "/"):
                stack.append(int(token))
            else:
                t1 = stack.pop()
                t2 = stack.pop()

                if token == "+":
                    stack.append(t2 + t1)
                elif token == "-":
                    stack.append(t2 - t1)
                elif token == "*":
                    stack.append(t2 * t1)
                elif token == "/":
                    stack.append(int(t2 / t1))
        
        return stack[-1]
