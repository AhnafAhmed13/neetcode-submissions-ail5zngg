# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findBottomLeftValue(self, root: Optional[TreeNode]) -> int:
        max_depth = 0; res = None
        stack = [(root, 1)]
        while stack:
            root, depth = stack.pop(-1)
            if not root: return res
            if not root.left and not root.right:
                if depth > max_depth:
                    max_depth = depth
                    res = root.val
            if root.right: stack.append((root.right, depth + 1))
            if root.left: stack.append((root.left, depth + 1))
        return res