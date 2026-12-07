import heapq
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap = []
        for i, node in enumerate(lists):
            if node: # Maintains smalled value 
                heapq.heappush(heap, (node.val, i, node))# (value, identifier, node)
        
        dummy = ListNode()
        curr = dummy

        while heap:
            _ , i, node = heapq.heappop(heap)
            curr.next = node # attache to curr
            curr = node # update curr bu current node of i
            node = node.next # move the node of i
            if node:
                heapq.heappush(heap, (node.val, i, node))
        return dummy.next

        # Time : O(N log(K))
        # space : O(K) 

