class Solution {
public:
    int lastStoneWeightII(vector<int>& stones)
    {
        int n = ssize(stones);

        int somma_tot = accumulate(stones.begin(), stones.end(), 0);
        int target = somma_tot / 2;

        vector<bool> dp(target + 1, false); dp[0] = true;

        for (int s = 0; s < n; s++)
            for (int t = target; t >= stones[s]; t--)
                if (dp[t - stones[s]])
                    dp[t] = true;

        for (int t = target; t >= 0; t--)
            if (dp[t])
                return somma_tot - 2 * t;

        return somma_tot;
    }
};