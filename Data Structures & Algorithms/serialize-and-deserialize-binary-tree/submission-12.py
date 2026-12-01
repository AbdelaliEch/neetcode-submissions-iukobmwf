# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        lst = []

        def dfs(curr):
            if not curr:
                lst.append("null")
            else:
                lst.append(str(curr.val))
                dfs(curr.left)
                dfs(curr.right)
        
        dfs(root)
        return ",".join(lst)


        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        index = 0
        lst = data.split(",")
        # print(lst)

        def dfs():
            nonlocal index

            if index == len(lst) or lst[index] == "null":
                return None

            node = TreeNode(int(lst[index]))
            index += 1
            node.left = dfs()
            index += 1
            node.right = dfs()
            return node

        return dfs()


# preorder = current node -> preorder(left) -> preorder(right)