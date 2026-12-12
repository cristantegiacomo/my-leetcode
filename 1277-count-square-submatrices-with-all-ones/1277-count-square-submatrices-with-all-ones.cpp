class Solution {
public:
    int countSquares(vector<vector<int>>& matrix) 
    {
        int rows = ssize(matrix), cols = ssize(matrix[0]);

        // ogni cella della dp contiene il lato massimo del quadrato (non quanti quadrati contiene)
        vector<vector<int>> dp(rows + 1, vector<int>(cols + 1, 0));

        int res = 0;
        for (int r = 1; r <= rows; r++)
            for (int c = 1; c <= cols; c++)
                if (matrix[r-1][c-1] == 1)
                {
                    dp[r][c] = 1 + min({dp[r-1][c], dp[r][c-1], dp[r-1][c-1]});
                    res += dp[r][c];
                }

        return res;
    }
};