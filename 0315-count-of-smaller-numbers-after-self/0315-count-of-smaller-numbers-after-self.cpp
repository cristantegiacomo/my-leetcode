struct SegmentTree {
    int n = 20001;  // meglio perche 2e4 è un double
    vector<int> seg = vector<int> (4 * n);   // non va bene dentro una struct scrivere cosi: vector<int> seg(4 * n);

    void update(int ind, int low, int high, int idx) {  // idx = nums[i] val = 1
        if (low == high) {
            seg[ind]++;
            return;
        }
        int mid = low + (high - low) / 2;
        if (idx <= mid) update(ind * 2 + 1, low, mid, idx);
        else update(ind * 2 + 2, mid + 1, high, idx);
        seg[ind] = seg[ind * 2 + 1] + seg[ind * 2 + 2];
    }

    int query(int ind, int low, int high, int l, int r) {   // l = 0, r = nums[i]-1
        if (l > high || r < low) return 0;
        if (low >= l && high <= r) return seg[ind];

        int mid = low + (high - low) / 2;
        int left = query(ind * 2 + 1, low, mid, l, r);
        int right = query(ind * 2 + 2, mid + 1, high, l, r);
        return left + right;
    }
};



class Solution {
public:
    vector<int> countSmaller(vector<int>& nums)
    {
        // non serve index compression perché 2 * 10 ^4 non entra in MLE

        int n = ssize(nums);
        SegmentTree seg_tree; // non scrivere seg_tree(), usa () solo se il costruttore ha almeno un parametro

        vector<int> res(n);
        for (int i = n - 1; i >= 0; i--) 
        {
            int v = nums[i] + 10000;
            res[i] = seg_tree.query(0, 0, 20000, /*l=*/0, /*r=*/v - 1);
            seg_tree.update(0, 0, 20000, v);
        }
        return res;
    }
};