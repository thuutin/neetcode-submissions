# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        def solve(node):
            if node == None:
                return False
            if solve(node.left):
                node.left = None
            if solve(node.right):
                node.right = None
            return node.left == None and node.right == None and node.val == target
        if solve(root):
            return None
        return root