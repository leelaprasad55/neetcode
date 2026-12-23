# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        d=0
        def h(r):
            nonlocal d
            if not r:
                return 0
            l=h(r.left)
            ri=h(r.right)
            d=max(d,l+ri)
            return 1+max(l,ri)
        h(root)
        return d
        