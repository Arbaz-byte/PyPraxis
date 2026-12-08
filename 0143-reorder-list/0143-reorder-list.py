# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        # Base Cases : reorder list only for nodes grater than 3
        if not head or not head.next or not head.next.next:
            return head
        
        # 1. Find the middle 
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2. Reverse the second Half
        curr = slow.next
        slow.next = None 
        prev = None 
        
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        # 3. Interleave
        back = prev
        front = head
        while back:
            front_temp = front.next
            back_temp = back.next
            front.next = back
            back.next = front_temp

            front = front_temp
            back = back_temp
        return head


        