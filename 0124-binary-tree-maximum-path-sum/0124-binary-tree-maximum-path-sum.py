# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):

    def find_max_gain(self,root):
        if root is None: return 0
        left_gain=max(0,self.find_max_gain(root.left))
        right_gain=max(0,self.find_max_gain(root.right))
        current_path=root.val+left_gain+right_gain
        self.max_sum=max(self.max_sum,current_path)
        return root.val+max(left_gain,right_gain)

    def maxPathSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.max_sum=float("-inf")
        self.find_max_gain(root)
        return self.max_sum