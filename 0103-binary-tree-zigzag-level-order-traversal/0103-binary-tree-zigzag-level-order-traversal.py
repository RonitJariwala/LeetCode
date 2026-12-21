# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution(object):
    def zigzagLevelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        res: list[list[int]] = []
        
        if root is None:
            return res

        pending=deque([root])
        left_to_right=True
        while pending:
            level_size=len(pending)
            level=[0]*level_size

            for i in range(level_size):
                node=pending.popleft()
                index=i if left_to_right else level_size-1-i
                level[index]=node.val

                if node.left is not None:
                    pending.append(node.left)
                if node.right is not None:
                    pending.append(node.right)

            res.append(level)
            left_to_right= not left_to_right
        return res
    