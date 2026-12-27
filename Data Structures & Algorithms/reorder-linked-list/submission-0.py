# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        # Brute force
        arr = []
        curr = head
        while curr != None:
            arr.append(curr)
            curr = curr.next
        
        sortedarr = []

        l = 0 
        r = len(arr) - 1
        while l <= r: 
            if l == r:
                sortedarr.append(arr[l])
            else: 
                sortedarr.append(arr[l])
                sortedarr.append(arr[r])
            l += 1
            r -= 1
        sortedarr.append(None)
        
        for i in range(len(sortedarr)-1):
            sortedarr[i].next = sortedarr[i+1]

        head = sortedarr[0]