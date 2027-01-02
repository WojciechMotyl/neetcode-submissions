class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in ("+", "-", "*", "/"):
                stack.append(int(token))
            else:
                result = 0
                t1 = stack.pop()
                t2 = stack.pop()

                if token == "+":
                    result = t2 + t1
                elif token == "-":
                    result = t2 - t1
                elif token == "*":
                    result = t2 * t1
                elif token == "/":
                    result = t2 / t1
                
                stack.append(int(result))
        
        return stack[-1]
