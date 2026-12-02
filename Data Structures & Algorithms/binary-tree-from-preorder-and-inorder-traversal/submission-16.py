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
            # print("first print: ", preorder[p_idx], (i_left_idx , i_right_idx) , inorder[i_left_idx : i_right_idx + 1])
            


            val = preorder[p_idx]
            node = TreeNode(val)
            
            if i_left_idx == i_right_idx:
                # print("created node but has no right and no left")
                # print()
                return node

            i_root_idx = indexes[val]

            # print("second print: ", preorder[p_idx], inorder[i_left_idx : i_root_idx], inorder[i_root_idx + 1: i_right_idx + 1])
            # print(i_root_idx, i_left_idx, i_right_idx)
            # print()


            if i_root_idx > i_left_idx:
                # print("calling dfs left for ", preorder[p_idx + i_root_idx - i_left_idx])
                # print("calling dfs left for ", preorder[p_idx + 1])
                # node.left = dfs(p_idx + i_root_idx - i_left_idx, i_left_idx, i_root_idx - 1)
                node.left = dfs(p_idx + 1, i_left_idx, i_root_idx - 1)

            if i_root_idx < i_right_idx:
                # print("calling dfs right for ", preorder[p_idx + i_right_idx - i_root_idx - 1], p_idx + i_right_idx - i_root_idx - 1)
                # print("right subtree of", node.val, "in inorder is from index", i_root_idx + 1, "to index", i_right_idx)
                # print("which is", inorder[i_root_idx + 1:i_right_idx+1], "and right subtree is", inorder[i_left_idx : i_root_idx])
                # print("so to reach it, preorder needs to move by the size of the left subtree")
                # print("which is", i_root_idx - i_left_idx)
                # print("calling dfs right for ", preorder[p_idx + i_right_idx - i_root_idx])
                # print("calling dfs right for ", preorder[p_idx + i_root_idx - i_left_idx])

                # print(p_idx, i_right_idx, i_root_idx, i_left_idx)
                # node.right = dfs(p_idx + i_right_idx - i_root_idx - 1, i_root_idx + 1, i_right_idx)
                # node.right = dfs(p_idx + i_right_idx - i_root_idx, i_root_idx + 1, i_right_idx)
                node.right = dfs(p_idx + i_root_idx - i_left_idx + 1, i_root_idx + 1, i_right_idx)


            return node


        return dfs(0, 0, len(inorder) - 1)


# size of the whole inorder is: right - left + 1, root is in the middle
# so the left side is from [left: root[ and right side is from ]root: right], 

# so preorder needs to move by 1 to reach left subtree
# and then he needs to move by size of left subtree to reach right subtree
# and what is the size of the left subtree, it is: root - left

# to get to the right subtree, you need to pass the root by the size of the left subtree, so p_idx + right_inorder - root_inorder = 2 + 
# p_idx + i_right_idx - i_root_idx - 1 = 2 + 4 - 3 - 1 = 