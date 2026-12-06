class Solution {
public:
    long long minimumSteps(string s)
    {
        int n = s.size();
        int l = 0;
        long long res = 0;
        for (int r = 0; r < n; r++)
        {
            if (s[r] == '0')
            {
                swap(s[l], s[r]);
                res += r - l;
                l++;
            }
        }

        return res;
    }
};