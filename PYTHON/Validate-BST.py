# Definition for a binary tree node.
class TreeNode:
     def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# need to check if left is smaller than root, right is smaller than root, between boundaries
# left side boundary is left boundary, middle+1
# right side boudnary is middle+1 right bouddary

def checkBST(root, l, r):
    if root==None:
        return True
    if not (root.val > l and root.val < r):
        return False

    return checkBST(root.left, l, root.val) and checkBST(root.right, root.val, r)

class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        return checkBST(root, float('-inf'), float('inf'))


t = TreeNode(2, TreeNode(1), TreeNode(3))
t1 = TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6)))
solution = Solution()
print(solution.isValidBST(t))
print(solution.isValidBST(t1))