class Solution {
public:
    vector<vector<int>> generate(int numRows)
    {
        vector<vector<int>> res(numRows);
        res[0] = {1};
        if (numRows >= 2)
            res[1] = {1,1};

        for (int r = 2; r < numRows; r++)
        {
            vector<int> curr(r + 1, 1);
            for (int i = 1; i < r; i++)
                curr[i] = res[r - 1][i-1] + res[r - 1][i];
            res[r] = curr;
        }

        return res;
    }
};