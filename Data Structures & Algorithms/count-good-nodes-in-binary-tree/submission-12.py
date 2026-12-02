# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0

        def dfs(curr, curr_min):
            if not curr:
                return

            if curr.val >= curr_min:
                # print(curr.val, "is a good node")
                self.count += 1

            new_min = max(curr_min, curr.val)
            dfs(curr.left, new_min)
            dfs(curr.right, new_min)


        dfs(root, root.val)
        return self.count