class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        n = len(s)
        INF = float('inf')  
        left = [INF] * n
        right = [INF] * n
        res = []

        idx_c = -1
        for i in range(n):
            if s[i] == c:
                idx_c = i
            if idx_c != -1:
                left[i] = i - idx_c

        idx_c = -1
        for i in range(n-1,-1,-1):
            if s[i] == c:
                idx_c = i
            if idx_c != -1:
                right[i] = idx_c - i

        for l, r in zip(left, right):
            res.append(min(l, r))

        return res