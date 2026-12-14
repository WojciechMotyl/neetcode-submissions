class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for string in strs:
            l = len(string)
            result += str(l)
            result += "#"
            result += string
        return result 
    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            while (j < len(s) and s[j] != "#"):
                j += 1
            k = int(s[i:j])
            result.append(s[j+1: j + k + 1])
            i = j + k + 1
        return result

