class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        hashmap = {}
        for s in strs:
            letters = [0 for i in range(26)]
            for l in s:
                letters[ord(l) - 97] += 1
            letters = tuple(letters)
            if letters in  hashmap.keys():
                result[hashmap[letters]].append(s)
            else:
                hashmap[letters] = len(hashmap)
                result.append([s])
        return result 