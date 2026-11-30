# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxPath = float('-inf')

        def pathSum(curr):
            if not curr:
                return 0

            pathSumLeft = max(pathSum(curr.left), 0)
            pathSumRight = max(pathSum(curr.right), 0)
            
            self.maxPath = max(self.maxPath, pathSumLeft + curr.val + pathSumRight)

            # print(curr.val, max(curr.val + max(pathSumLeft, pathSumRight, 0), 0), pathSumLeft, pathSumRight, self.maxPath)
            # return max(curr.val + max(pathSumLeft, pathSumRight, 0), 0)
            return curr.val + max(pathSumLeft, pathSumRight, 0)
        
        pathSum(root)
        return self.maxPath
            





# pathSum(curr) = pathSum(curr.left) + curr.val + pathSum(curr.right)


# a path is composed of multiple nodes in the same direction
# in a path we will have at most one divided part


# so we will use dfs, starting from the bottom, and then at each node we will calculate the path sum WITH dividing, and then we will go up,
# but when going up , we will not pass that path sum (which is the sum of diving), no, we will pass the max 


# preorder = current node -> preorder(left tree) -> preorder(right tree)
# inorder = inorder(left tree) -> current node -> inorder(right tree)
# postorder = postorder(left tree) -> postorder(right tree) -> current node 