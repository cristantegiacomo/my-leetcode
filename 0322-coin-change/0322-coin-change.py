class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        INF = float('inf')
        dp = [0] + [INF] * amount

        for i in range(1, amount+1):
            for c in coins:
                if i - c >= 0:
                    dp[i] = min(dp[i], dp[i - c])
            dp[i] += 1

        return dp[amount] if dp[amount] != INF else -1