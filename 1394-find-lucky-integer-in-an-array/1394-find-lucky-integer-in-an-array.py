class Solution:
    def findLucky(self, arr: list[int]) -> int:
        counts = Counter(arr)
        maxx = -1

        for n, freq in counts.items():
            if freq == n:
                maxx = max(maxx, n)
        return maxx