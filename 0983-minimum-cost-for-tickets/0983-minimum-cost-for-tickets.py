class Solution:
    def mincostTickets(self, days: list[int], costs: list[int]) -> int:
        n = len(days)
        dp = [0] * 366 # costo fino all'i-esimo giorno
        j = 0


        for i in range(1,366):
            if i == days[j]:
                dp[i] = min(dp[i - 1] + 
                        costs[0], dp[max(0, i - 7)] + 
                        costs[1], dp[max(0, i - 30)] + costs[2])
                j += 1
                if j == n:
                    break
            else:
                dp[i] = dp[i - 1]

        return dp[days[-1]]