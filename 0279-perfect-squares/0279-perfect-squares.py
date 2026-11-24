class Solution:
    def numSquares(self, n: int) -> int:
        squares = []
        i = 1
        while i **2 <= n:
            squares.append(i **2)
            i += 1

        dp = [0] + [1] * n

        for i in range(1, n+1):
            minn = float('inf')
            for s in squares:
                if i - s < 0:
                    break
                minn = min(minn, dp[i - s])
            dp[i] = 1 + minn

        return dp[n]