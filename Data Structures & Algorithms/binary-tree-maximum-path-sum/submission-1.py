# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = [root.val]

        def dfs(root):
            if not root:
                return 0
            res[0] = max(res[0], root.val)
            # path starting at root.left and never splitting
            left_max = dfs(root.left)
            # path starting at root.right and never splitting
            right_max = dfs(root.right)
            # path splitting at current node
            split_path = root.val + max(0, left_max) + max(0, right_max)
            res[0] = max(res[0], split_path)
            # pick just one path, either left or right, to return to parent
            one_branch = root.val + max(0, left_max, right_max)
            # res[0] = max(res[0], one_branch)
            return one_branch
        
        dfs(root)
        return res[0]
