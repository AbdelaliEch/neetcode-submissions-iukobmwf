# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.res = None

        def dfs(curr):
            nonlocal k
            if not curr or self.res is not None:
                return

            dfs(curr.left)
            if self.res is not None:
                return
            k -= 1
            if k == 0:
                self.res = curr.val
                return
            dfs(curr.right)
        dfs(root)
        return self.res
        
    



# inorder gives us the smallest
# inorder: inorder(left node) -> current node -> inorder(right node)