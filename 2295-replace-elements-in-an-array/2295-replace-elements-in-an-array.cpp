class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations)
    {
        int n = ssize(nums), m = ssize(operations);

        unordered_map<int, int> mp; // numero --> idx
        for (int i = 0; i < n; i++) mp[nums[i]] = i;

        for (int i = 0; i < m; i++)
        {
            int old = operations[i][0], neww = operations[i][1];
            int idx = mp[old]; 

            nums[idx] = neww;
            mp[neww] = idx; 
            mp.erase(old);
        }

        return nums;
    }
};