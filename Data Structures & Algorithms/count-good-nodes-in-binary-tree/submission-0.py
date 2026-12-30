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
            if len(path) == 0 or root.val >= max(path):
                res += 1
            
            if not path:
                path = [root.val]
            else:
                path = path.append(root.val)

            dfs(root.left, path)
            dfs(root.right, path)

            return root
        
        dfs(root, [])

        return res


        