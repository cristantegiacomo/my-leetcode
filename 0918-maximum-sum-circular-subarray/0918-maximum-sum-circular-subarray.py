class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        INF = float('inf')
        currSumMin, currSumMax = 0, 0
        maxSub, minSub = -INF, INF
        total = 0

        for num in nums:
            # Kadane classic max
            currSumMax = max(currSumMax + num, num)
            maxSub = max(maxSub, currSumMax)

            # Kadane classic minSub
            currSumMin = min(currSumMin + num, num)
            minSub = min(minSub, currSumMin)

            total += num

        if maxSub <= 0: # caso tutti i numeri negativi
            return maxSub

        return max(maxSub, total - minSub) # confronto lineare con circolare