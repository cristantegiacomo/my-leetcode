/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode(int x) : val(x), left(NULL), right(NULL) {}
 * };
 */
class Solution {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q)
    {
        if (!root || root == p || root == q)  // in caso q sia figlio di p returnando p (o viceversa) è gia l'LCA
            return root;  //se !root allora return root returna nullptr

        TreeNode* left = lowestCommonAncestor(root->left, p, q);
        TreeNode* right = lowestCommonAncestor(root->right, p, q);

        if (left && right)  // se ho trovato sia p che q returno 
            return root;

        return left ? left : right;  //returno entrambi null oppure il nodo in cui appartiene p o q
    }

};