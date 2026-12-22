class Solution {
public:
    int minDeletion(string s, int k) 
    {
        priority_queue<pair<int, char>> pq;
        unordered_map<char, int> mp;

        for (auto c : s) mp[c]++;

        for (auto [c, freq] : mp) pq.push({-freq, c});

        int res = 0;
        while (ssize(pq) > k)
        {
            auto [freq, c] = pq.top(); pq.pop();
            freq = -freq;
            res += freq;
        }

        return res;
    }
};