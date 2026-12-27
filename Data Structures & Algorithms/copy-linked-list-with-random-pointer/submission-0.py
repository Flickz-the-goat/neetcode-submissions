"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        h = {}

        curr = head
        newHead = None
        walker = None

        while curr: 
            if not newHead: 
                newHead = Node(curr.val, None, curr.random)
                h[curr] = newHead
                walker = newHead
            else: 
                newNode = Node(curr.val, None, curr.random)
                h[curr] = newNode
                walker.next = newNode
                walker = walker.next

            curr = curr.next
        
        curr = newHead

        while curr: 
            if curr.random:
                curr.random = h.get(curr.random)
            else: 
                curr.random = None
            
            curr = curr.next

        return newHead 
