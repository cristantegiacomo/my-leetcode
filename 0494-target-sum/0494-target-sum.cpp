class Solution {
private:
int dfs(int i, int total, vector<int>& nums, int target) {
    if (i >= ssize(nums))
        return total == target;

    return (dfs(i + 1, total + nums[i], nums, target) + 
            dfs(i + 1, total - nums[i], nums, target));
}

public:
    int findTargetSumWays(vector<int>& nums, int target)
    {
        return dfs(0, 0, nums, target);
    }
};