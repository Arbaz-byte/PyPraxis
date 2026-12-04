# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        previous = None # will become the new head
        current = head 

        while current:
            next_node = current.next # Remember the next node (to move forward)
            current.next = previous  # Reverse the link 
            previous = current # move privious one step forward
            current = next_node # advace the original next node
        return previous

        