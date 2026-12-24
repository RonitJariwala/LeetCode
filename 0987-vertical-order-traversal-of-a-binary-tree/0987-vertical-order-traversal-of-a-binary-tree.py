# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def dfs(self,node,row,column,arr):
        if node is None: return
        arr.append((column,row,node.val))
        self.dfs(node.left,row+1,column-1,arr)
        self.dfs(node.right,row+1,column+1,arr)

    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        if root is None: return []
        arr=[]
        self.dfs(root,0,0,arr)
        arr.sort()
        answer=[]
        prev_column=None
        for column,row,value in arr:
            if prev_column is None or column!=prev_column:
                answer.append([])
                prev_column=column
            answer[-1].append(value)
        return answer
        
        