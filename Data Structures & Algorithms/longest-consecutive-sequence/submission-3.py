class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        max_len = 0
        for num in nums_set:
            if (num - 1) not in nums_set:
                l = 1
                k = num + 1
                while k in nums_set:
                    l += 1
                    k += 1
                max_len = max(max_len, l)
        return max_len

            