# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.subtree = False
        if not subRoot:
            return True
        def subtree(n1, n2):
            if not n1 and not n2:
                return True
            if (not n1 and n2) or (n1 and not n2):
                return False
            if n1.val == n2.val:
                leftbool = subtree(n1.left, n2.left)
                rightbool = subtree(n1.right, n2.right)
                return leftbool and rightbool
            return False
        def dfs(node, subroot):
            if not node:
                return
            if subtree(node, subroot):
                self.subtree = True
                return
            dfs(node.left, subroot)
            dfs(node.right, subroot)
        
        dfs(root, subRoot)
        return self.subtree
            
            
            