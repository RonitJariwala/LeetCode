# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):

    def find_height(self,node):
        if node is None: return 0
        lh=self.find_height(node.left)
        rh=self.find_height(node.right)
        self.diameter=max(self.diameter,lh+rh)
        return 1+max(lh,rh)

    def diameterOfBinaryTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.diameter=0
        self.find_height(root)
        return self.diameter