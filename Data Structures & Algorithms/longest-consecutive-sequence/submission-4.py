class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        from collections import Counter
        tmp = list(set(nums))
        tmp.sort()
        res = []
        freq = {}
        for i,j in enumerate(tmp):
            res.append(j-i)
        freq = Counter(res)
        if freq:
            return max(freq.values())
        else:
            return 0


        