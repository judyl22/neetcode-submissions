# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = root.val

        def dfs(root):
            nonlocal res
            if not root:
                return 0
            res = max(res, root.val)
            # path starting at root.left and never splitting
            left_max = dfs(root.left)
            # path starting at root.right and never splitting
            right_max = dfs(root.right)
            # path splitting at current node
            split_path = root.val + max(0, left_max) + max(0, right_max)
            res = max(res, split_path)
            # pick just one path, either left or right, to return to parent
            one_branch = root.val + max(0, left_max, right_max)
            return one_branch
        
        dfs(root)
        return res
