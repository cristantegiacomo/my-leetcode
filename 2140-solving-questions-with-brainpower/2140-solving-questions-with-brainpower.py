class Solution:
    def mostPoints(self, questions: list[list[int]]) -> int:
        n = len(questions)
        dp = [0] * (n + 1)

        for i in range(n-1, -1, -1):
            pts, b = questions[i]
            dp[i] = max(pts + dp[min(n, i + b+ 1)], dp[i + 1])

        return dp[0]