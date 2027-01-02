class Solution:
    def isValid(self, s: str) -> bool:
        c_map = {
            "(" : ")",
            "{" : "}",
            "[" : "]"
        }

        stack = []

        for c in s:
            if stack:
                if c_map[stack[-1]] == c:
                    stack.pop()
                elif c in c_map.keys():
                    stack.append(c)
                else:
                    return False
            elif c in c_map.values():
                return False
            else:
                stack.append(c)

        if not stack:
            return True
        return False