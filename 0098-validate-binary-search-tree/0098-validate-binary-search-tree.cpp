/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
private:
const long long INF = 1e18;

bool dfs(TreeNode* node, long long left_limit, long long right_limit) {

    if (!node) return true;

    if (node->val <= left_limit || node->val >= right_limit) return false;

    return (dfs(node->left, left_limit, node->val) &&
            dfs(node->right, node->val, right_limit));
}



public:
    bool isValidBST(TreeNode* root)
    {
        return dfs(root, -INF, INF);
    }
};