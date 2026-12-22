# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        l=[]
        def dfs(n):
            if n is None:
                return 
            dfs(n.left)
            dfs(n.right)
            l.append(n.val)
        dfs(root)
        return l
        