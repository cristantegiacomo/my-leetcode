class Solution {
public:
    string reverseWords(string s)
    {
        vector<string> words;
        string curr;

        for (char c : s)
        {   
            if (c == ' ')
                if (curr.empty())
                    continue;
                else
                {
                    words.push_back(curr);
                    curr = "";
                }
            else
                curr += c;
        }
        if (! curr.empty())
            words.push_back(curr);
        reverse(words.begin(), words.end());
        
        string res;
        for (auto w : words)
            res += w + ' ';
        res.pop_back();
        return res;
        
    }
};