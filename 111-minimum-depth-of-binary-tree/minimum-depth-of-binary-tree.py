# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        def mindepth(root):
            if(root==None):
                return 0
            left=mindepth(root.left)
            right=mindepth(root.right)
            if(root.left==None or root.right==None):
                ans=1+max(left,right)
            else:
                ans=1+min(left,right)
            return ans
        return mindepth(root)