# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or root==p or root==q:
            return root
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        if left and right:
            return root
        if left:
            return left
        return right

# Construct the tree
root = TreeNode(3)
root.left = TreeNode(5)
root.right = TreeNode(1)

root.left.left = TreeNode(6)
root.left.right = TreeNode(2)

root.right.left = TreeNode(0)
root.right.right = TreeNode(8)

root.left.right.left = TreeNode(7)
root.left.right.right = TreeNode(4)

solution = Solution()

# Case 1: Targets in different subtrees
print(solution.lowestCommonAncestor(
    root, root.left, root.right
).val)  # 3

# Case 2: One target is an ancestor of the other
print(solution.lowestCommonAncestor(
    root, root.left, root.left.right.right
).val)  # 5

# Case 3: Both targets are deep in the same subtree
print(solution.lowestCommonAncestor(
    root, root.left.left, root.left.right.right
).val)  # 5

# Case 4: Targets are siblings
print(solution.lowestCommonAncestor(
    root, root.left.right.left, root.left.right.right
).val)  # 2

# Case 5: Root itself is a target
print(solution.lowestCommonAncestor(
    root, root, root.left.left
).val)  # 3