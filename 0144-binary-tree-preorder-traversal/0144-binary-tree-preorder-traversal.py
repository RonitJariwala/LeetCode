class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        res = []

        def dfs(node: TreeNode | None) -> None:
            if node is None:
                return
            res.append(node.val)
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return res