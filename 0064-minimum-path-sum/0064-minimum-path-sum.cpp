class Solution {
public:
    int minPathSum(vector<vector<int>>& grid)
    {
        int rows = ssize(grid), cols = ssize(grid[0]);

        vector<int> dp(cols, 0); //ottimizzazione space: O(cols)
        dp[0] = grid[0][0];
        for (int c = 1; c < cols; c++) dp[c] = dp[c - 1] + grid[0][c];

        for (int r = 1; r < rows; r++)
        {
            dp[0] += grid[r][0];
            for (int c = 1; c < cols; c++)
                dp[c] = grid[r][c] + min(dp[c - 1], dp[c]);
        }

        return dp[cols - 1];
    }
};