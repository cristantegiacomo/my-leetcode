class Solution {
public:
    bool canPartition(vector<int>& nums)
    {
        int n = ssize(nums);
        int total_sum = accumulate(nums.begin(), nums.end(), 0);
        // se la somma totale è dispari non avrò mai 2 subarray con somma uguale
        if (total_sum %2 != 0)
            return false;

        int target = total_sum / 2;

        // dp[i] indica se è possibile arrivare alla somma i; arrivare alla somma 0 è sempre possibile (basta non prendere nessun elemento)
        vector<bool> dp(target + 1); dp[0] = true;


        for (int i = 0; i < n; i++)
            for (int t = target; t >= nums[i]; t--)
                if (dp[t - nums[i]]) 
                    dp[t] = true;

        return dp[target];
    }
};