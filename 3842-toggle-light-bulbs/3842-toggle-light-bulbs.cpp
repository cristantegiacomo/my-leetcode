class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) 
    {
        set<int> seen;

        for (auto b : bulbs)
        {
            if (!seen.contains(b)) seen.insert(b);
            else seen.erase(b);
        }

        vector<int> res;
        for (auto s : seen) res.push_back(s);
        return res;
    }
};