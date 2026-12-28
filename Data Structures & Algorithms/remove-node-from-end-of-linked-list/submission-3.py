# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        f = head
        s = head
        prev = None
        dummy = ListNode()
        dummy.next = head

        while n > 0:
            f = f.next
            n -= 1
    
        while f:
            prev = s
            s = s.next
            f = f.next
        
        if prev:
            prev.next = s.next
        else:
            dummy.next = s.next

        return dummy.next