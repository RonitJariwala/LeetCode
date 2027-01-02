import heapq

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists):
        min_heap = []

        # Push the head of each non-empty list
        for i, node in enumerate(lists):
            if node is not None:
                heapq.heappush(min_heap, (node.val, i, node))

        dummy = ListNode(0)
        curr = dummy

        while min_heap:
            _, i, node = heapq.heappop(min_heap)
            curr.next = node
            curr = curr.next

            if node.next is not None:
                heapq.heappush(min_heap, (node.next.val, i, node.next))

        return dummy.next