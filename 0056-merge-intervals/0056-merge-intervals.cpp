class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals)
    {
        int n = ssize(intervals);
        vector<vector<int>> res;
        sort(intervals.begin(), intervals.end());

        int l = intervals[0][0];
        int r = intervals[0][1];

        for (int i = 0; i < n - 1; i++)
        {
            if (intervals[i+1][0] <= r) // start i+1 <= end i
            {
                r = max(r, intervals[i+1][1]);
            }
            else
            {
                res.push_back({l,r});
                l = intervals[i+1][0];
                r = intervals[i+1][1];
            }
        }
        res.push_back({l,r});

        return res;
    }
};