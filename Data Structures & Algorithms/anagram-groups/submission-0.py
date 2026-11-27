class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        hashmap = {}
        for s in strs:
            ss = "".join(sorted(s))
            if ss in  hashmap.keys():
                result[hashmap[ss]].append(s)
            else:
                hashmap[ss] = len(hashmap)
                result.append([s])
        return result 