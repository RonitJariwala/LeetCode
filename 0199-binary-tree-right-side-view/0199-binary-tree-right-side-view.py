# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def dfs(self,node,level,ans):
        if node is None: return
        if level==len(ans): #most imp conditions
            ans.append(node.val) 
        self.dfs(node.right,level+1,ans)
        self.dfs(node.left,level+1,ans)

    def rightSideView(self, root: TreeNode | None) -> list[int]:
        ans=[]
        self.dfs(root,0,ans)
        return ans