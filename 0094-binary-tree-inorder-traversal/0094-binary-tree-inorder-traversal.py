# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution(object):

    def dfs(self, node, res):
        if node is None: return
        self.dfs(node.left,res)
        res.append(node.val)
        self.dfs(node.right,res)

    def inorderTraversal(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        res=[]
        self.dfs(root,res)
        return res