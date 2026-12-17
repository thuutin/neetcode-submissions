# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        st = [root]
        visit = set()
        parents = {root: None}
        while st:
            node = st.pop()
            if node.left == None and node.right == None:
                if node.val == target:
                    p = parents[node]
                    if not p:
                        return None
                    if p.left == node:
                        p.left = None
                    if p.right == node:
                        p.right = None
            elif node not in visit:
                st.append(node)
                visit.add(node)
                if node.left:
                    parents[node.left] = node
                    st.append(node.left)
                if node.right:
                    parents[node.right] = node
                    st.append(node.right)
        return root