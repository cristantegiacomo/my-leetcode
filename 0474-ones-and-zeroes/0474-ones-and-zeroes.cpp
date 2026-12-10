class Solution {
public:
    int findMaxForm(vector<string>& strs, int m, int n)
    {
        vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0));

        for (const string& curr : strs)
        {
            int n_zeri = count(curr.begin(), curr.end(), '0');
            int n_uni  = count(curr.begin(), curr.end(), '1');
            for (int r = m; r >= n_zeri; r--)
                for (int c = n; c >= n_uni; c--)
                    dp[r][c] = max(dp[r][c], 1 + dp[r - n_zeri][c - n_uni]);
        }

        return dp[m][n];
    }
};