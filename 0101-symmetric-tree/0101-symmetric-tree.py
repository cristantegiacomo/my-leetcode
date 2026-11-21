# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# metodo BFS iterativo
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        
        q = deque([(root.left, root.right)])

        while q:
            left, right = q.popleft()

            if not left and not right:
                continue
            
            if not left or not right or left.val != right.val:
                return False

            q.append((left.left, right.right))
            q.append((left.right, right.left))

        return True