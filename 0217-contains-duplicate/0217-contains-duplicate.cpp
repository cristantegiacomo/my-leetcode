class Solution {
public:
    bool containsDuplicate(vector<int>& nums)
    {
        unordered_set<int> seen;

        for (const int& num : nums)
            //un_set.insert returna pair {iterator, (true se inserito | false se non)}
            if (!seen.insert(num).second)   
                return true;
        return false;
    }
};