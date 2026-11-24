# spiegazione su OneNote
class Solution:
    def maxLength(self, nums: list[int]) -> int:
        last = {2: -1, 3: -1, 5: -1, 7: -1}
        best = 2
        l = 0

        for r, x in enumerate(nums):
            for p in last:
                if x % p == 0:
                    l = max(l, last[p] + 1)
                    last[p] = r
            best = max(best, r - l + 1)

        return best