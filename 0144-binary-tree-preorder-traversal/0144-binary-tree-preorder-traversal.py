# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):

    def dfs(self,root,res):
        if root is None: return 
        res.append(root.val)
        self.dfs(root.left,res )
        self.dfs(root.right,res)

    def preorderTraversal(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        ans=[]
        self.dfs(root,ans)
        return ans