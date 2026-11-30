class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target)
    {        
        int n = nums.size();
        unordered_map<int, int> mp; // val --> idx

        for (int i = 0; i < n; i++)
        {
            int diff = target - nums[i];
            if (mp.contains(diff))
                return {mp[diff], i};
            
            mp[nums[i]] = i;
        }

        return {};
    }
};