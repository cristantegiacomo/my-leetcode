class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0] * n + [1]
        dp[n] = 1 if s[0] != "0" else 0

        for i in range(n):
            prec = dp[i - 1] if s[i] != "0" else 0
            precprec = dp[i - 2] if i > 0 and s[i-1] != "0" and 1 <= int(s[i-1:i+1]) <= 26 else 0

            dp[i] = precprec + prec

        return dp[n - 1]