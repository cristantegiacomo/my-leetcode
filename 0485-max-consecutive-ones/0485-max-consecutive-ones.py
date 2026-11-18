class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        maxx = cnt = 0

        for n in nums:
            if n != 1:
                cnt = 0
            else:
                cnt += 1
                maxx = max(maxx, cnt)
        return maxx