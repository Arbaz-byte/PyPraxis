# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        a, b = list1, list2
        dummy = ListNode() # Sentinal value 
        tail = dummy # last node of the merge result so far

        while a and b: # continue only if both a and b are not None
            if a.val <= b.val: 
                tail.next = a # Attach list1 node 
                a = a.next # move the pointer of list1
            else:
                tail.next = b # b is smaller attach it 
                b = b.next
            tail = tail.next # tails follows the last attached node
        
        # one list is exhausted, the order is already sorted splic in - O(1)
        tail.next = a if a is not None else b

        return dummy.next




            


        