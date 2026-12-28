# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        v=[]
        def routes(root,v,temp):
            if(root==None):
                return
            if not root.left and not root.right:
                v.append(temp+str(root.val))
                return
            if(root.left):
                routes(root.left,v,temp+str(root.val))
            if(root.right):
                routes(root.right,v,temp+str(root.val))
        routes(root,v,"")
        ans=0
        for i in v:
            ans+=int(i)
        return ans