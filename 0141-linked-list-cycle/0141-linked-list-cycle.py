# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        single = double = head
        if head is None:
            return False
        while double and double.next is not None:
            single = single.next
            double = double.next.next
            if single is  double:
                return True
        return False
        