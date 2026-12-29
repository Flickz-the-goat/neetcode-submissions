# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # first find the node, best is BFS so lets do this with BFS
        q = [root]
        startNode = None

        while q:
            currNode = q.pop(0)

            if currNode.val == subRoot.val:
                startNode = currNode
                break
            if currNode.left:
                q.append(currNode.left)

            if currNode.right:
                q.append(currNode.right)
        
        if not startNode:
            return False
        
        q = [(startNode, subRoot)]

        while q:
            m, s = q.pop(0)
            if not m and not s:
                continue 
            elif not m and s:
                return False
            elif m and not s:
                return False
            elif m.val != s.val:
                return False
            
            q.append((m.left, s.left))
            q.append((m.right, s.right))
        
        return True