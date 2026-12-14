struct SegmentTree {
    int n;
    vector<int> seg;   // non va bene dentro una struct scrivere cosi: vector<int> seg(4 * n);

    SegmentTree(int id) {
        n = id;
        seg.resize(4 * n);
    }

    void update(int idx) { update(0, 0, n - 1, idx); }
    void update(int ind, int low, int high, int idx) {  // idx = nums[i]
        if (low == high) {
            seg[ind]++;
            return;
        }
        int mid = low + (high - low) / 2;
        if (idx <= mid) update(ind * 2 + 1, low, mid, idx);
        else update(ind * 2 + 2, mid + 1, high, idx);
        seg[ind] = seg[ind * 2 + 1] + seg[ind * 2 + 2];
    }

    int query(int l, int r) { return query(0, 0, n - 1, l, r); }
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
        // Index Compression
        vector<int> ordinato = nums;
        sort(ordinato.begin(), ordinato.end());
        int id = 0;
        unordered_map<int,int>  id_map;
        for (auto x : ordinato)
            if (!id_map.contains(x))
                id_map[x] = id++;

        SegmentTree seg_tree(id);

        int n = ssize(nums);
        vector<int> res(n);
        for (int i = n - 1; i >= 0; i--) 
        {
            int v = id_map[nums[i]];
            res[i] = seg_tree.query(0, v - 1);
            seg_tree.update(v);
        }
        return res;
    }
};