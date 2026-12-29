# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return root

        def dfs(newRoot, oldRoot):
            if not oldRoot:
                return oldRoot

            newRoot = TreeNode(oldRoot.val) # saying newRoot = oldRoot is storing a pointer
            newRoot.left = dfs(newRoot.left, oldRoot.right)
            newRoot.right = dfs(newRoot.right, oldRoot.left)

            return newRoot
        
        return dfs(root, root)
        