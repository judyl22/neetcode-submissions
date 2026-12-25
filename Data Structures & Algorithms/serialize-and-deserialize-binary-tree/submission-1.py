# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        queue = deque()
        queue.append(root)
        while queue:
            node = queue.popleft()
            if not node:
                res.append('n')
            else:
                res.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
        return '.'.join(res)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        pointer = 0
        res = data.split('.')
        queue = deque()
        if res[0] == 'n':
            return None
        root = TreeNode(int(res[0]))
        queue.append(root)
        pointer += 1

        while pointer < len(res):
            node = queue.popleft()
            left_val = res[pointer]
            if left_val == 'n':
                node.left = None
            else:
                node.left = TreeNode(int(left_val))
                queue.append(node.left)
            pointer += 1
            right_val = res[pointer]
            if right_val == 'n':
                node.right = None
            else:
                node.right = TreeNode(int(right_val))
                queue.append(node.right)
            pointer += 1
        return root
