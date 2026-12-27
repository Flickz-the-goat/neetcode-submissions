# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head == None or head.next == None: 
            return head
    
        s = head
        f = head
        prev = None 

        while f != None and f.next != None:
            prev = s
            s = s.next
            f = f.next.next
        
        #middle found 
        prev.next = None 
        prev = None
        while s != None:
            tmp = s.next 
            s.next = prev
            prev = s

            s = tmp
        
        l2 = prev
        l1 = head

        while l2 != None: 
            if l1.next == None:
                l1.next = l2
                break
            else:
                l1_tmp = l1.next
                l2_tmp = l2.next
                l1.next = l2
                l2.next = l1_tmp
                l1 = l1_tmp
                l2 = l2_tmp
            
        

            