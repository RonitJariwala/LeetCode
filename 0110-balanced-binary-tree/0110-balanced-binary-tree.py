# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):

    def check(self,root):
        if root is None: return 0
        lh=self.check(root.left)
        if lh==-1: return -1
        rh=self.check(root.right)
        if rh==-1: return -1
        if abs(lh-rh)>1: return -1
        return 1+max(lh,rh) # returns the depth of tree

    def isBalanced(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        return self.check(root) != -1

        