class Solution {
public:
    int longestCommonSubsequence(string text1, string text2)
    {
        int rows = ssize(text1), cols = ssize(text2);

        vector<vector<int>> dp(rows + 1, vector<int>(cols +1, 0));

        for (int r = rows - 1; r >= 0; r--)
            for (int c = cols -1; c >= 0; c--)
                if (text1[r] == text2[c])
                    dp[r][c] = 1 + dp[r+1][c+1];
                else
                    dp[r][c] = max(dp[r+1][c], dp[r][c+1]);
        
        return dp[0][0];
    }
};