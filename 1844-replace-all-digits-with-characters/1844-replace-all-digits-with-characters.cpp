class Solution {
public:
    string replaceDigits(string s) 
    {
        int n = ssize(s);
        for (int i = 0; i < n; i++)
            if (i %2 != 0)
            {
                int v = s[i] - '0';
                s[i] = s[i - 1] + v;
            }
        return s;
    }
};