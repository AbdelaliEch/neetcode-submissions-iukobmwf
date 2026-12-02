# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indexes = {}
        for i, n in enumerate(inorder):
            indexes[n] = i

        def dfs(p_idx, i_left_idx, i_right_idx):
            val = preorder[p_idx]
            node = TreeNode(val)
            
            if i_left_idx == i_right_idx:
                return node

            i_root_idx = indexes[val]

            if i_root_idx > i_left_idx:
                node.left = dfs(p_idx + 1, i_left_idx, i_root_idx - 1)
            
            left_subtree_size = i_root_idx - i_left_idx
            if i_root_idx < i_right_idx:
                node.right = dfs(p_idx + left_subtree_size + 1, i_root_idx + 1, i_right_idx)


            return node

        return dfs(0, 0, len(inorder) - 1)

