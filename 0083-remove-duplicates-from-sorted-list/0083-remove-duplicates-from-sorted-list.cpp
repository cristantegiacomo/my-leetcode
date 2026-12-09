/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public: // 1 _ _ 1 1
    ListNode* deleteDuplicates(ListNode* head)
    {
        auto curr = head;

        while (curr)
        {
            while(curr->next && curr->val == curr->next->val)
                curr->next = curr->next->next;

            curr = curr->next;
        }

        return head;
    }
};