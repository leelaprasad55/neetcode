# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def h(r):
            if r is None:
                return 0
            l=h(r.left)
            if l==-1:
                return -1
            ri=h(r.right)
            if ri==-1:
                return -1
            if abs(l-ri)>1:
                return -1
            return 1+max(l,ri)
        return h(root)!=-1