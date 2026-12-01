class Solution {
public:
    bool isValid(string s)
    {
        vector<char> stack;
        unordered_map<char,char> mp = { {')' , '('}, 
                                        {']' , '['}, 
                                        {'}' , '{'} };

        for (char c : s)
        {
            if (c == '(' || c == '[' || c == '{')
                stack.push_back(c);
            else if (stack.empty() || stack.back() != mp[c])
                return false;
            else
                stack.pop_back();
        }
        
        if (stack.empty())
            return true;
        else
            return false;


    }
};