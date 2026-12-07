# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return

        curr = head
        seen = []

        while curr != None:
            seen.append(curr)
            curr = curr.next

        left = 0
        right = len(seen) - 1
        
        while left < right:
            seen[left].next = seen[right]
            left += 1
            if left == right:
                break
            
            seen[right].next = seen[left]
            right -= 1
        
        seen[left].next = None

        

            
