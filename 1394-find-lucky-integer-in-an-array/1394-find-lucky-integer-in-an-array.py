class Solution:
    def findLucky(self, arr: list[int]) -> int:
        counts = Counter(arr)
        maxx = -1

        for n in counts:
            if counts[n] == n:
                maxx = max(maxx, n)
        return maxx