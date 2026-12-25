# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        string = ''
        
        def preorder(root):
            nonlocal string
            if not root:
                string = string + 'n'
                return string
            string = string + str(root.val) + '.'
            preorder(root.left)
            preorder(root.right)
        
        preorder(root)
        return string

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not str:
            return None
        pointer = 0
        
        def dfs():
            nonlocal pointer
            if data[pointer] == 'n':
                pointer += 1
                return None

            if data[pointer] == '-':
                neg = 1
            else:
                neg = 0
            pointer = pointer + neg

            temp_pointer = pointer
            count = 0
            while data[pointer] != '.':
                pointer += 1
            num = data[temp_pointer:pointer]
            num = int(num)
            if neg == 1:
                num = num * -1
            root = TreeNode(num)
            pointer += 1

            root.left = dfs()
            root.right = dfs()
            return root
        
        return dfs()


