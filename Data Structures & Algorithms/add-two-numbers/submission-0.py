# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = curr = ListNode(0)
        carry = 0

        while l1 or l2: 
            if not l1:
                num = l2.val + carry
                l2 = l2.next
            elif not l2:
                num = l1.val + carry
                l1 = l1.next
            else: 
                num = l1.val + l2.val + carry
                l1 = l1.next
                l2 = l2.next
            
            if num >= 10: 
                carry = num // 10
                num = num % 10
            else: 
                carry = 0
            curr.next = ListNode(num)
            curr = curr.next
        

        if carry != 0:
            curr.next = ListNode(carry)
        
        return head.next
