# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def reverseOddLevels(self, root: TreeNode | None) -> TreeNode | None:
        def inverse(left,right,i):
            if(left==None or right==None):
                return
            if(i%2==1):
                left.val,right.val=right.val,left.val
            inverse(left.left,right.right,i+1)
            inverse(left.right,right.left,i+1)
            return root
        if(root):
            inverse(root.left,root.right,1)
        return root