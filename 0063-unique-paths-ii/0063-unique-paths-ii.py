class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        dp = [ [1] * n for _ in range(m)]

        if obstacleGrid[m-1][n-1] == 1:
            return 0

        for c in range(n):
            if obstacleGrid[0][c] == 1:
                for cc in range(c,n):
                    dp[0][cc] = 0
                break

        for r in range(m):
            if obstacleGrid[r][0] == 1:
                for rr in range(r,m):
                    dp[rr][0] = 0
                break

        for r in range(1, m):
            for c in range(1, n):
                up = dp[r-1][c] if obstacleGrid[r-1][c] == 0 else 0
                left = dp[r][c-1] if obstacleGrid[r][c-1] == 0 else 0
                dp[r][c] = left + up
        return dp[m-1][n-1]