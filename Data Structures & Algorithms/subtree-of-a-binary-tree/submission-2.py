# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSametree(q, r):
            if not q and not r:
                return True
            elif not q or not r:
                return False
            elif q.val != r.val:
                return False
            else:
                return isSametree(q.left, r.left) and isSametree(q.right, r.right)
        if not subRoot:
            return True
        elif not root:
            return False
        if isSametree(root, subRoot):
            return True
        else:
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot) 