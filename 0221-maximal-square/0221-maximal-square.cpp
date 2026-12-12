class Solution {
public:
    int maximalSquare(vector<vector<char>>& matrix)
    {
        int rows = ssize(matrix), cols = ssize(matrix[0]);
        vector<vector<int>> dp(rows + 1, vector<int>(cols + 1, 0));

        int maxx = 0;
        for (int r = 1; r <= rows; r++)
            for (int c = 1; c <= cols; c++)
                if (matrix[r - 1][c - 1] == '1')
                {
                    dp[r][c] = 1 + min({dp[r-1][c], dp[r][c-1], dp[r-1][c-1]});
                    maxx = max(maxx, dp[r][c]);
                }
        return maxx * maxx;
    }
};