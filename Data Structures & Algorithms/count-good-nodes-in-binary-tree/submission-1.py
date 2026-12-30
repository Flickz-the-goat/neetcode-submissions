# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        
        res = 0

        def dfs(root, path):
            if not root:
                return root

            nonlocal res
            if not path or root.val >= max(path):
                res += 1
            
            myPath = path
            myPath.append(root.val)

            dfs(root.left, myPath)
            dfs(root.right, myPath)

            return root
        
        dfs(root, [])

        return res


        