# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if root is None: return 0
        ans=0
        queue=deque([(root,0)])

        while queue:
            level_size=len(queue)
            level_start=queue[0][1]
            first=0
            last=0

            for i in range(level_size):
                node,stoed_position=queue.popleft()
                position=stoed_position-level_start

                # The first node sets the left endpoint.
                if i==0:
                    first=position                               
                    
                # The last node sets the right endpoint.
                if i==level_size-1:
                    last=position

                # Queue the real left child in the earlier of the two slots.
                if node.left is not None:
                    queue.append((node.left,2*position+1))

                # Queue the real right child in the later slot.
                if node.right is not None:
                    queue.append((node.right,2*position+2))

             # Count every slot between the endpoints, including both ends.
            ans=max(ans,last-first+1)
        return ans