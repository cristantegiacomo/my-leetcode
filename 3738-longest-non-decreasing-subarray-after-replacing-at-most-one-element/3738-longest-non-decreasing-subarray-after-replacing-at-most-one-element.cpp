class Solution {
public:
    int longestSubarray(vector<int>& nums) 
    {
        int n = ssize(nums);
        if (n <= 2) return n;

        vector<int> left(n, 1); // substring left 
        vector<int> right(n, 1); // substring right 

        for (int i = 1; i < n; i++)
            if (nums[i] >= nums[i - 1])
                left[i] = left[i - 1] + 1;

        int res = 0;
        for (int i = n - 2; i >= 1; i--)
        {
            if (nums[i] <= nums[i + 1])
                right[i] = right[i + 1] + 1;
                
            if(nums[i - 1] <= nums[i + 1])
                res = max(res, left[i - 1] + right[i + 1] + 1);
            else
                res = max(res, 1 + max(left[i - 1], right[i + 1]));
        }
        res = max(res, left[n - 2] + 1);
        res = max(res, right[1] + 1);
        return res;
    }
};